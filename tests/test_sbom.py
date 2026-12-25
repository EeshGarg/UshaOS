"""SBOM (backlog 36): Fedora License tags into an SPDX 2.3 document, nothing invented."""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools import sbom

# Shapes seen in a real Fedora 45 KDE image package list.
PACKAGES = """\
zlib-ng-compat|(none)|2.2.5|1.fc45|x86_64|(none)|Zlib
LibRaw|(none)|0.22.3|1.fc45|x86_64|(none)|BSD-3-Clause and (CDDL-1.0 or LGPL-2.1-only)
firefox|(none)|146.0|1.fc45|x86_64|(none)|LicenseRef-Callaway-MPLv1.1 OR GPL-2.0-or-later OR LicenseRef-Callaway-LGPLv2+
ImageMagick-libs|1|7.1.2.38|2.fc45|x86_64|(none)|ImageMagick
qt6-qtpdf|(none)|6.10.1|1.fc45|x86_64|(none)|(LGPLv2 with exceptions or GPLv3 with exceptions) and ASL 2.0
gcc-libs|(none)|15.2.1|1.fc45|x86_64|(none)|GPL-3.0-or-later WITH GCC-exception-3.1
broken line without fields
"""


class NormaliseTests(unittest.TestCase):
    def test_valid_kept_operators_upper_cased(self):
        self.assertEqual(sbom.normalise("BSD-3-Clause and (CDDL-1.0 or LGPL-2.1-only)"),
                         ("BSD-3-Clause AND (CDDL-1.0 OR LGPL-2.1-only)", {}))
        self.assertEqual(sbom.normalise("GPL-2.0+ WITH GCC-exception-2.0")[0], "GPL-2.0+ WITH GCC-exception-2.0")

    def test_not_spdx(self):
        for bad in ("ASL 2.0", "CC0-1.0, GPL-2.0-only", "(MIT", "MIT AND", "AND MIT", "MIT WITH", "MIT)", ""):
            self.assertIsNone(sbom.normalise(bad), bad)

    def test_licenseref_plus_renamed(self):
        expr, refs = sbom.normalise("LicenseRef-Callaway-LGPLv2+")
        self.assertEqual(expr, "LicenseRef-Fedora-Callaway-LGPLv2-plus")
        self.assertIn("'LicenseRef-Callaway-LGPLv2+'", refs[expr])

    def test_known_lists(self):
        known = sbom.Known(["MIT", "BSD-3-Clause", "GPL-2.0-only"], ["Qt-LGPL-exception-1.1", "Classpath-exception-2.0"])
        expr, refs = sbom.normalise("mit and BSD and (GPL-2.0-only with classpath-exception-2.0)", known)
        self.assertEqual(expr, "MIT AND LicenseRef-Fedora-BSD AND (GPL-2.0-only WITH Classpath-exception-2.0)")
        self.assertIn("not on the SPDX license list", refs["LicenseRef-Fedora-BSD"])
        expr, refs = sbom.normalise("BSD-3-Clause WITH AdditionRef-OpenEXR-Grant OR Qt-LGPL-exception-1.1", known)
        self.assertEqual(expr, "LicenseRef-Fedora-BSD-3-Clause-WITH-AdditionRef-OpenEXR-Grant OR "
                               "LicenseRef-Fedora-Qt-LGPL-exception-1.1")
        self.assertEqual(len(refs), 2)


class DocumentTests(unittest.TestCase):
    def setUp(self):
        self.doc, self.wrapped = sbom.build(sbom.parse_packages(PACKAGES), "img", "a" * 40, "2026-12-25T00:00:00Z")
        self.pkgs = {p["name"]: p for p in self.doc["packages"]}

    def test_every_package_has_a_declared_license(self):
        self.assertEqual(len(self.doc["packages"]), 7)  # six RPMs and the image itself
        for p in self.doc["packages"][1:]:
            self.assertNotIn(p["licenseDeclared"], ("", "NOASSERTION"), p["name"])

    def test_unparseable_tag_carried_verbatim(self):
        self.assertEqual(self.wrapped, ["qt6-qtpdf"])
        ref = self.pkgs["qt6-qtpdf"]["licenseDeclared"]
        texts = {e["licenseId"]: e["extractedText"] for e in self.doc["hasExtractedLicensingInfos"]}
        self.assertEqual(texts[ref], "(LGPLv2 with exceptions or GPLv3 with exceptions) and ASL 2.0")
        self.assertIn("LicenseRef-Callaway-LGPLv2+", texts["LicenseRef-Fedora-Callaway-LGPLv2-plus"])

    def test_every_licenseref_is_defined(self):
        defined = {e["licenseId"] for e in self.doc["hasExtractedLicensingInfos"]}
        used = {t for p in self.doc["packages"] for t in sbom._tokens(p["licenseDeclared"]) or []
                if t.startswith("LicenseRef-")}
        self.assertEqual(used, defined)

    def test_identity_and_relationships(self):
        self.assertEqual(self.pkgs["ImageMagick-libs"]["versionInfo"], "1:7.1.2.38-2.fc45")
        self.assertEqual(self.pkgs["ImageMagick-libs"]["externalRefs"][0]["referenceLocator"],
                         "pkg:rpm/fedora/ImageMagick-libs@7.1.2.38-2.fc45?arch=x86_64&epoch=1")
        contained = {r["relatedSpdxElement"] for r in self.doc["relationships"] if r["relationshipType"] == "CONTAINS"}
        self.assertEqual(contained, {p["SPDXID"] for p in self.doc["packages"][1:]})
        again, _ = sbom.build(sbom.parse_packages(PACKAGES), "img", "a" * 40, "2026-12-25T00:00:00Z")
        self.assertEqual(again, self.doc, "same input, same document")

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d) / "p.txt", Path(d) / "s.json"
            src.write_text(PACKAGES, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(sbom.main([str(src), str(out), "--commit", "b" * 40]), 0)
            self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["spdxVersion"], "SPDX-2.3")


if __name__ == "__main__":
    unittest.main()
