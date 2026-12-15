#!/usr/bin/env python3
"""Points the installer at a firmware release.

    python3 scripts/firmware.py 0.4.1

Reads the release's checksums.txt, and writes the version and the hashes of
the merged images into params.firmware in config/_default/hugo.toml. Hugo
then fetches the images while it builds and refuses to build if one of them
is not the file with that hash.

checksums.txt is signed (see RELEASING.md in the doormutex repository for
`cosign verify-blob`); this script does not check the signature.
"""

import base64
import pathlib
import re
import sys
import tomllib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "_default" / "hugo.toml"

if len(sys.argv) != 2 or not re.fullmatch(r"\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?", sys.argv[1]):
    sys.exit("usage: firmware.py VERSION   (e.g. 0.4.1, without the v)")
version = sys.argv[1]
text = CONFIG.read_text(encoding="utf-8")
firmware = tomllib.loads(text)["params"]["firmware"]

with urllib.request.urlopen(f"{firmware['base']}/v{version}/checksums.txt", timeout=30) as response:
    sums = dict(reversed(line.split()) for line in response.read().decode().splitlines() if line.strip())

text, n = re.subn(r'(?m)^(    version = )"[^"]*"', rf'\g<1>"{version}"', text)
if n != 1:
    sys.exit("params.firmware.version not found in the config")
for board in firmware["integrity"]:
    name = f"doormutex-firmware-{board}-merged.bin"
    if name not in sums:
        sys.exit(f"release v{version} has no {name}")
    value = "sha256-" + base64.b64encode(bytes.fromhex(sums[name])).decode()
    text, n = re.subn(rf'(?m)^(      {re.escape(board)} = )"[^"]*"', rf'\g<1>"{value}"', text)
    if n != 1:
        sys.exit(f"params.firmware.integrity.{board} not found in the config")
    print(f"{board}: {value}")
CONFIG.write_text(text, encoding="utf-8")
print(f"firmware {version} – now build the site and try the installer with a board")
