#!/usr/bin/env python3
"""SPDX 2.3 software bill of materials for the image, from KIWI's package list.

KIWI writes `<image>.packages`: one `name|epoch|version|release|arch|disturl|license`
line per installed RPM. Fedora's License tags are SPDX expressions, with a few
exceptions: lowercase operators, stray punctuation, legacy (Callaway) names,
`LicenseRef-...+`, and identifiers newer than a given SPDX list. Operators are
upper-cased; checked against --known lists, each identifier that is not on
them becomes a LicenseRef whose text names Fedora's token, so the structure
of the expression survives. A tag that does not parse at all is carried
verbatim under one LicenseRef. Every package has a declared license; none is
invented.

    sbom.py PACKAGES OUT.json --commit SHA [--name NAME] [--known LISTS.json]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

OPS = {"AND", "OR", "WITH"}
_TOKEN = re.compile(r"\s*(\(|\)|[^\s()]+)")
_ID = re.compile(r"[A-Za-z0-9.\-]+")
FEDORA_LICENSES = "https://gitlab.com/fedora/legal/fedora-license-data"


def _tokens(expr: str) -> list[str] | None:
    out, pos = [], 0
    expr = expr.rstrip()
    while pos < len(expr):
        m = _TOKEN.match(expr, pos)
        if not m:
            return None
        tok = m.group(1)
        out.append(tok.upper() if tok.upper() in OPS else tok)
        pos = m.end()
    return out


def _simple(tok: str) -> bool:
    if tok.startswith("LicenseRef-"):
        return bool(_ID.fullmatch(tok[len("LicenseRef-"):].removesuffix("+")))
    return bool(_ID.fullmatch(tok.removesuffix("+")))


def _ref(text: str) -> str:
    return "LicenseRef-Fedora-" + re.sub(r"[^A-Za-z0-9.\-]", "-", text.replace("+", "-plus"))


class Known:
    """The SPDX license and exception lists an SBOM is checked against
    (case-insensitive, as SPDX identifiers are)."""

    def __init__(self, licenses, exceptions):
        self.licenses = {x.lower(): x for x in licenses}
        self.exceptions = {x.lower(): x for x in exceptions}

    @classmethod
    def load(cls, path: str) -> "Known":
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        return cls(d["licenses"], d["exceptions"])


def normalise(expr: str, known: Known | None = None) -> tuple[str, dict[str, str]] | None:
    """The SPDX form of a License tag and the LicenseRefs it introduced
    (id -> text), or None if the tag is not an SPDX expression at all.

    Grammar (SPDX 2.3 annex D): compound = simple | simple WITH exception
    | compound (AND|OR) compound | "(" compound ")". With `known`, a token that
    is not on its lists becomes a LicenseRef naming Fedora's token; a
    `L WITH E` whose exception is unknown becomes one LicenseRef, as Fedora's
    own `LicenseRef-...-WITH-AdditionRef-...` identifiers do."""
    toks = _tokens(expr)
    if not toks:
        return None
    pos = 0
    refs: dict[str, str] = {}

    def note(original: str, why: str) -> str:
        ref = _ref(original.removeprefix("LicenseRef-"))
        refs[ref] = f"Fedora License tag {original!r} ({why}); see {FEDORA_LICENSES}"
        return ref

    def license_id(tok: str) -> str:
        if tok.startswith("LicenseRef-"):
            if tok.endswith("+"):
                return note(tok, "a LicenseRef cannot take '+' in SPDX 2.3")
            if known and tok.lower() in known.exceptions:
                return note(tok, "listed as an exception, used as a license")
            return tok
        if known is None:
            return tok
        base, plus = tok.removesuffix("+"), "+" if tok.endswith("+") else ""
        if base.lower() in known.licenses:
            return known.licenses[base.lower()] + plus
        why = ("an exception, used as a license" if base.lower() in known.exceptions
               else "not on the SPDX license list")
        return note(tok, why)

    def compound() -> str | None:
        nonlocal pos
        parts = [term()]
        while parts[-1] is not None and pos < len(toks) and toks[pos] in ("AND", "OR"):
            parts.append(toks[pos])
            pos += 1
            parts.append(term())
        return None if None in parts else " ".join(parts)

    def term() -> str | None:
        nonlocal pos
        if pos >= len(toks):
            return None
        if toks[pos] == "(":
            pos += 1
            inner = compound()
            if inner is None or pos >= len(toks) or toks[pos] != ")":
                return None
            pos += 1
            return f"({inner})"
        tok = toks[pos]
        if tok in OPS or tok == ")" or not _simple(tok):
            return None
        pos += 1
        if pos < len(toks) and toks[pos] == "WITH":
            exc = toks[pos + 1] if pos + 1 < len(toks) else ""
            if not _ID.fullmatch(exc.removeprefix("AdditionRef-")):
                return None
            pos += 2
            if known is None or exc.lower() in known.exceptions:
                return f"{license_id(tok)} WITH {known.exceptions[exc.lower()] if known else exc}"
            return note(f"{tok} WITH {exc}", "exception not on the SPDX 2.3 exception list")
        return license_id(tok)

    out = compound()
    if out is None or pos != len(toks):
        return None
    return out, refs


def parse_packages(text: str) -> list[dict]:
    pkgs = []
    for line in text.splitlines():
        f = line.split("|")
        if len(f) != 7 or not f[0]:
            continue
        name, epoch, version, release, arch, _disturl, lic = f
        pkgs.append({"name": name, "epoch": "" if epoch == "(none)" else epoch, "version": version,
                     "release": release, "arch": arch, "license": "" if lic == "(none)" else lic})
    return sorted(pkgs, key=lambda p: (p["name"], p["arch"]))


def build(pkgs: list[dict], name: str, commit: str, created: str,
          known: Known | None = None) -> tuple[dict, list[str]]:
    """The SPDX document, and the packages whose License tag had to be wrapped."""
    digest = hashlib.sha256(json.dumps(pkgs, sort_keys=True).encode()).hexdigest()[:16]
    refs: dict[str, str] = {}  # LicenseRef id -> extracted text
    wrapped: list[str] = []
    spdx_pkgs = [{
        "SPDXID": "SPDXRef-Image", "name": name, "versionInfo": commit,
        "downloadLocation": "NOASSERTION", "filesAnalyzed": False,
        "licenseConcluded": "NOASSERTION", "licenseDeclared": "NOASSERTION",
        "primaryPackagePurpose": "OPERATING-SYSTEM",
    }]
    rels = [{"spdxElementId": "SPDXRef-DOCUMENT", "relationshipType": "DESCRIBES",
             "relatedSpdxElement": "SPDXRef-Image"}]
    for i, p in enumerate(pkgs):
        evr = (f"{p['epoch']}:" if p["epoch"] else "") + f"{p['version']}-{p['release']}"
        found = normalise(p["license"], known) if p["license"] else None
        lic = None
        if found:
            lic, introduced = found
            refs.update(introduced)
        else:
            ref = "LicenseRef-Fedora-Tag-" + hashlib.sha256(p["license"].encode()).hexdigest()[:12]
            refs[ref] = p["license"] or "The package declares no License tag."
            wrapped.append(p["name"])
            lic = ref
        for tok in _tokens(lic) or []:
            if tok.startswith("LicenseRef-") and tok not in refs:
                refs[tok] = f"Fedora license identifier {tok}; see {FEDORA_LICENSES}"
        purl = f"pkg:rpm/fedora/{p['name']}@{p['version']}-{p['release']}?arch={p['arch']}"
        if p["epoch"]:
            purl += f"&epoch={p['epoch']}"
        sid = f"SPDXRef-Package-{i}"
        spdx_pkgs.append({
            "SPDXID": sid, "name": p["name"], "versionInfo": evr,
            "supplier": "Organization: Fedora Project", "downloadLocation": "NOASSERTION",
            "filesAnalyzed": False, "licenseConcluded": "NOASSERTION", "licenseDeclared": lic,
            "copyrightText": "NOASSERTION",
            "externalRefs": [{"referenceCategory": "PACKAGE-MANAGER", "referenceType": "purl",
                              "referenceLocator": purl}],
        })
        rels.append({"spdxElementId": "SPDXRef-Image", "relationshipType": "CONTAINS",
                     "relatedSpdxElement": sid})
    doc = {
        "spdxVersion": "SPDX-2.3", "dataLicense": "CC0-1.0", "SPDXID": "SPDXRef-DOCUMENT",
        "name": f"{name}-{commit[:12]}",
        "documentNamespace": f"https://github.com/EeshGarg/UshaOS/spdx/{commit}-{digest}",
        "creationInfo": {"created": created, "creators": ["Tool: ushaos-sbom"]},
        "packages": spdx_pkgs, "relationships": rels,
        "hasExtractedLicensingInfos": [{"licenseId": k, "extractedText": v} for k, v in sorted(refs.items())],
    }
    return doc, wrapped


def _created() -> str:
    epoch = os.environ.get("SOURCE_DATE_EPOCH", "")
    when = (datetime.fromtimestamp(int(epoch), timezone.utc) if epoch.isdigit()
            else datetime.now(timezone.utc))
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("packages")
    ap.add_argument("out")
    ap.add_argument("--commit", required=True)
    ap.add_argument("--name", default="UshaOS-desktop-live-x86_64")
    ap.add_argument("--known", help='JSON {"licenses": [...], "exceptions": [...]}: the SPDX lists to check against')
    args = ap.parse_args(argv)
    with open(args.packages, encoding="utf-8") as f:
        pkgs = parse_packages(f.read())
    if not pkgs:
        print("sbom: no packages read", file=sys.stderr)
        return 1
    doc, wrapped = build(pkgs, args.name, args.commit, _created(), Known.load(args.known) if args.known else None)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"sbom: {len(pkgs)} packages, {len(doc['hasExtractedLicensingInfos'])} license references, "
          f"{len(wrapped)} License tags carried verbatim" + (f" ({', '.join(wrapped)})" if wrapped else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
