#!/usr/bin/env python3
import os
import platform
import shutil
import string
import tempfile
import time
import zipfile
from pathlib import Path
from termcolor import colored

import esptool
import requests
import serial
import serial.tools.list_ports

HARDWARE_API = "https://api.meshtastic.org/resource/deviceHardware"
GITHUB_RELEASES_API = "https://api.github.com/repos/meshtastic/firmware/releases"

def select_from_list(items, label_fn, prompt="Select an option"):
    for idx, item in enumerate(items, 1):
        print(colored(f"  [{idx}] {label_fn(item)}","green"))
    while True:
        choice = input(colored(f"\n{prompt} (1-{len(items)}): ", "cyan")).strip()
        if choice.isdigit() and 1 <= int(choice) <= len(items):
            return items[int(choice) - 1]
        print(colored("Invalid selection. Try again.","red"))

def pick_serial_port():
    ports = list(serial.tools.list_ports.comports())
    if not ports:
        raise RuntimeError(colored("No serial ports detected. Check your USB data cable and drivers.","red"))
    return select_from_list(
        ports,
        lambda p: f"{p.device} — {p.description}",
        prompt=colored("Select serial port","cyan"),
    ).device

def pick_device():
    print(colored("Fetching supported Meshtastic hardware...","cyan"))
    resp = requests.get(HARDWARE_API, timeout=15)
    resp.raise_for_status()
    devices = [
        d for d in resp.json()
        if d.get("activelySupported") and d.get("architecture", "").startswith(("esp32", "nrf52"))
    ]
    query = input(colored("Filter device by name (e.g. 'heltec', 'rak4631', 'tbeam', 'xiao', or Enter for all): ","cyan")).strip().lower()
    if query:
        filtered = [
            d for d in devices
            if query in d.get("displayName", "").lower() or query in d.get("platformioTarget", "").lower()
        ]
        if filtered:
            devices = filtered
        else:
            print(colored("No matches found; showing all supported devices.","yellow"))
    return select_from_list(
        devices[:25],
        lambda d: f"{d['displayName']} ({d['platformioTarget']} | {d['architecture']})",
        prompt=colored("Select target device","cyan"),
    )

def pick_release():
    print(colored("Fetching latest Meshtastic firmware releases...","cyan"))
    resp = requests.get(GITHUB_RELEASES_API, params={"per_page": 10}, timeout=15)
    resp.raise_for_status()
    releases = resp.json()
    return select_from_list(
        releases,
        lambda r: f"{r['tag_name']} {'(pre-release)' if r['prerelease'] else '(stable)'}",
        prompt="Select firmware release",
    )

def pick_best_match(names: list[str], target: str, is_nrf: bool) -> str | None:
    ext = ".uf2" if is_nrf else ".bin"
    matches = [n for n in names if n.endswith(ext) and target in Path(n).name]
    if not is_nrf:
        factory = [n for n in matches if "factory" in Path(n).name]
        matches = factory or matches
    return matches[0] if matches else None

