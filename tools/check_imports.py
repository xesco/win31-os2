"""Check static ordinal imports between rebuilt Windows NE modules."""
import argparse
from pathlib import Path
from struct import unpack_from


DESKTOP_CALC = Path("desktop/CALC.EXE")


def inspect_module(path):
    data = path.read_bytes()

    def word(offset):
        return unpack_from("<H", data, offset)[0]

    def name(offset):
        size = data[offset]
        return data[offset+1:offset+1+size].decode("ascii").upper()

    ne = unpack_from("<I", data, 60)[0]
    if data[:2] != b"MZ" or data[ne:ne+2] != b"NE":
        raise ValueError(f"{path} is not an NE module")
    module = name(ne + word(ne + 0x26))
    # Bundles group consecutive ordinals by segment. Segment 0 marks a gap.
    entry = ne + word(ne + 4)
    end = entry + word(ne + 6)
    ordinal = 1
    exports = set()
    while entry < end and data[entry]:
        count, segment = data[entry:entry+2]
        entry += 2
        if segment:
            width = 6 if segment == 0xff else 3
            for index in range(count):
                if data[entry] & 1:
                    exports.add(ordinal + index)
                entry += width
        ordinal += count

    references = ne + word(ne + 0x28)
    names = ne + word(ne + 0x2a)
    modules = [name(names + word(references + 2*i)) for i in range(word(ne + 0x1e))]
    imports = set()
    table = ne + word(ne + 0x22)
    shift = word(ne + 0x32) or 9
    for i in range(word(ne + 0x1c)):
        sector, length, flags, _ = unpack_from("<4H", data, table + 8*i)
        if not sector or not flags & 0x100:
            continue
        # The relocation count and records follow the file-backed segment.
        offset = (sector << shift) + (length or 65536)
        for j in range(word(offset)):
            record = offset + 2 + 8*j
            kind = data[record+1] & 3
            if kind in (1, 2):
                module_id = word(record+4)
                if not 1 <= module_id <= len(modules):
                    raise ValueError(f"{path}: invalid module reference {module_id}")
                target = modules[module_id-1]
                symbol = word(record+6)
                imports.add((target, symbol if kind == 1 else name(names + symbol)))
    return module, exports, imports


def module_name(path):
    aliases = {"KRNL286": "KERNEL", "KRNL386": "KERNEL", "KBD": "KEYBOARD",
               "MSCMOUSE": "MOUSE", "VGA": "DISPLAY", "MMSOUND": "SOUND",
               "VGASYS": "FONTS", "VGAFIX": "FIXFONTS", "VGAOEM": "OEMFONTS"}
    return aliases.get(path.stem, path.stem)


def check_imports(folder, desktop=False):
    files = ("CLOCK.EXE", "CALC.EXE", "NOTEPAD.EXE", "COMMDLG.DLL",
             "USER.EXE", "GDI.EXE", "KRNL286.EXE", "KRNL386.EXE")
    if desktop:
        files += ("BOOTTEST.EXE", "SYSTEM.DRV", "COMM.DRV", "KBD.DRV", "VGA.DRV", "MSCMOUSE.DRV",
                  "MMSOUND.DRV", "SHELL.DLL", "PROGMAN.EXE", "WINFILE.EXE",
                  "WINOLDAP.MOD", "VGASYS.FON", "VGAFIX.FON", "VGAOEM.FON")
    modules = {}
    for filename in files:
        path = folder / filename
        if desktop and filename == DESKTOP_CALC.name:
            path = folder / DESKTOP_CALC
            if not path.is_file():
                raise SystemExit(f"Missing {path}. Rebuild with build_apps.py --desktop.")
        module, exports, imports = inspect_module(path)
        expected = module_name(Path(filename))
        if module != expected:
            raise ValueError(f"Expected {expected} in {filename}, got {module}")
        modules[filename] = (module, exports, imports)

    external = set()
    for kernel in ("KRNL286.EXE", "KRNL386.EXE"):
        providers = {name: exports for file, (name, exports, _) in modules.items()
                     if name != "KERNEL" or file == kernel}
        checked = 0
        for file, (name, _, imports) in modules.items():
            if name == "KERNEL" and file != kernel:
                continue
            for target, symbol in imports:
                if target not in providers:
                    if desktop:
                        raise ValueError(f"{file}: unexpected external import {target}.{symbol}")
                    external.add(target)
                elif isinstance(symbol, str):
                    raise ValueError(f"{file}: named import {target}.{symbol} needs a name check")
                elif symbol not in providers[target]:
                    raise ValueError(f"{file}: missing {target}.{symbol} with {kernel}")
                else:
                    checked += 1
        print(f"{kernel}: verified {checked} static ordinal imports between rebuilt modules")
    if external:
        print("External modules left unchecked:", ", ".join(sorted(external)))
    else:
        print("No unresolved static imports.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="output directory of build_apps.py --core")
    parser.add_argument("--desktop", action="store_true", help="require the desktop and drivers")
    args = parser.parse_args()
    check_imports(args.folder, args.desktop)
