# Rebuilding the Windows 3.1 desktop

[Discoveries](../README.md) · [Source map](architecture.md) · [Build order](#build-order) · [Diagnostics](#diagnostics)

The [build script](../tools/build_apps.py) runs the archived makefiles and tools in [DOSBox Staging](https://www.dosbox-staging.org/).
Use Python 3.9 or later and `dosbox-staging` on your PATH.
The tested host was Apple Silicon macOS with Python 3.13.7 and DOSBox Staging 0.83.1.

## Prepare the disc

Select `Win31.bin` from the [Win31 CD files on the Internet Archive](https://archive.org/download/ibm-os2-v2.x-windows-3.1-source-code/). Save it one directory above the repository.
From the repository root, extract it once into the ignored `out/disc/` directory.

```sh
mkdir -p out
python3 tools/disc.py extract ../Win31.bin out/disc
python3 tools/disc.py verify ../Win31.bin out/disc
```

The [extractor](../tools/disc.py) checks the SHA-256 of the specific MODE1/2352 dump before writing to a new directory.
It restores Joliet names and file timestamps. Verification checks 15,071 files totaling 180,765,724 bytes.
The dump log records one skipped sector. An independent check of the sector error detection codes found one mismatch at sector 100,493. The filesystem ends at sector 100,340, so the mismatch lies outside the file data.

If a previous extraction already exists at the repository root (`win31/win31/BUILD.BAT` and `readme.txt`), the builder uses it first. Skip extraction and run `python3 tools/disc.py verify ../Win31.bin .` instead.
Keep the disc, its files and all build outputs out of Git. The numbered references in these notes give paths relative to the extracted disc.

## Build and run the desktop

Run the build from the repository root. It runs historical compilers in temporary DOS drives.

```sh
python3 tools/build_apps.py --desktop
```

The build prints a new output directory under `out/`. Substitute that directory for `out/apps-XXXXXXXX` below.

```sh
python3 tools/run_desktop.py out/apps-XXXXXXXX
```

Program Manager starts with File Manager, Notepad, Clock, and Calculator. To quit, choose **File > Exit Windows** in Program Manager.
Each launch creates a new guest drive under `out/run-*/drive`. Files you save stay there. Later launches start fresh.

The launcher uses `desktop/CALC.EXE`, built with the alternate math library on the CD.
The [historical build](#two-calculator-builds) stays at the root of the output directory and still needs `WIN87EM.DLL`.

## Test without opening a window

```sh
python3 tools/run_desktop.py --test out/apps-XXXXXXXX
```

The test checks imports against both kernels, boots standard mode, verifies five visible windows and seven Calculator results, and returns to DOS.
The guest drive contains `DESKTOP.BMP`, `CALC.TXT`, and `WINDOWS/BOOTLOG.TXT`.

## Compare the build with local reference files

Run these commands from the build output directory.

```sh
shasum -a 256 -c ../../tools/apps.sha256
shasum -a 256 -c ../../tools/core.sha256
shasum -a 256 -c ../../tools/desktop.sha256
python3 ../../tools/check_imports.py --desktop .
```

For a smaller build, `python3 tools/build_apps.py --core` produces the application and core sets.
Use `python3 tools/check_imports.py out/apps-XXXXXXXX` to check those modules.
With no options, `build_apps.py` builds the common dialogs, supporting libraries, Clock, Notepad, and Calculator.

## Build order

[APPS.BAT](../tools/apps.bat) sets the tool, library, and header paths under `D:\WIN31`.
The Python script disables the user's DOSBox configuration and enables secure mode after it mounts a temporary drive.
Each stage gets a separate copy of the shared library build. The core stages can run alongside the applications.

| Stage | Build inputs and results |
| --- | --- |
| Shared libraries | The LIBW makefile[^disc1] assembles `PROFC.OBJ` and uses KERNEL, USER, GDI, keyboard, and sound definitions for `LIBW.LIB`. It also builds `KERNEL.LIB` and `SHELL.LIB`. |
| Common dialogs | The SDK makefile[^disc2] links `COMMDLG.DLL`, strips private definitions with MKPUBLIC, and generates `COMMDLG.LIB` with IMPLIB. It binds resources and runs CONVDLL. |
| Applications | Clock, Notepad, and Calculator use `NMAKE OS2=1` with US resources. Notepad includes the OS/2 About dialog. |
| KERNEL[^disc3] | XMSMAKE builds `KRNL286.EXE` and `KRNL386.EXE` in separate directories with the retail flags from the core makefile[^disc4]. Both identify themselves as KERNEL. |
| USER[^disc5] | The retail target generates a linker input file with SED and links `USER.EXE` against `SNOCRTD` and the rebuilt `LIBW`. |
| GDI[^disc6] | The retail target builds the TrueType engine[^disc7]. The linker uses `T2_WIN`, `SNOCRTD`, `KERNEL`, and `MDLLCEW` for `GDI.EXE`. |

The C library makefile[^disc8] combines archived runtime libraries.
It copies `MLIBCEW.LIB` while making `MDLLCEW.LIB` but omits that prerequisite from its dependency list.
The batch file builds `MLIBCEW.LIB` first to avoid an incomplete library.

The build still uses archived compilers, runtime objects, libraries, and headers.
It does not copy `win386r/lib` into DOSBox. The OS2 macro applies to the three application builds.
The kernel, USER, and GDI targets use the standard retail settings in this tree.

## Standard-mode desktop

The `--desktop` option includes the core targets and a second Calculator build.

| Stage | What it builds |
| --- | --- |
| Shell[^disc9] | SHELL.DLL, Program Manager, and File Manager with long filename support. File Manager links against the freshly built COMMDLG.LIB. |
| Drivers | SYSTEM[^disc10], COMM[^disc11], IBM-compatible keyboard[^disc12], Microsoft mouse[^disc13], and four-plane VGA[^disc14]. |
| Startup | The VGA startup target[^disc15] joins WIN.CNF, VGALOGO.LGO, and VGALOGO.RLE into WIN.COM. It uses the supplied LIMPAT.OBJ. The DOS extender[^disc16] uses the retail settings. |
| Sound | The Sonic makefile[^disc17] builds MMSOUND.DRV with `DEBUG=NO`. Its module definition[^disc18] exports SOUND. |
| DOS application support | WINOLDAP.MOD[^disc19], the Windows swapper[^disc20], the DOS swapper[^disc21], the VGA grabber[^disc22], and three VGA bitmap fonts. |

The [launcher](../tools/run_desktop.py) prepares a fresh C drive. It uses a minimal [SYSTEM.INI](../tools/desktop/SYSTEM.INI)
based on the setup template[^disc23]. The empty network driver entry disables the lookup for NETWORK.DRV.
The launcher starts `WIN /S /B` for standard mode with boot logging. Reversing the switches left Program Manager trying to open a file named `/s` during testing.

[BOOTTEST.C](../tools/desktop/BOOTTEST.C) is a new Win16 helper built with the archived compiler.
Program Manager starts it through the Load entry in WIN.INI. It opens File Manager, Notepad, Clock, and Calculator and arranges the windows.
In test mode, the helper checks each window class and visibility, captures the 640 by 480 VGA screen through GDI, and calls ExitWindows.
The host checks the boot log, the guest success marker, the screenshot, and the return to DOS.

## Two Calculator builds

The original makefile[^disc24] uses `-FPc`.
The linker file[^disc25] selects `MLIBCEW.LIB`, which pulls in `MLIBFPW.LIB`.
The resulting `CALC.EXE` imports `WIN87EM` ordinal 1. The CD includes the import library[^disc26], but no runtime DLL was found.

The `altcalc` stage edits only temporary copies of those two build files. It uses `-FPa` and
`MLIBCAW.LIB`[^disc27] to link the archived `MLIBFAW.LIB` math routines directly.
Both builds use the same C sources and `OS2=1`. The stage writes the new executable, map, and symbols under `desktop/`.
The launcher copies only this executable to `C:\WINDOWS\CALC.EXE`. See `ALTLIB.LOG` and `ALTCALC.LOG` for the build logs.

With `--test`, the helper sends button commands to the Calculator window and records its display in `C:\CALC.TXT`.
The host checks 12 + 30, 0.1 + 0.2, 8 × 9, √81, 1 ÷ 8, the error for 1 ÷ 0, and 7 ÷ 2 after clearing the error.
These checks leave scientific functions and numerical equivalence with the historical build unverified.

## Verification

The build checks DOS completion markers, library headers, Windows New Executable headers, module names, and the OS/2 string in Notepad.
The [application hashes](../tools/apps.sha256), [core hashes](../tools/core.sha256), and [desktop hashes](../tools/desktop.sha256) describe local builds. No comparison with shipped binaries or OS/2 runtime test has been performed.

The application hashes changed when the rebuilt import libraries replaced the bundled copies in an earlier build.
After normalizing the NE checksum, module order, and relocation records, the old and new application files matched byte for byte.

The [import checker](../tools/check_imports.py) reads NE segment relocations and looks up each imported ordinal in the target module's export table.
It counts each caller, module, and ordinal combination once. It checks both kernel variants separately.
The core check uses the historical Calculator and resolves 726 imports with each kernel. It lists external modules separately.
The desktop check uses `desktop/CALC.EXE`, includes `BOOTTEST.EXE`, and resolves 1,521 imports with each kernel.
It rejects every unresolved static import. The DOS startup binaries are outside the count.
It cannot verify dynamic lookups, calling conventions, or runtime behavior.

## Diagnostics

Start with `dosbox-<stage>.log` for emulator failures. For tool errors, check the corresponding DOS log.

| Log | Observed diagnostics |
| --- | --- |
| `IMP.LOG` | LIB reports duplicate definitions of `__GP` and `WEP`. |
| `KRNL286.LOG`, `KRNL386.LOG` | MASM reports short jumps and operand-size warnings. |
| `USER.LOG`, `GDI.LOG` | The compiler skips some global optimizations. RC marks a GDI segment for preload. |
| `COMMDLG.LOG` | The compiler reports assignments inside conditions and unused parameters. |
| `CLOCK.LOG`, `NOTEPAD.LOG` | The compiler reports conflicting `ShellAbout` declarations. Clock's intermediate resource executable lacks a stack and entry point. |
| `CALC.LOG` | Signed and unsigned comparisons, unused variables, application type, and segment preload warnings. |

## Scope

The wrapper bypasses the synchronization and file migration steps in BUILD.BAT[^disc28].
It provides a minimal DOS-hosted desktop. It does not produce installation media or test OS/2 integration, enhanced mode, networking, or sound output.

[^disc1]: `win31/win31/core/libw/MAKEFILE`
[^disc2]: `win31/win31/sdk/commdlg/MAKEFILE`
[^disc3]: `win31/win31/core/kernel/MAKEFILE`
[^disc4]: `win31/win31/core/MAKEFILE`
[^disc5]: `win31/win31/core/user/MAKEFILE`
[^disc6]: `win31/win31/core/gdi/MAKEFILE`
[^disc7]: `win31/win31/core/gdi/truetype/MAKEFILE`
[^disc8]: `win31/win31/core/libw/clib/MAKEFILE`
[^disc9]: `win31/win31/core/shell/MAKEFILE`
[^disc10]: `win31/win31/core/system/SYSTEM`
[^disc11]: `win31/win31/drivers/comm/MAKEFILE`
[^disc12]: `win31/win31/drivers/keyboard/MAKEFILE`
[^disc13]: `win31/win31/drivers/mouse/msmouse/MOUSE1`
[^disc14]: `win31/win31/drivers/display/4plane/vga/MAKEFILE`
[^disc15]: `win31/win31/core/winoldap/setup/MAKEFILE`
[^disc16]: `win31/win31/core/dosx/MAKEFILE`
[^disc17]: `win31/sonic/mmsound/MAKEFILE`
[^disc18]: `win31/sonic/mmsound/MMSOUND.DEF`
[^disc19]: `win31/win31/core/winoldap/woa286rm/WINNEWAP`
[^disc20]: `win31/win31/core/winoldap/swapper/WINOLDAP`
[^disc21]: `win31/win31/core/winoldap/swapper/MAKEFILE`
[^disc22]: `win31/win31/core/winoldap/grabbers/vga/vgacolor/MAKEFILE`
[^disc23]: `win31/win31/apps/setup/SYSTEM.SRC`
[^disc24]: `win31/win31/apps/calc/MAKEFILE:12`
[^disc25]: `win31/win31/apps/calc/SCICALC.LNK`
[^disc26]: `win31/win31/dev/lib/WIN87EM.LIB`
[^disc27]: `win31/win31/core/libw/clib/MAKEFILE:39`
[^disc28]: `win31/win31/BUILD.BAT`
