#!/bin/sh
# Copies ESP Web Tools' browser build from its npm package into
# assets/vendor/esp-web-tools/VERSION/ and notes the files' checksums
# (scripts/check_site.py compares the published files with them).
#
#     scripts/vendor_esp_web_tools.sh 10.5.2
#
# Then: point `ewt` in config/_default/hugo.toml at the new version, remove
# the old directory, and try the flasher with a board before publishing.
set -eu
version="${1:?usage: vendor_esp_web_tools.sh VERSION}"
root=$(cd "$(dirname "$0")/.." && pwd)
dest="$root/assets/vendor/esp-web-tools/$version"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# npm checks the tarball against the registry's integrity hash.
(cd "$tmp" && npm pack --silent "esp-web-tools@$version" >/dev/null && tar -xzf esp-web-tools-*.tgz)
rm -rf "$dest"
mkdir -p "$dest"
cp "$tmp"/package/dist/web/*.js "$dest/"
(cd "$dest" && sha256sum *.js > SHA256SUMS)
echo "$dest: $(ls "$dest" | wc -l) files"
