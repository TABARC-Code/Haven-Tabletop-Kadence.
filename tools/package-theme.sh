#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
stage_root="$(mktemp -d)"
trap 'rm -rf "$stage_root"' EXIT

cp -a "$repo_root/theme/haven-tabletop-kadence" "$stage_root/"

(
  cd "$stage_root"
  zip -qr "$repo_root/packages/haven-tabletop-kadence-0.5.0.zip" haven-tabletop-kadence
)

echo "Created packages/haven-tabletop-kadence-0.5.0.zip"

