"""Start the rebuilt Windows desktop in a fresh DOSBox Staging drive."""
import argparse
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile

from check_imports import DESKTOP_CALC, check_imports

HERE = Path(__file__).resolve().parent
WINDOWS = ("WIN.COM", "PROGMAN.EXE", "WINFILE.EXE", "BOOTTEST.EXE", "NOTEPAD.EXE", "CLOCK.EXE")
SYSTEM = (
    "DOSX.EXE", "WSWAP.EXE", "DSWAP.EXE", "WINOLDAP.MOD", "VGACOLOR.2GR",
    "KRNL286.EXE", "KRNL386.EXE", "USER.EXE", "GDI.EXE", "SHELL.DLL", "COMMDLG.DLL",
    "SYSTEM.DRV", "VGA.DRV", "KBD.DRV", "MSCMOUSE.DRV", "MMSOUND.DRV", "COMM.DRV",
    "VGASYS.FON", "VGAFIX.FON", "VGAOEM.FON",
)


def dos_text(path, text):
    path.write_bytes(text.replace("\n", "\r\n").encode("ascii"))


def prepare(build, drive, test):
    windows = drive / "WINDOWS"
    system = windows / "SYSTEM"
    system.mkdir(parents=True)
    for folder, files in ((windows, WINDOWS), (system, SYSTEM)):
        for name in files:
            shutil.copyfile(build / name, folder / name)
    shutil.copyfile(build / DESKTOP_CALC, windows / DESKTOP_CALC.name)
    for name in ("SYSTEM.INI", "WELCOME.TXT"):
        dos_text(windows / name, (HERE / "desktop" / name).read_text(encoding="ascii"))
    dos_text(windows / "WIN.INI", f"[windows]\nload=boottest.exe\n[BootTest]\nCapture={int(test)}\n")
    dos_text(drive / "START.BAT", r"""@echo off
c:
cd \windows
path c:\windows;c:\windows\system;z:\
win /s /b
echo returned > c:\done.txt
exit
""")


def verify(drive):
    boot = (drive / "WINDOWS/BOOTLOG.TXT").read_text(encoding="cp437").lower()
    for module in ("system.drv", "kbd.drv", "mscmouse.drv", "vga.drv", "mmsound.drv",
                   "comm.drv", "gdi.exe", "user.exe", "shell.dll", "progman.exe"):
        if f"loadsuccess = {module}" not in boot:
            raise SystemExit(f"Missing successful load of {module} in BOOTLOG.TXT")
    if not (drive / "CALC.TXT").exists():
        raise SystemExit("Calculator did not report any results.")
    results = (drive / "CALC.TXT").read_text(encoding="ascii").splitlines()
    expected = ["42.", "0.3", "72.", "9.", "0.125", "Cannot divide by zero.", "3.5"]
    if [line.strip() for line in results] != expected:
        raise SystemExit(f"Unexpected Calculator results: {results!r}")
    passed = drive / "PASSED.TXT"
    if not passed.exists() or passed.read_bytes() != b"PASS" or not (drive / "DONE.TXT").exists():
        raise SystemExit("The guest did not confirm all five windows, the serial mouse and the return to DOS.")
    image = drive / "DESKTOP.BMP"
    data = image.read_bytes()
    if data[:2] != b"BM" or len(data) != 118 + 640*480//2 or len(set(data[118:])) < 4:
        raise SystemExit(f"Invalid or blank VGA capture in {image}")
    print(f"Program Manager, File Manager, Notepad, Clock and Calculator passed. Capture: {image}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path, nargs="?", default=HERE.parent / "out/desktop",
                        help="desktop build directory (default: %(default)s)")
    parser.add_argument("--test", action="store_true", help="capture the screen and exit automatically")
    args = parser.parse_args()
    if not args.build.is_dir():
        builder = shlex.quote(os.path.relpath(HERE / "build_apps.py"))
        parser.error(f"Missing {args.build}. Run python3 {builder} --desktop first.")
    if not shutil.which("dosbox-staging"):
        parser.error("Add dosbox-staging to PATH first.")
    check_imports(args.build, desktop=True)
    out = HERE.parent / "out"
    out.mkdir(exist_ok=True)
    home = Path(tempfile.mkdtemp(prefix="run-", dir=out))
    drive = home / "drive"
    print(f"Guest C drive: {drive}", flush=True)
    prepare(args.build, drive, args.test)
    command = [
        "dosbox-staging", "--noprimaryconf", "--nolocalconf", "--set", "output=texture",
        "--set", "nosound=true", "--set", "cpu_cycles=150000",
        # Under DOS, MSCMOUSE.DRV probes the serial ports instead of using INT 33h.
        "--set", "serial1=mouse model:2button", "-c", "mount c .",
        "-c", "config -securemode", "-c", r"c:\start.bat", "--exit",
    ]
    env = dict(os.environ, HOME=str(home))
    if args.test:
        env.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
    try:
        with (home / "dosbox.log").open("wb") as log:
            subprocess.run(command, cwd=drive, env=env, stdout=log, stderr=subprocess.STDOUT,
                           check=True, timeout=60 if args.test else None)
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as error:
        raise SystemExit(f"DOSBox failed. See {home / 'dosbox.log'} and the guest boot log.") from error
    if args.test:
        verify(drive)


if __name__ == "__main__":
    main()
