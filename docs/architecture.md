# Windows 3.1 for OS/2 source map

The [source references](references.md#architecture) give paths in your [local disc extraction](build.md#prepare-the-disc).

The disc README<sup>[133](references.md#ref-133)</sup> identifies this as Windows 3.1 for IBM OS/2 v2.x.
The archive metadata dates the disc to 1997. The Windows version header<sup>[134](references.md#ref-134)</sup>
defines product version `3,10,0,103` and sets both `OFFICIAL` and `FINAL`.
The disc date and the software version describe different things.

## Project boundaries

The first `win31` directory groups four projects. The second contains Windows itself.

| Location | Role |
| --- | --- |
| win31/dos<sup>[135](references.md#ref-135)</sup> | EMM386, HIMEM, and RAMDRIVE, with separate DOS tools |
| win31/sonic<sup>[136](references.md#ref-136)</sup> | Multimedia, audio drivers, Media Player, and Sound Recorder |
| win31/winhelp<sup>[137](references.md#ref-137)</sup> | Help sources and tools with an OS/2 command file |
| win31/win31<sup>[138](references.md#ref-138)</sup> | Applications, Windows core, SDK, drivers, and enhanced mode |

Within Windows, core/MAKEFILE<sup>[139](references.md#ref-139)</sup> coordinates the system components.
Kernel startup<sup>[140](references.md#ref-140)</sup> and task management<sup>[141](references.md#ref-141)</sup>
live in `core/kernel`. USER manages windows and messages. GDI provides drawing and font services.
The shell includes Program Manager, File Manager, and the shared shell library.

The Windows makefile<sup>[142](references.md#ref-142)</sup> selects the retail and debug enhanced-mode builds
in `win386r` and `win386d`. Each has a virtual machine manager in `vmm` and virtual device drivers in `vxd`.
Their presence on the disc does not establish which components shipped with OS/2.

## How Clock reads the time and paints a window

1. In CLOCK.C<sup>[143](references.md#ref-143)</sup>, `WinMain` reads the saved window position and creates the window.
2. ClockWndProc<sup>[144](references.md#ref-144)</sup> routes `WM_TIMER` to ClockTimer<sup>[145](references.md#ref-145)</sup>.
   The timer calls GetTime<sup>[146](references.md#ref-146)</sup>, which invokes DOS interrupt 21h with AH set to 2Ch.
   The assembly routine copies the hour, minute, and second into the caller's structure.
3. For `WM_PAINT`, Clock calls `BeginPaint`, draws through `ClockPaint`, and calls `EndPaint`.
   USER's PAINT.ASM<sup>[147](references.md#ref-147)</sup> connects the public call to
   InternalBeginPaint<sup>[148](references.md#ref-148)</sup>, which handles the update region and device context.

## OS/2 behavior and IBM attribution

| Evidence | What the source establishes |
| --- | --- |
| Notepad header<sup>[149](references.md#ref-149)</sup> | The OS2 branch increases the filename and path limits from 128 to 260 characters. |
| Notepad makefile<sup>[150](references.md#ref-150)</sup> and dialog<sup>[151](references.md#ref-151)</sup> | The OS2 build defines the macro for C and resources, runs `EXEHDR /newfiles`, and includes an OS/2 2.0 About dialog. |
| Clock makefile<sup>[152](references.md#ref-152)</sup> and C source<sup>[153](references.md#ref-153)</sup> | The OS2 branch changes compiler options and uses a pragma to turn off optimization for speed. |
| File Manager<sup>[154](references.md#ref-154)</sup> | When the high byte of the DOS version is at least 10, File Manager disables disk copy, label, format, and system disk commands. The comment identifies OS/2. |
| Task creation<sup>[155](references.md#ref-155)</sup> | The kernel tests `NEPROT`, sets `TDBF_OS2APP`, and changes how the task inherits its DOS environment. |
| XGA BitBlt<sup>[156](references.md#ref-156)</sup> | The assembly header explicitly identifies IBM and describes hardware bitmap transfers. |

The OS2 branches establish intended behavior. They do not identify the author of each change.
Identifying every IBM change would require a matching upstream source tree.
