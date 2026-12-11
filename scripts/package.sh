#!/bin/sh
# Builds dist/unslop-x-<version>.zip for upload to the Chrome Web Store.
set -e
cd "$(dirname "$0")/.."
VERSION=$(python3 -c "import json;print(json.load(open('manifest.json'))['version'])")
OUT="dist/unslop-x-$VERSION.zip"
mkdir -p dist
rm -f "$OUT"
zip -q -X "$OUT" manifest.json content.css content.js popup.html popup.js \
  icons/icon16.png icons/icon32.png icons/icon48.png icons/icon128.png
echo "Built $OUT"
