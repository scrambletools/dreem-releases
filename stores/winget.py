#!/usr/bin/env python3
"""Write winget's manifests of ScrambleTools.dreem for a release.

  winget.py VERSION FOLDER DATE OUT

They are made from the templates in winget/, so the first version and every later one are
made the same way. The checksums and product codes are read from the release's MSIs, which
are in FOLDER. A processor the release has no MSI for is left out.
Needs msiinfo (Debian's msitools).
"""

import hashlib
import re
import subprocess
import sys
from pathlib import Path

from common import stop

TEMPLATES = Path(__file__).resolve().parent / "winget"
# winget's name of each processor, and the one in the MSI's.
PROCESSORS = {"x64": "x86_64", "arm64": "aarch64"}


def properties_of(msi, version):
    table = subprocess.run(
        ["msiinfo", "export", str(msi), "Property"], check=True, capture_output=True, text=True
    ).stdout
    properties = dict(line.split("\t", 1) for line in table.splitlines() if "\t" in line)
    if properties.get("ProductVersion") != version:
        stop(f"{msi.name} is version {properties.get('ProductVersion')}, not {version}")
    return properties


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    version, folder, date, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
    values = {"VERSION": version, "DATE": date}
    missing = []
    for name, processor in PROCESSORS.items():
        msi = folder / f"dreem-{version}-{processor}.msi"
        if not msi.is_file():
            missing.append(name)
            continue
        properties = properties_of(msi, version)
        values["UPGRADE_CODE"] = properties["UpgradeCode"]
        values["PUBLISHER"] = properties["Manufacturer"]
        values[f"SHA256_{name.upper()}"] = hashlib.sha256(msi.read_bytes()).hexdigest().upper()
        values[f"PRODUCT_CODE_{name.upper()}"] = properties["ProductCode"]
    if len(missing) == len(PROCESSORS):
        stop(f"{folder} has no MSI of dreem {version}")
    out.mkdir(parents=True, exist_ok=True)
    for template in sorted(TEMPLATES.glob("*.yaml")):
        text = template.read_text()
        # Each installer in the template is under a line that names its processor.
        for name in missing:
            text = re.sub(rf"^# {name}\n(?:[- ] .*\n)+", "", text, flags=re.M)
        text = re.sub(r"^# (x64|arm64)\n", "", text, flags=re.M)
        text = re.sub(r"@([A-Z0-9_]+)@", lambda name: values[name[1]], text)
        (out / template.name).write_text(text)
        print(out / template.name)


main()
