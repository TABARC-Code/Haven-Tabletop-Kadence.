#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
theme_root="$repo_root/theme/haven-tabletop-kadence"

if command -v php >/dev/null 2>&1; then
  php -l "$theme_root/functions.php"
elif [[ "${CI:-}" == "true" ]]; then
  echo "PHP is required in CI." >&2
  exit 1
else
  echo "PHP is unavailable locally; syntax checking will run in GitHub Actions."
fi

python3 -m json.tool "$theme_root/theme.json" >/dev/null

python3 - "$theme_root/style.css" "$theme_root/functions.php" <<'PY'
from pathlib import Path
import re
import sys

css = Path(sys.argv[1]).read_text(encoding="utf-8")
php = Path(sys.argv[2]).read_text(encoding="utf-8")

if css.count("{") != css.count("}"):
    raise SystemExit("Unbalanced CSS braces")

opens = len(re.findall(r"<!--\s+wp:", php))
closes = len(re.findall(r"<!--\s+/wp:", php))
if opens != closes:
    raise SystemExit(f"Unbalanced Gutenberg markers: {opens} opening, {closes} closing")
PY

required=(
  "$repo_root/README.md"
  "$repo_root/DESCRIPTION.md"
  "$repo_root/INSTALL-ME-FIRST.md"
  "$repo_root/docs/INSTALL-FOR-BEGINNERS.md"
  "$repo_root/docs/haven-tabletop-brand-guide-v1.pdf"
  "$repo_root/packages/haven-tabletop-kadence-0.5.0.zip"
  "$repo_root/packages/kadence.1.5.1.zip"
  "$repo_root/packages/kadence-starter-templates.2.3.2.zip"
)

for file in "${required[@]}"; do
  test -s "$file"
done

for archive in "$repo_root"/packages/*.zip; do
  unzip -tq "$archive" >/dev/null
done

echo "Release validation passed."
