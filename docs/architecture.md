# Windows 3.1 for OS/2 source map

Numbered notes refer to paths in your [local disc extraction](build.md#prepare-the-disc).

The disc README[^disc1] identifies this as Windows 3.1 for IBM OS/2 v2.x.
The archive metadata dates the disc to 1997. The Windows version header[^disc2]
defines product version `3,10,0,103` and sets both `OFFICIAL` and `FINAL`.
The disc date and the software version describe different things.

## Project boundaries

The first `win31` directory groups four projects. The second contains Windows itself.

| Location | Role |
| --- | --- |
| win31/dos[^disc3] | EMM386, HIMEM, and RAMDRIVE, with separate DOS tools |
| win31/sonic[^disc4] | Multimedia, audio drivers, Media Player, and Sound Recorder |
| win31/winhelp[^disc5] | Help sources and tools with an OS/2 command file |
| win31/win31[^disc6] | Applications, Windows core, SDK, drivers, and enhanced mode |

Within Windows, core/MAKEFILE[^disc7] coordinates the system components.
Kernel startup[^disc8] and task management[^disc9]
live in `core/kernel`. USER manages windows and messages. GDI provides drawing and font services.
The shell includes Program Manager, File Manager, and the shared shell library.

The Windows makefile[^disc10] selects the retail and debug enhanced-mode builds
in `win386r` and `win386d`. Each has a virtual machine manager in `vmm` and virtual device drivers in `vxd`.
Their presence on the disc does not establish which components shipped with OS/2.

## How Clock reads the time and paints a window

1. In CLOCK.C[^disc11], `WinMain` reads the saved window position and creates the window.
2. ClockWndProc[^disc12] routes `WM_TIMER` to ClockTimer[^disc13].
   The timer calls GetTime[^disc14], which invokes DOS interrupt 21h with AH set to 2Ch.
   The assembly routine copies the hour, minute, and second into the caller's structure.
3. For `WM_PAINT`, Clock calls `BeginPaint`, draws through `ClockPaint`, and calls `EndPaint`.
   USER's PAINT.ASM[^disc15] connects the public call to
   InternalBeginPaint[^disc16], which handles the update region and device context.

## OS/2 behavior and IBM attribution

| Evidence | What the source establishes |
| --- | --- |
| Notepad header[^disc17] | The OS2 branch increases the filename and path limits from 128 to 260 characters. |
| Notepad makefile[^disc18] and dialog[^disc19] | The OS2 build defines the macro for C and resources, runs `EXEHDR /newfiles`, and includes an OS/2 2.0 About dialog. |
| Clock makefile[^disc20] and C source[^disc21] | The OS2 branch changes compiler options and uses a pragma to turn off optimization for speed. |
| File Manager[^disc22] | When the high byte of the DOS version is at least 10, File Manager disables disk copy, label, format, and system disk commands. The comment identifies OS/2. |
| Task creation[^disc23] | The kernel tests `NEPROT`, sets `TDBF_OS2APP`, and changes how the task inherits its DOS environment. |
| XGA BitBlt[^disc24] | The assembly header explicitly identifies IBM and describes hardware bitmap transfers. |

The OS2 branches establish intended behavior. They do not identify the author of each change.
Identifying every IBM change would require a matching upstream source tree.

[^disc1]: `readme.txt`
[^disc2]: `win31/win31/core/inc/VERSION.H`
[^disc3]: `win31/dos/dev/MAKEFILE`
[^disc4]: `win31/sonic/build/README`
[^disc5]: `win31/winhelp/SETENV.CMD`
[^disc6]: `win31/win31/BUILD.BAT`
[^disc7]: `win31/win31/core/MAKEFILE`
[^disc8]: `win31/win31/core/kernel/LDBOOT.ASM`
[^disc9]: `win31/win31/core/kernel/TASK.ASM`
[^disc10]: `win31/win31/MAKEFILE`
[^disc11]: `win31/win31/apps/clock/CLOCK.C:1811`
[^disc12]: `win31/win31/apps/clock/CLOCK.C:1700`
[^disc13]: `win31/win31/apps/clock/CLOCK.C:1226`
[^disc14]: `win31/win31/apps/clock/GETTIME.ASM:28`
[^disc15]: `win31/win31/core/user/PAINT.ASM`
[^disc16]: `win31/win31/core/user/WMPAINT.C`
[^disc17]: `win31/win31/apps/notepad/NOTEPAD.H:204`
[^disc18]: `win31/win31/apps/notepad/MAKEFILE`
[^disc19]: `win31/win31/apps/notepad/messages/usa/NOTEPAD.DLG:58`
[^disc20]: `win31/win31/apps/clock/MAKEFILE:13`
[^disc21]: `win31/win31/apps/clock/CLOCK.C:6`
[^disc22]: `win31/win31/core/shell/winfile/WINFILE.C:406`
[^disc23]: `win31/win31/core/kernel/TASK.ASM:468`
[^disc24]: `win31/win31/drivers/display/8plane/xga/asm/BITBLT.ASM`
