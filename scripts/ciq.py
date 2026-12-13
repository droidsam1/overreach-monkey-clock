"""Check and build the Connect IQ workspace with the locally installed SDK."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "connect-iq.json").read_text(encoding="utf-8"))
PROJECT = ROOT / CONFIG["project"]
NS = {"iq": "http://www.garmin.com/xml/connectiq"}


def check_repository():
    application = ET.parse(PROJECT / "manifest.xml").find("iq:application", NS)
    if application is None:
        raise ValueError("Manifest is missing the application")
    products = application.findall("iq:products/iq:product", NS)
    if [product.get("id") for product in products] != [CONFIG["device"]]:
        raise ValueError("Manifest target differs from connect-iq.json")
    if not (PROJECT / "monkey.jungle").is_file():
        raise ValueError("Missing probe jungle file")
    for skill in (ROOT / ".agents/skills").glob("*/SKILL.md"):
        mirror = ROOT / ".claude/skills" / skill.parent.name / skill.name
        if not mirror.is_file() or skill.read_bytes() != mirror.read_bytes():
            raise ValueError(f"Skill mirror differs: {skill.parent.name}")
    print("Repository configuration OK")


def sdk_manager_directory():
    if os.name == "nt":
        return Path(os.environ["APPDATA"]) / "Garmin/ConnectIQ"
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/Garmin/ConnectIQ"
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "Garmin/ConnectIQ"


def compiler():
    selected = os.getenv("CIQ_SDK")
    manager = sdk_manager_directory()
    active = manager / "current-sdk.cfg"
    pin = re.compile(r"sdk-(?:win|mac|lin|linux)-" + re.escape(CONFIG["sdk"]) + r"(?:-|$)")
    if selected:
        candidates = [Path(selected).expanduser()]
    else:
        candidates = []
        if active.is_file():
            candidates.append(Path(active.read_text(encoding="utf-8-sig").strip()))
        candidates.extend(sorted((manager / "Sdks").glob("connectiq-sdk-*"), reverse=True))
        candidates = [path for path in candidates if pin.search(path.name)]
    if not shutil.which("java"):
        raise ValueError("Install Java and make java available on PATH")
    for sdk in candidates:
        jar = sdk / "bin/monkeybrains.jar"
        if not jar.is_file():
            continue
        command = ["java", "-jar", str(jar.resolve())]
        version = subprocess.run(command + ["--version"], capture_output=True, text=True, check=True)
        if re.search(r"(?<![\d.])" + re.escape(CONFIG["sdk"]) + r"(?![\d.])",
                     version.stdout + version.stderr):
            return command
    raise ValueError(
        f"Install Connect IQ SDK {CONFIG['sdk']} and {CONFIG['device']} in Garmin SDK Manager "
        "or point CIQ_SDK to an installed SDK. See docs/development.md."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "setup", "build"])
    action = parser.parse_args().action
    check_repository()
    if action == "check":
        return
    command = compiler()
    if not any((sdk_manager_directory() / folder / CONFIG["device"]).is_dir()
               for folder in ("Devices", "devices")):
        raise ValueError(f"Install device {CONFIG['device']} in Garmin SDK Manager")
    print(f"Connect IQ SDK {CONFIG['sdk']} and target {CONFIG['device']} ready")
    if action == "build":
        key = os.getenv("CIQ_DEVELOPER_KEY")
        if not key or not Path(key).expanduser().is_file():
            raise ValueError("Set CIQ_DEVELOPER_KEY to your local Garmin developer key")
        output = ROOT / "build/WakeProbe.prg"
        output.parent.mkdir(exist_ok=True)
        result = subprocess.run(command + [
            "-w", "-f", "monkey.jungle", "-d", CONFIG["device"],
            "-y", str(Path(key).expanduser().resolve()), "-o", str(output),
        ], cwd=PROJECT)
        if result.returncode:
            raise SystemExit(result.returncode)
        print(output)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ET.ParseError, subprocess.CalledProcessError) as error:
        print(f"Connect IQ: {error}", file=sys.stderr)
        raise SystemExit(1) from None
