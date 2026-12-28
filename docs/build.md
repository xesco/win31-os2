# Rebuilding the Windows 3.1 desktop

The [build script](../tools/build_apps.py) runs the archived makefiles and tools in [DOSBox Staging](https://www.dosbox-staging.org/).
Use Python 3.9 or later and `dosbox-staging` on your PATH.
The tested host was Apple Silicon macOS with Python 3.13.7 and DOSBox Staging 0.83.1.

## Prepare the disc

Download `Win31.bin` from the [Win31 CD files on the Internet Archive](https://archive.org/download/ibm-os2-v2.x-windows-3.1-source-code/).
Run every command in this guide from the folder containing `Win31.bin`. If you haven't cloned the repository yet, clone it there as `source/`.

```sh
git clone https://github.com/xesco/win31-os2.git source
```

You should now see `Win31.bin` and `source/` side by side. If your checkout has a different name, replace `source/` in each path with that name.
Extract the disc once into `source/out/disc/`.

```sh
python3 source/tools/disc.py extract Win31.bin source/out/disc
```

The [extractor](../tools/disc.py) checks the SHA-256 of the specific MODE1/2352 dump before writing to a new directory.
It restores Joliet names and file timestamps and verifies 15,071 files totaling 180,765,724 bytes.
If the output directory already exists, the same command verifies its contents without overwriting files.
The dump log records one skipped sector. An independent check of the sector error detection codes found one mismatch at sector 100,493. The filesystem ends at sector 100,340, so the mismatch lies outside the file data.

If you already have `source/win31/win31/BUILD.BAT` and `source/readme.txt`, the builder uses that extraction first. You can skip extraction and run `python3 source/tools/disc.py verify Win31.bin source` instead.
Keep the disc, its files and all build outputs out of Git. The [source references](references.md#build-guide) give paths relative to the extracted disc.

## Build and run the desktop

After [preparing the disc](#prepare-the-disc), run both commands from the folder containing `Win31.bin` and `source/`.

```sh
python3 source/tools/build_apps.py --desktop
python3 source/tools/run_desktop.py
```

Click once inside the DOSBox window to capture the mouse. Subsequent clicks go to Windows.
To [release the mouse](https://www.dosbox-staging.org/0.83/manual/appendices/shortcuts/#input), middle-click or press **Cmd+F10** on macOS or **Ctrl+F10** on Windows and Linux.

To launch again, run just `python3 source/tools/run_desktop.py`. Each successful build with `--desktop` replaces
`source/out/desktop`. If compilation fails, the launcher still uses the last successful build.

Program Manager starts with File Manager, Notepad, Clock, and Calculator. To quit, choose **File > Exit Windows** in Program Manager.
Each launch creates a new guest drive under `source/out/run-*/drive`. Files you save stay there. Later launches start fresh.

The launcher uses `source/out/desktop/desktop/CALC.EXE`, built with the alternate math library on the CD.
The [historical build](#two-calculator-builds) at `source/out/desktop/CALC.EXE` still needs `WIN87EM.DLL`.

## Test without opening a window

```sh
python3 source/tools/run_desktop.py --test
```

The test checks imports against both kernels and boots standard mode. It verifies that the driver detected a two-button mouse on COM1, checks five visible windows and seven Calculator results, then returns to DOS.
The guest drive contains `DESKTOP.BMP`, `CALC.TXT`, and `WINDOWS/BOOTLOG.TXT`.

## Compare the build with local reference files

Check the desktop files against the reference hashes and verify their imports.

```sh
sed 's|  |  source/out/desktop/|' source/tools/apps.sha256 source/tools/core.sha256 source/tools/desktop.sha256 | shasum -a 256 -c -
python3 source/tools/check_imports.py --desktop source/out/desktop
```

For a smaller build, `python3 source/tools/build_apps.py --core` produces the application and core sets in `source/out/core`.
Use `python3 source/tools/check_imports.py source/out/core` to check those modules.
With no options, `python3 source/tools/build_apps.py` builds the common dialogs, supporting libraries, Clock, Notepad, and Calculator in `source/out/apps`.

## Build order

[APPS.BAT](../tools/apps.bat) sets the tool, library, and header paths under `D:\WIN31`.
The Python script disables the user's DOSBox configuration and enables secure mode after it mounts a temporary drive.
Each stage gets a separate copy of the shared library build. The core stages can run alongside the applications.

| Stage | Build inputs and results |
| --- | --- |
| Shared libraries | The LIBW makefile<sup>[157](references.md#ref-157)</sup> assembles `PROFC.OBJ` and uses KERNEL, USER, GDI, keyboard, and sound definitions for `LIBW.LIB`. It also builds `KERNEL.LIB` and `SHELL.LIB`. |
| Common dialogs | The SDK makefile<sup>[158](references.md#ref-158)</sup> links `COMMDLG.DLL`, strips private definitions with MKPUBLIC, and generates `COMMDLG.LIB` with IMPLIB. It binds resources and runs CONVDLL. |
| Applications | Clock, Notepad, and Calculator use `NMAKE OS2=1` with US resources. Notepad includes the OS/2 About dialog. |
| KERNEL<sup>[159](references.md#ref-159)</sup> | XMSMAKE builds `KRNL286.EXE` and `KRNL386.EXE` in separate directories with the retail flags from the core makefile<sup>[160](references.md#ref-160)</sup>. Both identify themselves as KERNEL. |
| USER<sup>[161](references.md#ref-161)</sup> | The retail target generates a linker input file with SED and links `USER.EXE` against `SNOCRTD` and the rebuilt `LIBW`. |
| GDI<sup>[162](references.md#ref-162)</sup> | The retail target builds the TrueType engine<sup>[163](references.md#ref-163)</sup>. The linker uses `T2_WIN`, `SNOCRTD`, `KERNEL`, and `MDLLCEW` for `GDI.EXE`. |

The C library makefile<sup>[164](references.md#ref-164)</sup> combines archived runtime libraries.
It copies `MLIBCEW.LIB` while making `MDLLCEW.LIB` but omits that prerequisite from its dependency list.
The batch file builds `MLIBCEW.LIB` first to avoid an incomplete library.

The build still uses archived compilers, runtime objects, libraries, and headers.
It does not copy `win386r/lib` into DOSBox. The OS2 macro applies to the three application builds.
The kernel, USER, and GDI targets use the standard retail settings in this tree.

## Standard-mode desktop

The `--desktop` option includes the core targets and a second Calculator build.

| Stage | What it builds |
| --- | --- |
| Shell<sup>[165](references.md#ref-165)</sup> | SHELL.DLL, Program Manager, and File Manager with long filename support. File Manager links against the freshly built COMMDLG.LIB. |
| Drivers | SYSTEM<sup>[166](references.md#ref-166)</sup>, COMM<sup>[167](references.md#ref-167)</sup>, IBM-compatible keyboard<sup>[168](references.md#ref-168)</sup>, Microsoft mouse<sup>[169](references.md#ref-169)</sup>, and four-plane VGA<sup>[170](references.md#ref-170)</sup>. |
| Startup | The VGA startup target<sup>[171](references.md#ref-171)</sup> joins WIN.CNF, VGALOGO.LGO, and VGALOGO.RLE into WIN.COM. It uses the supplied LIMPAT.OBJ. The DOS extender<sup>[172](references.md#ref-172)</sup> uses the retail settings. |
| Sound | The Sonic makefile<sup>[173](references.md#ref-173)</sup> builds MMSOUND.DRV with `DEBUG=NO`. Its module definition<sup>[174](references.md#ref-174)</sup> exports SOUND. |
| DOS application support | WINOLDAP.MOD<sup>[175](references.md#ref-175)</sup>, the Windows swapper<sup>[176](references.md#ref-176)</sup>, the DOS swapper<sup>[177](references.md#ref-177)</sup>, the VGA grabber<sup>[178](references.md#ref-178)</sup>, and three VGA bitmap fonts. |

The [launcher](../tools/run_desktop.py) prepares a fresh C drive. It uses a minimal [SYSTEM.INI](../tools/desktop/SYSTEM.INI)
based on the setup template<sup>[179](references.md#ref-179)</sup>. The empty network driver entry disables the lookup for NETWORK.DRV.
The launcher starts `WIN /S /B` for standard mode with boot logging. Reversing the switches left Program Manager trying to open a file named `/s` during testing.

The launcher sets `serial1=mouse model:2button` in DOSBox Staging. Under DOS, `MSCMOUSE.DRV` probes the serial ports directly.
With no serial mouse attached, the driver still loads and reports a three-button fallback. The boot test checks the port and button count through the driver's `Inquire` function. To check movement and clicks, launch interactively and click a digit in Calculator.

[BOOTTEST.C](../tools/desktop/BOOTTEST.C) is a new Win16 helper built with the archived compiler.
Program Manager starts it through the Load entry in WIN.INI. It opens File Manager, Notepad, Clock, and Calculator and arranges the windows.
In test mode, the helper checks each window class and visibility, captures the 640 by 480 VGA screen through GDI, and calls ExitWindows.
The host checks the boot log, the guest success marker, the screenshot, and the return to DOS.

## Two Calculator builds

The original makefile<sup>[180](references.md#ref-180)</sup> uses `-FPc`.
The linker file<sup>[181](references.md#ref-181)</sup> selects `MLIBCEW.LIB`, which pulls in `MLIBFPW.LIB`.
The resulting `CALC.EXE` imports `WIN87EM` ordinal 1. The CD includes the import library<sup>[182](references.md#ref-182)</sup>, but no runtime DLL was found.

The `altcalc` stage edits only temporary copies of those two build files. It uses `-FPa` and
`MLIBCAW.LIB`<sup>[183](references.md#ref-183)</sup> to link the archived `MLIBFAW.LIB` math routines directly.
Both builds use the same C sources and `OS2=1`. The stage writes the new executable, map, and symbols under `source/out/desktop/desktop/`.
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
The desktop check uses the alternate Calculator, includes `BOOTTEST.EXE`, and resolves 1,523 imports with each kernel.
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

The wrapper bypasses the synchronization and file migration steps in BUILD.BAT<sup>[184](references.md#ref-184)</sup>.
It provides a minimal DOS-hosted desktop. It does not produce installation media or test OS/2 integration, enhanced mode, networking, or sound output.
