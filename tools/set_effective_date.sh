#!/bin/bash
# Usage: tools/set_effective_date.sh "16. 12. 2026" "16 December 2026"  (CS, EN) — run at publication.
cd "$(dirname "$0")/.."
for f in cs/*/index.html; do sed -i '' "s#__EFFECTIVE_DATE__#$1#" "$f"; done
for f in privacy/index.html terms/index.html delete-account/index.html website-privacy/index.html; do sed -i '' "s#__EFFECTIVE_DATE__#$2#" "$f"; done
! grep -rn "__EFFECTIVE_DATE__" --include=index.html . && echo "OK: no placeholder left"
