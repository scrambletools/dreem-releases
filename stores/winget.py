#!/usr/bin/env python3
"""Write winget's manifests of ScrambleTools.dreem for a release.

  winget.py VERSION MSI DATE OUT

They are made from the templates in winget/, so the first version and every later one are
made the same way. The checksum and product code are read from MSI, the release's file.
Needs msiinfo (Debian's msitools).
"""

import hashlib
import re
import subprocess
import sys
from pathlib import Path

from common import stop

TEMPLATES = Path(__file__).resolve().parent / "winget"


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    version, msi, date, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
    table = subprocess.run(
        ["msiinfo", "export", str(msi), "Property"], check=True, capture_output=True, text=True
    ).stdout
    properties = dict(line.split("\t", 1) for line in table.splitlines() if "\t" in line)
    if properties.get("ProductVersion") != version:
        stop(f"{msi.name} is version {properties.get('ProductVersion')}, not {version}")
    values = {
        "VERSION": version,
        "DATE": date,
        "SHA256": hashlib.sha256(msi.read_bytes()).hexdigest().upper(),
        "PRODUCT_CODE": properties["ProductCode"],
        "UPGRADE_CODE": properties["UpgradeCode"],
        "PUBLISHER": properties["Manufacturer"],
    }
    out.mkdir(parents=True, exist_ok=True)
    for template in sorted(TEMPLATES.glob("*.yaml")):
        text = re.sub(r"@([A-Z0-9_]+)@", lambda name: values[name[1]], template.read_text())
        (out / template.name).write_text(text)
        print(out / template.name)


main()
