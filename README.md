# Windows 3.1 for OS/2

This project explores the Windows 3.1 source code for IBM OS/2 v2.x. We used the compilers and makefiles on the Win31 CD to rebuild a working VGA desktop and run it in Windows standard mode under [DOSBox Staging](https://www.dosbox-staging.org/).

The analysis follows clues in code, comments, and internal mail to find out who built Windows, how they worked around bugs, and what they hid in familiar applications. The screenshots show what we could reproduce, from the hidden credits to Notepad’s diary feature.

## Index

- [People, jokes, and Easter eggs](#people-jokes-and-easter-eggs)
- [The Windows team hid its credits in the About dialog](#the-windows-team-hid-its-credits-in-the-about-dialog)
- [Two experiments on the rebuilt desktop](#two-experiments-on-the-rebuilt-desktop)
  - [Calculator remembers the last operation](#calculator-remembers-the-last-operation)
  - [Notepad keeps a diary](#notepad-keeps-a-diary)
- [People in the code](#people-in-the-code)
- [Two hidden game controls](#two-hidden-game-controls)
- [The tutorial has a sundae calculator](#the-tutorial-has-a-sundae-calculator)
  - [How much is a scoop of maple yogurt?](#how-much-is-a-scoop-of-maple-yogurt)
  - [A private menu for the people testing the lessons](#a-private-menu-for-the-people-testing-the-lessons)
- [Microsoft Lunch 3.0](#microsoft-lunch-30)
- [WinHelp in the developers’ own words](#winhelp-in-the-developers-own-words)
- [A trip through the DOS extender](#a-trip-through-the-dos-extender)
  - [The Box of Doom and other serious business](#the-box-of-doom-and-other-serious-business)
- [What the applications were thinking](#what-the-applications-were-thinking)
  - [The printer is probably fine](#the-printer-is-probably-fine)
  - [Everyday decisions](#everyday-decisions)
  - [In the window manager, debugger, and drivers](#in-the-window-manager-debugger-and-drivers)
- [In the build room](#in-the-build-room)
- [Further documentation](#further-documentation)

## People, jokes, and Easter eggs

Open Program Manager’s About dialog three times with the right gesture and **240 credits** scroll past a presenter in a yellow jacket. Elsewhere on the CD we found a sundae calculator, a kernel routine called the “Box of Doom,” and 5,420 lines of lunch mail.

Numbered notes give paths and line numbers relative to the disc root. Some comments contain the developers’ original profanity.

## The Windows team hid its credits in the About dialog

The shell makefile[^disc1] enables a feature called `WATSON`.
You can try it on the [rebuilt desktop](docs/build.md#build-and-run-the-desktop).

1. In Program Manager, choose **Help > About Program Manager**. Hold **Ctrl+Shift** and double-click the blank space just below the Windows logo. Click **OK**. The first attempt looks ordinary.
2. Reopen About and repeat the gesture. A waving flag and a dedication to the Windows 3.10 team appear. Click **OK**.
3. Reopen About and repeat once more. Wait a few seconds for the credits to scroll past the presenter.

| Second opening | Third opening |
| --- | --- |
| ![Windows flag and team dedication](docs/images/watson-dedication.png) | ![A presenter points at the Windows 3.1 credits as BRADSI scrolls into view](docs/images/watson-credits.png) |

These two captures came from a temporary Win16 test program that opened Program Manager’s About command[^disc2]
and sent the modified double-click message to the dialog on each opening. The rebuilt shell drew both screens.
The handler[^disc3] calls each successful gesture a “tickle.”
It accepts one per opening anywhere above and to the left of the user name field.
Closing without a tickle[^disc4] resets the sequence.
The third opening selects one of four faces[^disc5] using the system tick count.
The original bitmap[^disc6] stores all four beside a single yellow jacket.

The readable credits[^disc7] contain **240 distinct entries in 14 sections**.
That count includes leads and special thanks, excludes headings and blank lines, and treats each alias as one entry.
Development has 57 entries, Testing and Compatibility 36, and Documentation 33.
The last line thanks `billg`, `mikehal`, `steveb`, and `t-bear`[^disc8].
All 31 text blocks, including the dedication and headings, match the compiled resource input[^disc9]
and the bytes in the rebuilt `SHELL.DLL` after accounting for the shell’s text encoding[^disc10].

## Two experiments on the rebuilt desktop

### Calculator remembers the last operation

The programmer responsible for repeated presses of `=` doubts they can explain the feature[^disc11].

A few lines later, a comment explains it[^disc12]. The first equals saves the second operand in `fpHold`. The next equals brings it back. A temporary Win16 test program sent the button commands[^disc13] for `12 + 3 = = =` and read the display after each equals. It got **15, 18, 21**.

We used [the desktop Calculator](docs/build.md#two-calculator-builds), which links the CD’s alternate math library. The historical build still imports `WIN87EM.DLL`. This test covers repeated addition. We haven’t compared the scientific functions across builds.

### Notepad keeps a diary

Put `.LOG` at the very start of a text file, save it, close it, and reopen it in Notepad. The program compares exactly four characters[^disc14], including the uppercase letters. It moves to the end and inserts the date and time[^disc15]. Save again to keep the new entry. The test file contained only the marker and one sentence when Notepad opened it.

| Both experiments, with the guest clock’s timestamp | Calculator’s ordinary About dialog |
| --- | --- |
| ![Notepad has added a time and date under the original sentence. Calculator shows 21.](docs/images/notepad-log-calculator.png) | ![About Calculator credits Kraig Brockschmidt and shows Windows 3.1 Standard Mode.](docs/images/calculator-author.png) |

## People in the code

| Name or alias as recorded | What the source credits |
| --- | --- |
| Kraig Brockschmidt | The Scientific Calculator header[^disc16] identifies him as a Microsoft co-op and contractor in 1988–89. Calculator’s About command[^disc17] displays his name[^disc18]. |
| Amit Chatterjee (`amitc`) | The December 1989 change notes[^disc19] explain why Calculator could lose the last 1 in 0.00000000001. The special case for that exact number[^disc20] is still there. |
| Clark R. Cyr | Calculator bug 11543[^disc21] gets a separate fix for 0.1. Cyr also signed changes in Clock[^disc22] and Notepad[^disc23]. |
| `t-carlh` | Notepad’s August 1990 OS/2 change[^disc24] raises filename and path limits from 128 to 260. |
| Randy Bertram and Ellen Gibel | The mouse driver[^disc25] credits IBM’s Bertram with reporting a file handle left open by `mouse>nul` and Gibel at IBM Boca with the fix. |
| Ken Shirriff (`t-kens`) and Satoshi Nakajima | GDI credits Shirriff in FLOOD.ASM[^disc26] and Nakajima in a December 1987 entry[^disc27]. |
| Jean-Francois Peyroux (`jeanp`) and Raymond Endres (`rayen`) | The TrueType source pairs names with two development aliases in THUNK32.ASM[^disc28] and SCP.ASM[^disc29]. |
| Wes Cherry | Solitaire loads his credit[^disc30] from its US resources[^disc31] for the ordinary About dialog. |

## Two hidden game controls

These findings come from reading the game sources. The desktop test does not run either game.

- **Minesweeper** defines `XYZZY` in non-debug builds[^disc32].
  Type the five letters and hold Ctrl while moving over the board, or tap Shift to toggle the effect[^disc33].
  The mouse handler[^disc34] paints a single pixel at the desktop’s top left, black for a mine and white for a safe square.
  The separate `CHEAT` flag[^disc35] is debug-only and pauses the timer in menus[^disc36].
- **Solitaire** checks Ctrl, Shift, and Alt together[^disc37] when you click the stock.
  Holding all three draws one card for that click even in draw-three mode.

Solitaire’s card back dialog[^disc38] calls its own control flow a “slimy fall through hack of doom.”

## The tutorial has a sundae calculator

The dialog box lesson[^disc39] lets you build a sundae. The tutorial even supplies three recipes[^disc40] as sample documents. Its simulated Open dialog recognizes `chocolat.wri`, `strawber.wri`, and `vanilla.wri`[^disc41]. Type your own filename and `DIALOG.C` overrides your choice[^disc42] and serves chocolate.

### How much is a scoop of maple yogurt?

The calorie tables[^disc43] call the three bases chocolate, strawberry, and vanilla. Follow the button identifiers[^disc44] to the English lesson text[^disc45] and the customer is choosing Premium Ice Cream, Low-Fat Ice Cream, or Yogurt. The arrow control goes up to five scoops.

The flavor list[^disc46] has a second surprise. The program loads the strings by resource number[^disc47], then matches the selected text[^disc48] against that original order. So even though the list sorts alphabetically on screen, Maple gets the last value, which the programmer called cinnamon.

| Choice on screen | Name in the code or comment | Calories in the lesson |
| --- | --- | ---: |
| Premium Ice Cream | Chocolate | 300 per scoop |
| Low-Fat Ice Cream | Strawberry | 200 per scoop |
| Yogurt | Vanilla | 100 per scoop |
| Vanilla flavor | Nothing | 0 |
| Chocolate flavor | Whipped cream | 200 |
| Strawberry flavor | Chocolate sauce | 100 |
| Maple flavor | Cinnamon | 1 |

The two topping checkboxes[^disc49] add 123 for chocolate sauce and 90 for nuts. The program adds the flavor once[^disc50], so one scoop of maple yogurt with no extras comes to **101**. These are sample numbers from the lesson.

### A private menu for the people testing the lessons

The tutorial makefile[^disc51] documents a private build selected with `nmake private=`. Its keyboard handler[^disc52] gives testers a few shortcuts that the normal release leaves out.

| Keys | What the private build does |
| --- | --- |
| Ctrl+A | Opens what the programmer calls the “super-menu”[^disc53], with buttons for individual lessons[^disc54]. |
| Ctrl+C | Lists loaded bitmaps[^disc55], the click count, and whether the tutorial expects a double-click. |
| Ctrl+D | Searches ahead for a demo[^disc56] and plays it. |
| Ctrl+F | Draws red rectangles[^disc57] around the text areas. |
| Ctrl+N | Starts or stops an automated navigation test[^disc58]. |
| Ctrl+W | Starts or stops screen capture[^disc59]. `SaveAllScreens`[^disc60] swaps two brushes for white, captures 640 × 480 images to `C:\TUTOR\TUTOR<number>.PCX`, and tries to advance through the lessons. It stops in the mouse section because it cannot advance there automatically. |

## Microsoft Lunch 3.0

Beside the WinHelp compression code sits LUNCH.N[^disc61], 5,420 lines of mail from 1990.
The opening cafeteria review carries Edwin Hoogerbeets’s byline. Other messages from `w-edwinh` turn lunch invitations into parodies.

- Microsoft Lunch 3.0 for DOS users[^disc62] uses a sandwich as a pointing device and breaks the 640-calorie barrier with “16 mega bites.”
- A mock Bill Gates interview[^disc63] opens with a dispute about how many interns Microsoft hired. Read it as satire.
- A message in hexadecimal[^disc64] announces lunch in Building 8 at 12:15.
- The XENIX manual page for lunch(1)[^disc65] documents version 3.01, a bug-fix release.
- Ten reasons Bill should join the interns[^disc66] include a promise to spare him a lawsuit over “the look and feel of his burger.”
- `1231: A Lunch Oddessy`[^disc67] credits Building 5 Cafeteria and Magic with special effects. Its invented reviews include Bill Gates, Steve Ballmer, and a hungry Roger Ebert.
- The last seven messages[^disc68] have empty bodies. Sort the subject lines by the messages’ `Date` headers on August 30, 1990 and you get the whole invitation, one fragment at a time. Edwin wanted everyone to meet in Building 1 at 12:30.

## WinHelp in the developers’ own words

**A first revision note.** On July 24, 1990, JohnSc wrote in the OS/2 layer’s assertion handler[^disc69], “My first revision history comment! Oh boy!” The change routes messages to standard output so testers can save them more easily. JohnSc also takes responsibility for the whole sort directory[^disc70]. The README calls the copy “insurance” and gives the upstream location as `\\looney\tunes`.

**Peer review.** The end of a palette declaration[^disc71] asks Larry for a more inventive response to Windows-specific declarations than a long, typed-out scream.

**Two schools of documentation.** `FindSplTextWidth`[^disc72] lists five inputs and a return value, then admits, “Nobody knows why this function works the way it does.” The next comment speculates about monochrome fonts. The author of the sorting routine[^disc73] warns, “This stuff is horrendous, so don't look too closely or you'll get brain damage.” Then comes a perfectly serviceable explanation of how to choose a pivot from three elements. The warning also survives in HCSORT[^disc74] and TXTSORT[^disc75].

**The mystical incantation.** `HWPROC.C`[^disc76] starts a workaround with “Kids - Don't try this at home.” It credits Raman with a way to get an older computer-based training program to leave Help alone. The code looks for a window called `CbtComm`, sends two messages, and displays a warning about the tutorial.

## A trip through the DOS extender

In `DXVCPIBT.ASM`[^disc77], a memory manager check reads like a story. All the names below are real assembly labels.

1. If the usual expanded memory driver is missing or too old, `Help_Me_Mr_Wizard`[^disc78] gives it one more chance. EMM386 might be running with `NOEMS`.
2. `Are_They_Friendly_Spirits`[^disc79] lists five alternative device names. `Rocky_Watch_Me_Pull_A_Rabbit_Out_Of_My_Hat`[^disc80] tries to open one.
3. On failure, `This_Little_Piggy_Stayed_Home`[^disc81] tries the next name. On success, `Ask_The_Wizard` checks whether the memory manager provides the interface Windows needs.
4. `Ding_Dong_The_Witch_Is_Dead`[^disc82] sets the carry flag to report failure. Both paths go home through `Were_Not_In_Kansas_Anymore_Toto`.

### The Box of Doom and other serious business

- **An unpopular dialog.** Earle R. Horton’s May 1991 entry[^disc83] calls the Unrecoverable Application Error dialog the “box that everyone seems to dislike so much.” The kernel procedure is `Display_Box_of_Doom`. Its private formatter[^disc84] asks, “Can we find a module to blame?”
- **A boot sector that goes nowhere.** The DOS RAM drive needs a recognizable disk layout[^disc85] and warns that nobody should ever execute the boot code. The entire stub[^disc86] is a jump straight back to itself. The driver compares those bytes[^disc87] when checking a disk.
- **A dramatic exit.** The 386 virtual machine manager sends failed QEMM compatibility checks to `Q5xPukeAndDie`[^disc88]. Its debug message reads “QEMM 5.xx hack-o-rama failed, code mismatch.” Then `Q5xBail`[^disc89] restores the registers and returns.
- **An OS/2 deadline.** Kernel code for expanding data segments for OS/2’s `m.exe`[^disc90] admits that “Due to the late date this is being sleazed in instead of being done right.” The author sketches the preferred solution in the next three lines.
- **Who gets a function?** David N. Weise’s July 1989 entry[^disc91] describes `GetWinFlags` as a convenience “for those wimps that can't import __WinFlags properly!” A separate list box helper[^disc92] is actually named `LBTabTheTextOutForWimps`.

## What the applications were thinking

### The printer is probably fine

Print Manager[^disc93] accepts both `WN_SUCCESS` and `WN_CONNECTION_CLOSED` when looking up a network printer. The programmer says they keep their fingers crossed until the actual print job.

The common dialog spinner[^disc94] has a similar philosophy. Just before calling `SetWindowPos` if the new rectangle differs from the old one, it says “Keep our fingers crossed--hope this isn't infinite”.

### Everyday decisions

| Application | What the source says |
| --- | --- |
| Calendar | Pressing OK in the alarm settings[^disc95] marks a file as changed even if every value stayed the same. The author says “that's close enough” and calls comparing the values a waste of code. |
| System Configuration Editor | The save prompt[^disc96] handles Yes and No separately. The remaining branch says “user is indecisive wimp, or we couldn't do the messagebox” and cancels closing the window. |
| Clock | An old About dialog resource[^disc97] gives its OK button the temporary identifier `ID_JUNK`[^disc98]. The About command in the C source[^disc99] calls the shared shell dialog. |
| Object Packager | `STUPIDITY`[^disc100] is the compile-time switch guarding some code that sets the text and background colors of a caption bar. |
| File Manager | A drag operation on a program jumps to `HDC_HACK_FROM_HELL`[^disc101] to supply a full pathname in shared memory. An earlier comment[^disc102] says the hDC Express editor relies on it. |
| Sound Recorder | `SOUNDREC.C`[^disc103] includes `NOCRAP.H`[^disc104], which defines `NOSOUND`. That trims the old driver declarations from the Windows header[^disc105]. Sound Recorder then includes the multimedia header. |
| MIDI Mapper | `hBanana` and `rcBanana`[^disc106] position the “banana button.” Its click handler[^disc107] switches patch numbering[^disc108] between 0–127 and 1–128. |
| MIDI Mapper, again | The editor README[^disc109] explains that the properties dialog can check for duplicate names during Save As. The author then admits to having no way to invoke Save As in that version. |

### In the window manager, debugger, and drivers

- USER.DEF[^disc110] assigns ordinal 301 to `BOZOSLIVEHERE`. The assembly entry point[^disc111] issues a debug warning before jumping to the edit control’s window procedure.
- The 386 standalone debug dump[^disc112] tells the reader to fetch pencil and paper, then shouts “DO NOT INJURE YOUR BRAIN BY BEING A BOZO!!!!!!!!”
- The four-plane display driver[^disc113] signs off at a return instruction with “we're done, go home, have a beer.”
- The DOS font preview[^disc114] lists `BEAR.EXE` in a fictional directory. Every entry is stamped March 1, 1992 at 3:10 a.m. USER.DEF[^disc115] also uses names like `BEAR11` for internal exports. Neither file explains the `t-bear` credit.
- The four-plane scanline routine[^disc116] asks “Did your mother ever tell you about the old double XOR trick for setting some subset of the bits within a byte?” Earlier, it gives stage directions for saying “The EGA”[^disc117] with “a tone of pending doom.”
- The desktop grid code[^disc118] introduces itself as “Sleazy Desktop Grid Hack-o-rama.” A few lines later `WHATISTHISDOING` selects an alternative way of rounding the window position.
- A menu measurement routine[^disc119] puts a complaint about a compiler optimization inside `COPTIMIZERSUCKS`. The complaint is bare English inside the conditional block. Defining it would feed that English to the C compiler.
- Windows hook code[^disc120] calls an Excel compatibility fix a “Sleazy hack from hell.” Excel put code in a block of allocated memory. When the usual module lookup failed, Windows tried another way to find the owner.
- The mouse driver’s “secret” capital M call[^disc121] returns the address of a copyright string[^disc122]. The Windows swapper[^disc123] checks its first two letters to identify an old Microsoft mouse driver.

## In the build room

**Six ways to write a path.** Windows Setup’s `fnEditPath`[^disc124] has to edit `AUTOEXEC.BAT`. The developer vents about the number of ways people write a search path. All six examples, including variations with spaces and an optional `SET`, work in DOS.

The Setup test program[^disc125] sets its installation path to `C:\goober`. Its plan is to “add the world” to `CONFIG.SYS`[^disc126]. After requesting EGA, HIMEM, and SmartDrive settings, the author throws in a RAM drive with a value of 4444.

**The build scripts talk back.** WinHelp’s `HMAKE.BAT`[^disc127] tells developers why it needs special flags to pass options with equals signs, ending with “(Thank you DOS).” The Sonic build script[^disc128] complains that DOS is “too stupid” to make the environment change it wants. It repeats the complaint in the help text it prints[^disc129].

**An apology from Windows Write.** In January 1988, the OEM Support Group[^disc130] calls Windows Write a “weird bird” because it requires a separate set of tools. The group signs an apology and promises to try to fix it. Thirteen months later[^disc131], `pault` reports that the Windows 3.0 build is working with the shared development tools. By October 1989[^disc132], the same file records the removal of a printer feature “primarily because none of the other apps had it!”

## Further documentation

[Build and test the desktop](docs/build.md) · [Explore the architecture and OS/2 changes](docs/architecture.md)

The build tools use `Win31.bin` from the [Win31 CD files on the Internet Archive](https://archive.org/download/ibm-os2-v2.x-windows-3.1-source-code/). This repository excludes the original source, compilers, disc image, and rebuilt binaries.

[^disc1]: `win31/win31/core/shell/library/MAKEFILE:40`
[^disc2]: `win31/win31/core/shell/progman/PMCOMMAN.C:652`
[^disc3]: `win31/win31/core/shell/library/WATSON.C:147`
[^disc4]: `win31/win31/core/shell/library/WATSON.C:334`
[^disc5]: `win31/win31/core/shell/library/WATSON.C:206`
[^disc6]: `win31/win31/core/shell/library/WATSON02.RLE`
[^disc7]: `win31/win31/core/shell/library/messages/usa/WATSON.SRC:16`
[^disc8]: `win31/win31/core/shell/library/messages/usa/WATSON.SRC:103`
[^disc9]: `win31/win31/core/shell/library/messages/usa/WATSON.RC:9`
[^disc10]: `win31/win31/core/shell/library/WATSON.C:52`
[^disc11]: `win31/win31/apps/calc/SCICOMM.C:443`
[^disc12]: `win31/win31/apps/calc/SCICOMM.C:455`
[^disc13]: `win31/win31/apps/calc/SCICALC.H:90`
[^disc14]: `win31/win31/apps/notepad/NPFILE.C:224`
[^disc15]: `win31/win31/apps/notepad/NPFILE.C:257`
[^disc16]: `win31/win31/apps/calc/SCIDISP.C:3`
[^disc17]: `win31/win31/apps/calc/SCIMENU.C:233`
[^disc18]: `win31/win31/apps/calc/messages/usa/CALC.RC:266`
[^disc19]: `win31/win31/apps/calc/SCIDISP.C:14`
[^disc20]: `win31/win31/apps/calc/SCIDISP.C:114`
[^disc21]: `win31/win31/apps/calc/SCIDISP.C:100`
[^disc22]: `win31/win31/apps/clock/CLKINIT.C:133`
[^disc23]: `win31/win31/apps/notepad/NPFILE.C:162`
[^disc24]: `win31/win31/apps/notepad/NOTEPAD.H:204`
[^disc25]: `win31/win31/drivers/mouse/spag/INIT.ASM:1328`
[^disc26]: `win31/win31/core/gdi/FLOOD.ASM:10`
[^disc27]: `win31/win31/core/gdi/BRUTE.ASM:1164`
[^disc28]: `win31/win31/core/gdi/truetype/src/THUNK32.ASM:11`
[^disc29]: `win31/win31/core/gdi/truetype/src/SCP.ASM:9`
[^disc30]: `win31/win31/apps/games/sol/SOL.C:534`
[^disc31]: `win31/win31/apps/games/sol/messages/usa/SOL.RC:51`
[^disc32]: `win31/win31/apps/games/winmine/MAIN.C:91`
[^disc33]: `win31/win31/apps/games/winmine/MAIN.C:560`
[^disc34]: `win31/win31/apps/games/winmine/MAIN.C:634`
[^disc35]: `win31/win31/apps/games/winmine/MAIN.H:3`
[^disc36]: `win31/win31/apps/games/winmine/MAIN.C:693`
[^disc37]: `win31/win31/apps/games/sol/KLOND.C:465`
[^disc38]: `win31/win31/apps/games/sol/MARQ.C:166`
[^disc39]: `win31/win31/apps/tutor/database/WINTUTOR.REF:1007`
[^disc40]: `win31/win31/apps/tutor/database/WINTUTOR.REF:1019`
[^disc41]: `win31/win31/apps/tutor/messages/usa/STRTABLE.RC:98`
[^disc42]: `win31/win31/apps/tutor/DIALOG.C:289`
[^disc43]: `win31/win31/apps/tutor/BUSYBOX.C:55`
[^disc44]: `win31/win31/apps/tutor/BUSYBOX.C:243`
[^disc45]: `win31/win31/apps/tutor/database/WINTUTOR.REF:1656`
[^disc46]: `win31/win31/apps/tutor/messages/usa/STRTABLE.RC:68`
[^disc47]: `win31/win31/apps/tutor/BUSYBOX.C:327`
[^disc48]: `win31/win31/apps/tutor/BUSYBOX.C:411`
[^disc49]: `win31/win31/apps/tutor/BUSYBOX.C:466`
[^disc50]: `win31/win31/apps/tutor/BUSYBOX.C:746`
[^disc51]: `win31/win31/apps/tutor/MAKEFILE:3`
[^disc52]: `win31/win31/apps/tutor/HELPER.C:94`
[^disc53]: `win31/win31/apps/tutor/HELPER.C:116`
[^disc54]: `win31/win31/apps/tutor/messages/usa/PRIVATE.DLG:6`
[^disc55]: `win31/win31/apps/tutor/HELPER.C:135`
[^disc56]: `win31/win31/apps/tutor/HELPER.C:152`
[^disc57]: `win31/win31/apps/tutor/HELPER.C:96`
[^disc58]: `win31/win31/apps/tutor/HELPER.C:187`
[^disc59]: `win31/win31/apps/tutor/HELPER.C:200`
[^disc60]: `win31/win31/apps/tutor/COMMON.C:664`
[^disc61]: `win31/winhelp/help3.1/src/zeck/LUNCH.N`
[^disc62]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:217`
[^disc63]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:1264`
[^disc64]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:3828`
[^disc65]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:3943`
[^disc66]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:3606`
[^disc67]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:4466`
[^disc68]: `win31/winhelp/help3.1/src/zeck/LUNCH.N:5373`
[^disc69]: `win31/winhelp/help3.1/src/os2layer/ASSERTF.C:16`
[^disc70]: `win31/winhelp/help3.1/src/sort/README:1`
[^disc71]: `win31/winhelp/help3.1/inc/FRAME.H:223`
[^disc72]: `win31/winhelp/help3.1/src/winpmlyr/TEXTOUT.C:69`
[^disc73]: `win31/winhelp/help3.1/src/sort/MSLSORT.ASM:165`
[^disc74]: `win31/winhelp/help3.1/src/sort/HCSORT.ASM:170`
[^disc75]: `win31/winhelp/help3.1/src/sort/TXTSORT.ASM:165`
[^disc76]: `win31/winhelp/help3.1/src/winapp/HWPROC.C:398`
[^disc77]: `win31/win31/core/dosx/DXVCPIBT.ASM:261`
[^disc78]: `win31/win31/core/dosx/DXVCPIBT.ASM:284`
[^disc79]: `win31/win31/core/dosx/DXVCPIBT.ASM:204`
[^disc80]: `win31/win31/core/dosx/DXVCPIBT.ASM:291`
[^disc81]: `win31/win31/core/dosx/DXVCPIBT.ASM:301`
[^disc82]: `win31/win31/core/dosx/DXVCPIBT.ASM:313`
[^disc83]: `win31/win31/core/kernel/LDINT.ASM:143`
[^disc84]: `win31/win31/core/kernel/LDINT.ASM:274`
[^disc85]: `win31/dos/dev/ramdrive/RAMDRIVE.ASM:356`
[^disc86]: `win31/dos/dev/ramdrive/RAMDRIVE.ASM:396`
[^disc87]: `win31/dos/dev/ramdrive/RAMDRIVE.ASM:2257`
[^disc88]: `win31/win31/win386r/vmm/SYSCTRL.ASM:1491`
[^disc89]: `win31/win31/win386r/vmm/SYSCTRL.ASM:1487`
[^disc90]: `win31/win31/core/kernel/LDSEG.ASM:1049`
[^disc91]: `win31/win31/core/kernel/CONTEXT.ASM:960`
[^disc92]: `win31/win31/core/user/LB.H:244`
[^disc93]: `win31/win31/core/shell/printman/SPINIT.C:499`
[^disc94]: `win31/win31/sdk/commdlg/SPINNER.C:659`
[^disc95]: `win31/win31/apps/calendar/CALCMD.C:300`
[^disc96]: `win31/win31/apps/sysedit/SYSEDIT.C:839`
[^disc97]: `win31/win31/apps/clock/messages/usa/CLOCK.DLG:18`
[^disc98]: `win31/win31/apps/clock/CLOCK.H:104`
[^disc99]: `win31/win31/apps/clock/CLOCK.C:1561`
[^disc100]: `win31/win31/apps/packager/PANE.C:362`
[^disc101]: `win31/win31/core/shell/winfile/WFDIRSRC.C:847`
[^disc102]: `win31/win31/core/shell/winfile/WFDIRSRC.C:701`
[^disc103]: `win31/sonic/soundrec/SOUNDREC.C:7`
[^disc104]: `win31/sonic/soundrec/NOCRAP.H:13`
[^disc105]: `win31/sonic/tools/inc/WINDOWS.H:5286`
[^disc106]: `win31/sonic/cpl/midi/PATCH.C:556`
[^disc107]: `win31/sonic/cpl/midi/PATCH.C:197`
[^disc108]: `win31/sonic/cpl/midi/PATCH.C:721`
[^disc109]: `win31/sonic/cpl/midi/README.TXT:158`
[^disc110]: `win31/win31/core/user/USER.DEF:371`
[^disc111]: `win31/win31/core/user/EDITASM.ASM:16`
[^disc112]: `win31/win31/win386r/vmm/debug/DEBUGTR.ASM:380`
[^disc113]: `win31/win31/drivers/display/4plane/SPECIAL.INC:1843`
[^disc114]: `win31/win31/win386r/vmdosapp/FONTDLG.C:183`
[^disc115]: `win31/win31/core/user/USER.DEF:73`
[^disc116]: `win31/win31/drivers/display/4plane/SCANLINE.ASM:3325`
[^disc117]: `win31/win31/drivers/display/4plane/SCANLINE.ASM:1250`
[^disc118]: `win31/win31/core/user/WMMOVE.C:89`
[^disc119]: `win31/win31/core/user/MNCOMPUT.C:91`
[^disc120]: `win31/win31/core/user/WINHOOK.ASM:143`
[^disc121]: `win31/win31/drivers/mouse/spag/MOUSE.ASM:1074`
[^disc122]: `win31/win31/drivers/mouse/spag/MOUSEVAR.ASM:1513`
[^disc123]: `win31/win31/core/winoldap/swapper/WOAMOUSE.ASM:333`
[^disc124]: `win31/win31/apps/setup/common/BOOTUTIL.C:54`
[^disc125]: `win31/win31/apps/setup/common/TEST.C:59`
[^disc126]: `win31/win31/apps/setup/common/TEST.C:88`
[^disc127]: `win31/winhelp/help3.1/bin/HMAKE.BAT:46`
[^disc128]: `win31/sonic/build/DOITALL.BAT:11`
[^disc129]: `win31/sonic/build/DOITALL.BAT:124`
[^disc130]: `win31/win31/apps/write/README.TXT:5`
[^disc131]: `win31/win31/apps/write/README.TXT:17`
[^disc132]: `win31/win31/apps/write/README.TXT:143`
