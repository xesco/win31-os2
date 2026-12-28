"""Rebuild Win16 applications and optional retail system modules in DOSBox."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from check_imports import module_name

ROOT = Path(__file__).resolve().parents[1]
# Keep a local disc extraction separate from the published build tools.
DISC = ROOT if (ROOT / "win31/win31").is_dir() else ROOT / "out/disc"
SOURCE = DISC / "win31/win31"
APPS = ("clock", "notepad", "calc")
INPUTS = (
    "dev/tools", "dev/inc", "dev/lib", "core/inc", "core/libw", "win386r/include",
    "core/shell/library/SHELL.DEF", "drivers/keyboard/KBD.DEF", "drivers/sound/SOUND.DEF",
    "core/kernel/KERNEL.DEF", "core/gdi/GDI.DEF", "core/user/USER.DEF", "sdk/commdlg",
)
STAGE_INPUTS = {
    "altcalc": ("apps/calc",),
    "apps": tuple(f"apps/{app}" for app in ("common", *APPS)),
    "kernel": ("core/kernel",),
    "user": ("core/user",),
    "gdi": ("core/gdi",),
    "shell": ("core/shell/library", "core/shell/progman", "core/shell/winfile",
              "core/shell/LSTRFNS.C", "core/shell/LSTRFNS.H"),
    "drivers": ("core/system", "drivers/comm", "drivers/keyboard",
                "drivers/mouse/msmouse", "drivers/display/4plane"),
    "winoldap": ("core/winoldap", "core/fonts/FONTS.ASM", "core/fonts/LINK4.EXE",
                 "core/fonts/system/vga", "core/fonts/fixed/vga"),
    "startup": ("core/winoldap/setup", "core/dosx"),
}
OUTPUTS = {
    "altcalc": ("apps/calc/CALC.EXE",),
    "libs": ("core/libw/LIBW.LIB", "core/libw/KERNEL.LIB", "core/libw/SHELL.LIB"),
    "apps": ("sdk/commdlg/COMMDLG.DLL", "sdk/commdlg/COMMDLG.LIB",
             *(f"apps/{app}/{app.upper()}.EXE" for app in APPS)),
    "kernel": ("core/kernel/retail2/KRNL286.EXE", "core/kernel/retail3/KRNL386.EXE"),
    "user": ("core/user/retail/USER.EXE", "core/user/retail/USER.LIB"),
    "gdi": ("core/gdi/retail/GDI.EXE", "core/gdi/GDI.LIB", "core/gdi/truetype/T2_WIN.LIB"),
    "shell": ("core/shell/library/SHELL.DLL", "core/shell/progman/PROGMAN.EXE",
              "core/shell/winfile/lfn/WINFILE.EXE"),
    "drivers": ("core/system/SYSTEM.DRV", "drivers/comm/COMM.DRV", "drivers/keyboard/KBD.DRV",
                "drivers/mouse/msmouse/MSCMOUSE.DRV", "drivers/display/4plane/vga/VGA.DRV"),
    "winoldap": ("core/winoldap/swapper/WSWAP.EXE", "core/winoldap/swapper/DSWAP.EXE",
                 "core/winoldap/woa286rm/WINOLDAP.MOD",
                 "core/winoldap/grabbers/vga/vgacolor/VGACOLOR.2GR",
                 "core/fonts/system/vga/VGASYS.FON", "core/fonts/fixed/vga/VGAFIX.FON",
                 "core/fonts/fixed/vga/VGAOEM.FON"),
    "startup": ("core/winoldap/setup/WIN.COM", "core/dosx/retail/DOSX.EXE",
                "../sonic/mmsound/MMSOUND.DRV"),
}


def check_module(path, data):
    if path.name == "WIN.COM":
        parts = ("WIN.CNF", "VGALOGO.LGO", "VGALOGO.RLE")
        if data != b"".join((path.parent / part).read_bytes() for part in parts):
            raise SystemExit("WIN.COM does not match the VGA startup components")
        return
    if path.suffix == ".2GR":
        if not data or data.startswith(b"MZ"):
            raise SystemExit("Expected a flat VGA grabber binary")
        return
    if path.name in ("DOSX.EXE", "WSWAP.EXE", "DSWAP.EXE"):
        last = int.from_bytes(data[2:4], "little")
        pages = int.from_bytes(data[4:6], "little")
        if data[:2] != b"MZ" or len(data) != (pages-1)*512 + (last or 512):
            raise SystemExit(f"Invalid {path.name} header or length")
        return
    ne = int.from_bytes(data[60:64], "little")
    if (data[:2] != b"MZ" or len(data) < ne + 64 or data[ne:ne+2] != b"NE"
            or data[ne+54] != 2 or data[ne+62:ne+64] not in (b"\x00\x03", b"\x0a\x03")):
        raise SystemExit(f"Expected a Windows 3.x NE executable in {path}")
    names = ne + int.from_bytes(data[ne+38:ne+40], "little")
    expected = module_name(path)
    if names >= len(data) or data[names+1:names+1+data[names]].upper() != expected.encode():
        raise SystemExit(f"Wrong module name in {path}")
    if path.name == "NOTEPAD.EXE" and b"Microsoft OS/2" not in data:
        raise SystemExit("Missing OS/2 dialog text in Notepad")


def stage_inputs(tree, inputs, source=SOURCE):
    for name in inputs:
        target = tree / name
        if (source / name).is_dir():
            shutil.copytree(source / name, target, dirs_exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, target)


def run_stage(stage, work, out):
    home = work / stage
    drive = home / "drive"
    tree = drive / "win31"
    if stage == "libs":
        stage_inputs(tree, INPUTS)
    else:
        shutil.copytree(work / "libs/drive/win31", tree)
        stage_inputs(tree, STAGE_INPUTS[stage])
        if stage == "altcalc":
            # Use the alternate math library only in the desktop staging tree.
            for name, old, new in (("MAKEFILE", b"-FPc", b"-FPa"),
                                   ("SCICALC.LNK", b"mlibcew", b"mlibcaw")):
                path = tree / "apps/calc" / name
                data = path.read_bytes()
                if old not in data:
                    raise SystemExit(f"Missing {old!r} in {path}")
                path.write_bytes(data.replace(old, new))
        if stage == "shell":
            shutil.copyfile(out / "COMMDLG.LIB", tree / "sdk/commdlg/COMMDLG.LIB")
        if stage == "startup":
            for name in ("BOOTTEST.C", "BOOTTEST.DEF"):
                text = (ROOT / "tools/desktop" / name).read_text(encoding="ascii")
                (drive / name).write_bytes(text.replace("\n", "\r\n").encode("ascii"))
            sonic = drive / "sonic"
            stage_inputs(sonic, ("inc", "rinc", "mmsound", "mmsystem/MMDDK.INC",
                                 "mmsystem/MMSYSTEM.INC", "tools/bin/TOUCH.EXE"),
                         SOURCE.parent / "sonic")
            (sonic / "bin").mkdir()
    batch = (ROOT / "tools/apps.bat").read_text(encoding="ascii")
    (drive / "APPS.BAT").write_bytes(batch.replace("\n", "\r\n").encode("ascii"))
    command = [
        "dosbox-staging", "--noprimaryconf", "--nolocalconf",
        "--set", "output=texture", "--set", "nosound=true", "--set", "cpu_cycles=150000",
        "-c", "mount d .", "-c", "config -securemode", "-c", rf"d:\apps.bat {stage}", "--exit",
    ]
    env = dict(os.environ, HOME=str(home), SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
    print(f"Building {stage}", flush=True)
    try:
        with (out / f"dosbox-{stage}.log").open("wb") as log:
            subprocess.run(command, cwd=drive, env=env, stdout=log,
                           stderr=subprocess.STDOUT, check=True, timeout=900)
    finally:
        for log in drive.glob("*.LOG"):
            if not log.is_symlink():
                shutil.copyfile(log, out / log.name)
    if not (drive / "DONE.TXT").is_file():
        raise SystemExit(f"DOS build failed for {stage}. Check the logs in {out}")
    if stage == "startup":
        helper = drive / "BOOTTEST.EXE"
        check_module(helper, helper.read_bytes())
        shutil.copyfile(helper, out / helper.name)
    destination = out / "desktop" if stage == "altcalc" else out
    destination.mkdir(exist_ok=True)
    for name in OUTPUTS[stage]:
        path = tree / name
        data = path.read_bytes()
        if path.suffix == ".LIB":
            if data[:1] != b"\xf0":
                raise SystemExit(f"Expected an OMF library in {path}")
        else:
            check_module(path, data)
            if path.suffix in (".EXE", ".DLL", ".DRV", ".MOD"):
                # The original makefiles sometimes rename just one of these files.
                stem = "MOUSE" if path.name == "MSCMOUSE.DRV" else path.stem
                map_stem = "KERNEL" if stage == "kernel" else stem
                if path.name == "WINOLDAP.MOD":
                    map_stem = "WINNEWAP"
                shutil.copyfile(path.with_name(map_stem + ".MAP"), destination / (path.stem + ".MAP"))
                shutil.copyfile(path.with_name(stem + ".SYM"), destination / (path.stem + ".SYM"))
        target = destination / path.name
        target.write_bytes(data)
        print(hashlib.sha256(data).hexdigest(), target.relative_to(out), flush=True)


def build(args, out):
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        run_stage("libs", work, out)
        stages = ["apps"]
        if args.core or args.desktop:
            stages.extend(("kernel", "user", "gdi"))
        if args.desktop:
            stages.extend(("drivers", "startup", "winoldap", "altcalc"))
        with ThreadPoolExecutor(max_workers=len(stages)) as pool:
            jobs = [pool.submit(run_stage, stage, work, out) for stage in stages]
            if args.desktop:
                # File Manager links against the common dialogs built with the apps.
                jobs[0].result()
                jobs.append(pool.submit(run_stage, "shell", work, out))
            for job in jobs:
                job.result()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", action="store_true", help="also build both kernels, USER and GDI")
    parser.add_argument("--desktop", action="store_true",
                        help="include the core, shell, managers, drivers and VGA startup")
    args = parser.parse_args()
    if not (SOURCE / "BUILD.BAT").is_file():
        parser.error("Missing local Win31 files. See 'Prepare the disc' in docs/build.md.")
    if not shutil.which("dosbox-staging"):
        raise SystemExit("Add dosbox-staging to PATH first.")
    target = "desktop" if args.desktop else "core" if args.core else "apps"
    result = ROOT / "out" / target
    result.parent.mkdir(exist_ok=True)
    if result.is_symlink() or (result.exists() and not (result / ".built").is_file()):
        parser.error(f"Move {result} aside before building. It is not a managed build directory.")
    # Keep the last successful build available until every stage passes.
    staging = Path(tempfile.mkdtemp(prefix=f".{target}-", dir=result.parent))
    out = staging / "build"
    out.mkdir()
    print(f"Building {result}", flush=True)
    try:
        build(args, out)
    except BaseException:
        print(f"Build failed. Logs and partial results in {out}", flush=True)
        raise
    (out / ".built").touch()
    previous = staging / "previous"
    if result.exists():
        result.rename(previous)
    try:
        out.rename(result)
    except OSError:
        if previous.exists() and not result.exists():
            previous.rename(result)
        raise
    shutil.rmtree(staging)
    print(f"Logs and results in {result}", flush=True)


if __name__ == "__main__":
    main()