def download_and_extract_firmware(release, device, work_dir: Path) -> Path:
    arch = device["architecture"].lower()
    target = device["platformioTarget"]
    arch_token = arch.replace("-", "")
    is_nrf = arch.startswith("nrf52")
    # 1. Fast path: exact firmware image already exists -> jump straight to flashing
    existing_files = [p.name for p in work_dir.iterdir() if p.is_file()]
    cached_name = pick_best_match(existing_files, target, is_nrf)
    if cached_name:
        fw_path = work_dir / cached_name
        print(colored(f"Firmware ready (cached): {fw_path.name}","cyan"))
        return fw_path
    # 2. Find matching release asset
    asset = next(
        (
            a for a in release.get("assets", [])
            if a["name"].lower().startswith("firmware-")
            and a["name"].endswith(".zip")
            and arch_token in a["name"].lower().replace("-", "")
        ),
        None,
    )
    if not asset:
        raise RuntimeError(f"No firmware zip found for architecture '{arch}' in {release['tag_name']}.")
    zip_path = work_dir / asset["name"]
    # 3. Download zip only if not already cached
    if zip_path.exists():
        print(f"Using cached archive: {zip_path.name}")
    else:
        part_path = zip_path.with_suffix(".zip.part")
        print(f"Downloading {asset['name']}...")
        with requests.get(asset["browser_download_url"], stream=True, timeout=60) as r:
            r.raise_for_status()
            with open(part_path, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        part_path.replace(zip_path)
    # 4. Extract ONLY the single file needed for this board
    with zipfile.ZipFile(zip_path, "r") as zf:
        member = pick_best_match(zf.namelist(), target, is_nrf)
        if not member:
            raise RuntimeError(f"Could not find firmware for '{target}' inside {asset['name']}.")
        fw_path = work_dir / Path(member).name
        print(f"Extracting {fw_path.name}...")
        with zf.open(member) as src, open(fw_path, "wb") as dst:
            shutil.copyfileobj(src, dst)
    return fw_path

def flash_esp32(port: str, firmware_path: Path, full_erase: bool = True):
    if full_erase:
        print(colored(f"Erasing flash on {port}...","yellow"))
        esptool.main(["--port", port, "erase-flash"])
    print(colored(f"Flashing {firmware_path.name} to {port} at 0x0...","green"))
    esptool.main([
        "--port", port,
        "--baud", "921600",
        "write-flash",
        "-z",
        "0x0", str(firmware_path),
    ])
    print(colored("ESP32 flash complete!","green"))

def find_uf2_drive() -> Path | None:
    system = platform.system()
    roots: list[Path] = []
    if system == "Windows":
        roots = [Path(f"{letter}:/") for letter in string.ascii_uppercase if os.path.exists(f"{letter}:/")]
    elif system == "Darwin":
        roots = list(Path("/Volumes").iterdir())
    else:
        for base in (Path("/media"), Path("/run/media"), Path("/mnt")):
            if base.exists():
                roots.extend(base.glob("*"))
                roots.extend(base.glob("*/*"))
    for root in roots:
        if (root / "INFO_UF2.TXT").exists():
            return root
    return None

def flash_nrf52(port: str, uf2_path: Path, timeout_sec: int = 20):
    print(f"Triggering UF2 bootloader on {port} (1200 baud touch)...")
    try:
        with serial.Serial(port, baudrate=1200):
            time.sleep(0.2)
    except serial.SerialException:
        pass  # Port disconnects immediately when entering bootloader
    print("Waiting for UF2 USB drive to mount...")
    deadline = time.time() + timeout_sec
    drive = None
    while time.time() < deadline:
        drive = find_uf2_drive()
        if drive:
            break
        time.sleep(0.5)
    if not drive:
        raise RuntimeError(
            "Timed out waiting for UF2 drive. Double-tap the device's RESET button and try again."
        )
    dest = drive / uf2_path.name
    print(f"Copying {uf2_path.name} to {drive}...")
    shutil.copyfile(uf2_path, dest)
    print("nRF52 UF2 flash complete! Device will reboot automatically.")

def main():
    port = pick_serial_port()
    device = pick_device()
    release = pick_release()
    work_dir = Path("./firmware_downloads") / release["tag_name"]
    work_dir.mkdir(parents=True, exist_ok=True)
    fw_path = download_and_extract_firmware(release, device, work_dir)
    if device["architecture"].lower().startswith("nrf52"):
        flash_nrf52(port, fw_path)
    else:
        #erase = input("Perform full flash erase before writing? [Y/n]: ").strip().lower() != "n"
        erase = input(colored("Perform full flash erase before writing? [Y/n]: ", "cyan")).strip().lower() != "n"
        flash_esp32(port, fw_path, full_erase=erase)

if __name__ == "__main__":
    main()
