#!/usr/bin/env bash
# SBOM for a built image, checked by the reference SPDX validator (backlog 36).
#   tools/sbom-check.sh PACKAGES COMMIT_FILE OUTDIR
# Runs on a CI runner, not in the image: the validator (spdx-tools, pinned) is
# a build-time check and never ships. The generator takes its license and
# exception lists from the validator's own library, so the two cannot disagree.
set -euo pipefail
packages=$1 commit=$(cat "$2") out=$3
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out"
python3 -m venv "$out/.venv"
"$out/.venv/bin/pip" install -q --require-hashes -r "$here/sbom-requirements.txt"  # spdx-tools 0.8.5, hash-pinned
"$out/.venv/bin/python" - "$out/spdx-lists.json" <<'PY'
import json, sys
from license_expression import get_spdx_licensing
s = list(get_spdx_licensing().known_symbols.values())
names = lambda exc: sorted({n for x in s if x.is_exception == exc for n in (x.key, *x.aliases)})
json.dump({"licenses": names(False), "exceptions": names(True)}, open(sys.argv[1], "w"))
PY
python3 -I "$here/sbom.py" "$packages" "$out/sbom.spdx.json" --commit "$commit" --known "$out/spdx-lists.json" \
	| tee "$out/sbom-summary.txt"
# pyspdxtools prints each problem and exits non-zero on an invalid document.
"$out/.venv/bin/pyspdxtools" -i "$out/sbom.spdx.json" | tee "$out/validation.txt"
echo "PASS: SBOM validates as SPDX 2.3" | tee -a "$out/validation.txt"
rm -rf "$out/.venv"
