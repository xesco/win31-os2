# Windows 3.1 for OS/2

This project explores the Windows 3.1 source code for IBM OS/2 v2.x. We used the compilers and makefiles on the Win31 CD to rebuild a working VGA desktop and run it in Windows standard mode under [DOSBox Staging](https://www.dosbox-staging.org/).

The analysis follows clues in code, comments, and internal mail to find out who built Windows, how they worked around bugs, and what they hid in familiar applications. The screenshots show what we could reproduce, from the hidden credits to Notepad’s diary feature.

## Index

- [Run the desktop](#run-the-desktop)
- [Discoveries](#discoveries)
- [Hidden credits](#hidden-credits)
- [Desktop experiments](#desktop-experiments)
  - [Calculator on repeat](#calculator-on-repeat)
  - [Notepad’s diary](#notepads-diary)
- [Who built Windows?](#who-built-windows)
- [Game secrets](#game-secrets)
- [The sundae tutorial](#the-sundae-tutorial)
  - [Maple yogurt math](#maple-yogurt-math)
  - [The testers’ menu](#the-testers-menu)
- [Microsoft Lunch 3.0](#microsoft-lunch-30)
- [WinHelp banter](#winhelp-banter)
- [DOS and the kernel](#dos-and-the-kernel)
  - [The Box of Doom](#the-box-of-doom)
- [Windows quirks](#windows-quirks)
  - [Printing on faith](#printing-on-faith)
  - [App oddities](#app-oddities)
  - [Drivers and debugging](#drivers-and-debugging)
- [Build stories](#build-stories)
- [Further reading](#further-reading)

## Run the desktop

Install Python 3.9 or later and [DOSBox Staging](https://www.dosbox-staging.org/). Make sure `dosbox-staging` is on your PATH.
Download [`Win31.bin` from the Internet Archive](https://archive.org/download/ibm-os2-v2.x-windows-3.1-source-code/).

Run every command from the folder containing `Win31.bin`. If you haven't cloned the repository yet, clone it there as `source/`.

```sh
git clone https://github.com/xesco/win31-os2.git source
```

With `Win31.bin` and `source/` side by side, [prepare the disc](docs/build.md#prepare-the-disc), build Windows and start the desktop.

```sh
python3 source/tools/disc.py extract Win31.bin source/out/disc
python3 source/tools/build_apps.py --desktop
python3 source/tools/run_desktop.py
```

Click inside the DOSBox window to capture the mouse. Press **Cmd+F10** on macOS or **Ctrl+F10** on Windows and Linux to release it.

To launch again, run just `python3 source/tools/run_desktop.py`. It uses the last successful build in `source/out/desktop` and starts with a fresh guest drive.

To [test the desktop without opening a window](docs/build.md#test-without-opening-a-window), run `python3 source/tools/run_desktop.py --test`.

## Discoveries

Open Program Manager’s About dialog three times with the right gesture and **240 credits** scroll past a presenter in a yellow jacket. Elsewhere on the CD we found a sundae calculator, a kernel routine called the “Box of Doom,” and 5,420 lines of lunch mail.

The [source references](docs/references.md) list file paths and line numbers on the CD. Some comments contain the developers’ original profanity.

## Hidden credits

The shell makefile<sup>[1](docs/references.md#ref-1)</sup> enables a feature called `WATSON`.
You can try it on the [rebuilt desktop](docs/build.md#build-and-run-the-desktop).

1. In Program Manager, choose **Help > About Program Manager**. Hold **Ctrl+Shift** and double-click the blank space just below the Windows logo. Click **OK**. The first attempt looks ordinary.
2. Reopen About and repeat the gesture. A waving flag and a dedication to the Windows 3.10 team appear. Click **OK**.
3. Reopen About and repeat once more. Wait a few seconds for the credits to scroll past the presenter.

| Second opening | Third opening |
| --- | --- |
| ![Windows flag and team dedication](docs/images/watson-dedication.png) | ![A presenter points at the Windows 3.1 credits as BRADSI scrolls into view](docs/images/watson-credits.png) |

These two captures came from a temporary Win16 test program that opened Program Manager’s About command<sup>[2](docs/references.md#ref-2)</sup>
and sent the modified double-click message to the dialog on each opening. The rebuilt shell drew both screens.
The handler<sup>[3](docs/references.md#ref-3)</sup> calls each successful gesture a “tickle.”
It accepts one per opening anywhere above and to the left of the user name field.
Closing without a tickle<sup>[4](docs/references.md#ref-4)</sup> resets the sequence.
The third opening selects one of four faces<sup>[5](docs/references.md#ref-5)</sup> using the system tick count.
The original bitmap<sup>[6](docs/references.md#ref-6)</sup> stores all four beside a single yellow jacket.

The readable credits<sup>[7](docs/references.md#ref-7)</sup> contain **240 distinct entries in 14 sections**.
That count includes leads and special thanks, excludes headings and blank lines, and treats each alias as one entry.
Development has 57 entries, Testing and Compatibility 36, and Documentation 33.
The last line thanks `billg`, `mikehal`, `steveb`, and `t-bear`<sup>[8](docs/references.md#ref-8)</sup>.
All 31 text blocks, including the dedication and headings, match the compiled resource input<sup>[9](docs/references.md#ref-9)</sup>
and the bytes in the rebuilt `SHELL.DLL` after accounting for the shell’s text encoding<sup>[10](docs/references.md#ref-10)</sup>.

## Desktop experiments

### Calculator on repeat

The programmer responsible for repeated presses of `=` doubts they can explain the feature<sup>[11](docs/references.md#ref-11)</sup>.

A few lines later, a comment explains it<sup>[12](docs/references.md#ref-12)</sup>. The first equals saves the second operand in `fpHold`. The next equals brings it back. A temporary Win16 test program sent the button commands<sup>[13](docs/references.md#ref-13)</sup> for `12 + 3 = = =` and read the display after each equals. It got **15, 18, 21**.

We used [the desktop Calculator](docs/build.md#two-calculator-builds), which links the CD’s alternate math library. The historical build still imports `WIN87EM.DLL`. This test covers repeated addition. We haven’t compared the scientific functions across builds.

### Notepad’s diary

Put `.LOG` at the very start of a text file, save it, close it, and reopen it in Notepad. The program compares exactly four characters<sup>[14](docs/references.md#ref-14)</sup>, including the uppercase letters. It moves to the end and inserts the date and time<sup>[15](docs/references.md#ref-15)</sup>. Save again to keep the new entry. The test file contained only the marker and one sentence when Notepad opened it.

| Both experiments, with the guest clock’s timestamp | Calculator’s ordinary About dialog |
| --- | --- |
| ![Notepad has added a time and date under the original sentence. Calculator shows 21.](docs/images/notepad-log-calculator.png) | ![About Calculator credits Kraig Brockschmidt and shows Windows 3.1 Standard Mode.](docs/images/calculator-author.png) |

## Who built Windows?

| Name or alias as recorded | What the source credits |
| --- | --- |
| Kraig Brockschmidt | The Scientific Calculator header<sup>[16](docs/references.md#ref-16)</sup> identifies him as a Microsoft co-op and contractor in 1988–89. Calculator’s About command<sup>[17](docs/references.md#ref-17)</sup> displays his name<sup>[18](docs/references.md#ref-18)</sup>. |
| Amit Chatterjee (`amitc`) | The December 1989 change notes<sup>[19](docs/references.md#ref-19)</sup> explain why Calculator could lose the last 1 in 0.00000000001. The special case for that exact number<sup>[20](docs/references.md#ref-20)</sup> is still there. |
| Clark R. Cyr | Calculator bug 11543<sup>[21](docs/references.md#ref-21)</sup> gets a separate fix for 0.1. Cyr also signed changes in Clock<sup>[22](docs/references.md#ref-22)</sup> and Notepad<sup>[23](docs/references.md#ref-23)</sup>. |
| `t-carlh` | Notepad’s August 1990 OS/2 change<sup>[24](docs/references.md#ref-24)</sup> raises filename and path limits from 128 to 260. |
| Randy Bertram and Ellen Gibel | The mouse driver<sup>[25](docs/references.md#ref-25)</sup> credits IBM’s Bertram with reporting a file handle left open by `mouse>nul` and Gibel at IBM Boca with the fix. |
| Ken Shirriff (`t-kens`) and Satoshi Nakajima | GDI credits Shirriff in FLOOD.ASM<sup>[26](docs/references.md#ref-26)</sup> and Nakajima in a December 1987 entry<sup>[27](docs/references.md#ref-27)</sup>. |
| Jean-Francois Peyroux (`jeanp`) and Raymond Endres (`rayen`) | The TrueType source pairs names with two development aliases in THUNK32.ASM<sup>[28](docs/references.md#ref-28)</sup> and SCP.ASM<sup>[29](docs/references.md#ref-29)</sup>. |
| Wes Cherry | Solitaire loads his credit<sup>[30](docs/references.md#ref-30)</sup> from its US resources<sup>[31](docs/references.md#ref-31)</sup> for the ordinary About dialog. |

## Game secrets

These findings come from reading the game sources. The desktop test does not run either game.

- **Minesweeper** defines `XYZZY` in non-debug builds<sup>[32](docs/references.md#ref-32)</sup>.
  Type the five letters and hold Ctrl while moving over the board, or tap Shift to toggle the effect<sup>[33](docs/references.md#ref-33)</sup>.
  The mouse handler<sup>[34](docs/references.md#ref-34)</sup> paints a single pixel at the desktop’s top left, black for a mine and white for a safe square.
  The separate `CHEAT` flag<sup>[35](docs/references.md#ref-35)</sup> is debug-only and pauses the timer in menus<sup>[36](docs/references.md#ref-36)</sup>.
- **Solitaire** checks Ctrl, Shift, and Alt together<sup>[37](docs/references.md#ref-37)</sup> when you click the stock.
  Holding all three draws one card for that click even in draw-three mode.

Solitaire’s card back dialog<sup>[38](docs/references.md#ref-38)</sup> calls its own control flow a “slimy fall through hack of doom.”

## The sundae tutorial

The dialog box lesson<sup>[39](docs/references.md#ref-39)</sup> lets you build a sundae. The tutorial even supplies three recipes<sup>[40](docs/references.md#ref-40)</sup> as sample documents. Its simulated Open dialog recognizes `chocolat.wri`, `strawber.wri`, and `vanilla.wri`<sup>[41](docs/references.md#ref-41)</sup>. Type your own filename and `DIALOG.C` overrides your choice<sup>[42](docs/references.md#ref-42)</sup> and serves chocolate.

### Maple yogurt math

The calorie tables<sup>[43](docs/references.md#ref-43)</sup> call the three bases chocolate, strawberry, and vanilla. Follow the button identifiers<sup>[44](docs/references.md#ref-44)</sup> to the English lesson text<sup>[45](docs/references.md#ref-45)</sup> and the customer is choosing Premium Ice Cream, Low-Fat Ice Cream, or Yogurt. The arrow control goes up to five scoops.

The flavor list<sup>[46](docs/references.md#ref-46)</sup> has a second surprise. The program loads the strings by resource number<sup>[47](docs/references.md#ref-47)</sup>, then matches the selected text<sup>[48](docs/references.md#ref-48)</sup> against that original order. So even though the list sorts alphabetically on screen, Maple gets the last value, which the programmer called cinnamon.

| Choice on screen | Name in the code or comment | Calories in the lesson |
| --- | --- | ---: |
| Premium Ice Cream | Chocolate | 300 per scoop |
| Low-Fat Ice Cream | Strawberry | 200 per scoop |
| Yogurt | Vanilla | 100 per scoop |
| Vanilla flavor | Nothing | 0 |
| Chocolate flavor | Whipped cream | 200 |
| Strawberry flavor | Chocolate sauce | 100 |
| Maple flavor | Cinnamon | 1 |

The two topping checkboxes<sup>[49](docs/references.md#ref-49)</sup> add 123 for chocolate sauce and 90 for nuts. The program adds the flavor once<sup>[50](docs/references.md#ref-50)</sup>, so one scoop of maple yogurt with no extras comes to **101**. These are sample numbers from the lesson.

### The testers’ menu

The tutorial makefile<sup>[51](docs/references.md#ref-51)</sup> documents a private build selected with `nmake private=`. Its keyboard handler<sup>[52](docs/references.md#ref-52)</sup> gives testers a few shortcuts that the normal release leaves out.

| Keys | What the private build does |
| --- | --- |
| Ctrl+A | Opens what the programmer calls the “super-menu”<sup>[53](docs/references.md#ref-53)</sup>, with buttons for individual lessons<sup>[54](docs/references.md#ref-54)</sup>. |
| Ctrl+C | Lists loaded bitmaps<sup>[55](docs/references.md#ref-55)</sup>, the click count, and whether the tutorial expects a double-click. |
| Ctrl+D | Searches ahead for a demo<sup>[56](docs/references.md#ref-56)</sup> and plays it. |
| Ctrl+F | Draws red rectangles<sup>[57](docs/references.md#ref-57)</sup> around the text areas. |
| Ctrl+N | Starts or stops an automated navigation test<sup>[58](docs/references.md#ref-58)</sup>. |
| Ctrl+W | Starts or stops screen capture<sup>[59](docs/references.md#ref-59)</sup>. `SaveAllScreens`<sup>[60](docs/references.md#ref-60)</sup> swaps two brushes for white, captures 640 × 480 images to `C:\TUTOR\TUTOR<number>.PCX`, and tries to advance through the lessons. It stops in the mouse section because it cannot advance there automatically. |

## Microsoft Lunch 3.0

Beside the WinHelp compression code sits LUNCH.N<sup>[61](docs/references.md#ref-61)</sup>, 5,420 lines of mail from 1990.
The opening cafeteria review carries Edwin Hoogerbeets’s byline. Other messages from `w-edwinh` turn lunch invitations into parodies.

- Microsoft Lunch 3.0 for DOS users<sup>[62](docs/references.md#ref-62)</sup> uses a sandwich as a pointing device and breaks the 640-calorie barrier with “16 mega bites.”
- A mock Bill Gates interview<sup>[63](docs/references.md#ref-63)</sup> opens with a dispute about how many interns Microsoft hired. Read it as satire.
- A message in hexadecimal<sup>[64](docs/references.md#ref-64)</sup> announces lunch in Building 8 at 12:15.
- The XENIX manual page for lunch(1)<sup>[65](docs/references.md#ref-65)</sup> documents version 3.01, a bug-fix release.
- Ten reasons Bill should join the interns<sup>[66](docs/references.md#ref-66)</sup> include a promise to spare him a lawsuit over “the look and feel of his burger.”
- `1231: A Lunch Oddessy`<sup>[67](docs/references.md#ref-67)</sup> credits Building 5 Cafeteria and Magic with special effects. Its invented reviews include Bill Gates, Steve Ballmer, and a hungry Roger Ebert.
- The last seven messages<sup>[68](docs/references.md#ref-68)</sup> have empty bodies. Sort the subject lines by the messages’ `Date` headers on August 30, 1990 and you get the whole invitation, one fragment at a time. Edwin wanted everyone to meet in Building 1 at 12:30.

## WinHelp banter

**A first revision note.** On July 24, 1990, JohnSc wrote in the OS/2 layer’s assertion handler<sup>[69](docs/references.md#ref-69)</sup>, “My first revision history comment! Oh boy!” The change routes messages to standard output so testers can save them more easily. JohnSc also takes responsibility for the whole sort directory<sup>[70](docs/references.md#ref-70)</sup>. The README calls the copy “insurance” and gives the upstream location as `\\looney\tunes`.

**Peer review.** The end of a palette declaration<sup>[71](docs/references.md#ref-71)</sup> asks Larry for a more inventive response to Windows-specific declarations than a long, typed-out scream.

**Two schools of documentation.** `FindSplTextWidth`<sup>[72](docs/references.md#ref-72)</sup> lists five inputs and a return value, then admits, “Nobody knows why this function works the way it does.” The next comment speculates about monochrome fonts. The author of the sorting routine<sup>[73](docs/references.md#ref-73)</sup> warns, “This stuff is horrendous, so don't look too closely or you'll get brain damage.” Then comes a perfectly serviceable explanation of how to choose a pivot from three elements. The warning also survives in HCSORT<sup>[74](docs/references.md#ref-74)</sup> and TXTSORT<sup>[75](docs/references.md#ref-75)</sup>.

**The mystical incantation.** `HWPROC.C`<sup>[76](docs/references.md#ref-76)</sup> starts a workaround with “Kids - Don't try this at home.” It credits Raman with a way to get an older computer-based training program to leave Help alone. The code looks for a window called `CbtComm`, sends two messages, and displays a warning about the tutorial.

## DOS and the kernel

In `DXVCPIBT.ASM`<sup>[77](docs/references.md#ref-77)</sup>, a memory manager check reads like a story. All the names below are real assembly labels.

1. If the usual expanded memory driver is missing or too old, `Help_Me_Mr_Wizard`<sup>[78](docs/references.md#ref-78)</sup> gives it one more chance. EMM386 might be running with `NOEMS`.
2. `Are_They_Friendly_Spirits`<sup>[79](docs/references.md#ref-79)</sup> lists five alternative device names. `Rocky_Watch_Me_Pull_A_Rabbit_Out_Of_My_Hat`<sup>[80](docs/references.md#ref-80)</sup> tries to open one.
3. On failure, `This_Little_Piggy_Stayed_Home`<sup>[81](docs/references.md#ref-81)</sup> tries the next name. On success, `Ask_The_Wizard` checks whether the memory manager provides the interface Windows needs.
4. `Ding_Dong_The_Witch_Is_Dead`<sup>[82](docs/references.md#ref-82)</sup> sets the carry flag to report failure. Both paths go home through `Were_Not_In_Kansas_Anymore_Toto`.

### The Box of Doom

- **An unpopular dialog.** Earle R. Horton’s May 1991 entry<sup>[83](docs/references.md#ref-83)</sup> calls the Unrecoverable Application Error dialog the “box that everyone seems to dislike so much.” The kernel procedure is `Display_Box_of_Doom`. Its private formatter<sup>[84](docs/references.md#ref-84)</sup> asks, “Can we find a module to blame?”
- **A boot sector that goes nowhere.** The DOS RAM drive needs a recognizable disk layout<sup>[85](docs/references.md#ref-85)</sup> and warns that nobody should ever execute the boot code. The entire stub<sup>[86](docs/references.md#ref-86)</sup> is a jump straight back to itself. The driver compares those bytes<sup>[87](docs/references.md#ref-87)</sup> when checking a disk.
- **A dramatic exit.** The 386 virtual machine manager sends failed QEMM compatibility checks to `Q5xPukeAndDie`<sup>[88](docs/references.md#ref-88)</sup>. Its debug message reads “QEMM 5.xx hack-o-rama failed, code mismatch.” Then `Q5xBail`<sup>[89](docs/references.md#ref-89)</sup> restores the registers and returns.
- **An OS/2 deadline.** Kernel code for expanding data segments for OS/2’s `m.exe`<sup>[90](docs/references.md#ref-90)</sup> admits that “Due to the late date this is being sleazed in instead of being done right.” The author sketches the preferred solution in the next three lines.
- **Who gets a function?** David N. Weise’s July 1989 entry<sup>[91](docs/references.md#ref-91)</sup> describes `GetWinFlags` as a convenience “for those wimps that can't import __WinFlags properly!” A separate list box helper<sup>[92](docs/references.md#ref-92)</sup> is actually named `LBTabTheTextOutForWimps`.

## Windows quirks

### Printing on faith

Print Manager<sup>[93](docs/references.md#ref-93)</sup> accepts both `WN_SUCCESS` and `WN_CONNECTION_CLOSED` when looking up a network printer. The programmer says they keep their fingers crossed until the actual print job.

The common dialog spinner<sup>[94](docs/references.md#ref-94)</sup> has a similar philosophy. Just before calling `SetWindowPos` if the new rectangle differs from the old one, it says “Keep our fingers crossed--hope this isn't infinite”.

### App oddities

| Application | What the source says |
| --- | --- |
| Calendar | Pressing OK in the alarm settings<sup>[95](docs/references.md#ref-95)</sup> marks a file as changed even if every value stayed the same. The author says “that's close enough” and calls comparing the values a waste of code. |
| System Configuration Editor | The save prompt<sup>[96](docs/references.md#ref-96)</sup> handles Yes and No separately. The remaining branch says “user is indecisive wimp, or we couldn't do the messagebox” and cancels closing the window. |
| Clock | An old About dialog resource<sup>[97](docs/references.md#ref-97)</sup> gives its OK button the temporary identifier `ID_JUNK`<sup>[98](docs/references.md#ref-98)</sup>. The About command in the C source<sup>[99](docs/references.md#ref-99)</sup> calls the shared shell dialog. |
| Object Packager | `STUPIDITY`<sup>[100](docs/references.md#ref-100)</sup> is the compile-time switch guarding some code that sets the text and background colors of a caption bar. |
| File Manager | A drag operation on a program jumps to `HDC_HACK_FROM_HELL`<sup>[101](docs/references.md#ref-101)</sup> to supply a full pathname in shared memory. An earlier comment<sup>[102](docs/references.md#ref-102)</sup> says the hDC Express editor relies on it. |
| Sound Recorder | `SOUNDREC.C`<sup>[103](docs/references.md#ref-103)</sup> includes `NOCRAP.H`<sup>[104](docs/references.md#ref-104)</sup>, which defines `NOSOUND`. That trims the old driver declarations from the Windows header<sup>[105](docs/references.md#ref-105)</sup>. Sound Recorder then includes the multimedia header. |
| MIDI Mapper | `hBanana` and `rcBanana`<sup>[106](docs/references.md#ref-106)</sup> position the “banana button.” Its click handler<sup>[107](docs/references.md#ref-107)</sup> switches patch numbering<sup>[108](docs/references.md#ref-108)</sup> between 0–127 and 1–128. |
| MIDI Mapper, again | The editor README<sup>[109](docs/references.md#ref-109)</sup> explains that the properties dialog can check for duplicate names during Save As. The author then admits to having no way to invoke Save As in that version. |

### Drivers and debugging

- USER.DEF<sup>[110](docs/references.md#ref-110)</sup> assigns ordinal 301 to `BOZOSLIVEHERE`. The assembly entry point<sup>[111](docs/references.md#ref-111)</sup> issues a debug warning before jumping to the edit control’s window procedure.
- The 386 standalone debug dump<sup>[112](docs/references.md#ref-112)</sup> tells the reader to fetch pencil and paper, then shouts “DO NOT INJURE YOUR BRAIN BY BEING A BOZO!!!!!!!!”
- The four-plane display driver<sup>[113](docs/references.md#ref-113)</sup> signs off at a return instruction with “we're done, go home, have a beer.”
- The DOS font preview<sup>[114](docs/references.md#ref-114)</sup> lists `BEAR.EXE` in a fictional directory. Every entry is stamped March 1, 1992 at 3:10 a.m. USER.DEF<sup>[115](docs/references.md#ref-115)</sup> also uses names like `BEAR11` for internal exports. Neither file explains the `t-bear` credit.
- The four-plane scanline routine<sup>[116](docs/references.md#ref-116)</sup> asks “Did your mother ever tell you about the old double XOR trick for setting some subset of the bits within a byte?” Earlier, it gives stage directions for saying “The EGA”<sup>[117](docs/references.md#ref-117)</sup> with “a tone of pending doom.”
- The desktop grid code<sup>[118](docs/references.md#ref-118)</sup> introduces itself as “Sleazy Desktop Grid Hack-o-rama.” A few lines later `WHATISTHISDOING` selects an alternative way of rounding the window position.
- A menu measurement routine<sup>[119](docs/references.md#ref-119)</sup> puts a complaint about a compiler optimization inside `COPTIMIZERSUCKS`. The complaint is bare English inside the conditional block. Defining it would feed that English to the C compiler.
- Windows hook code<sup>[120](docs/references.md#ref-120)</sup> calls an Excel compatibility fix a “Sleazy hack from hell.” Excel put code in a block of allocated memory. When the usual module lookup failed, Windows tried another way to find the owner.
- The mouse driver’s “secret” capital M call<sup>[121](docs/references.md#ref-121)</sup> returns the address of a copyright string<sup>[122](docs/references.md#ref-122)</sup>. The Windows swapper<sup>[123](docs/references.md#ref-123)</sup> checks its first two letters to identify an old Microsoft mouse driver.

## Build stories

**Six ways to write a path.** Windows Setup’s `fnEditPath`<sup>[124](docs/references.md#ref-124)</sup> has to edit `AUTOEXEC.BAT`. The developer vents about the number of ways people write a search path. All six examples, including variations with spaces and an optional `SET`, work in DOS.

The Setup test program<sup>[125](docs/references.md#ref-125)</sup> sets its installation path to `C:\goober`. Its plan is to “add the world” to `CONFIG.SYS`<sup>[126](docs/references.md#ref-126)</sup>. After requesting EGA, HIMEM, and SmartDrive settings, the author throws in a RAM drive with a value of 4444.

**The build scripts talk back.** WinHelp’s `HMAKE.BAT`<sup>[127](docs/references.md#ref-127)</sup> tells developers why it needs special flags to pass options with equals signs, ending with “(Thank you DOS).” The Sonic build script<sup>[128](docs/references.md#ref-128)</sup> complains that DOS is “too stupid” to make the environment change it wants. It repeats the complaint in the help text it prints<sup>[129](docs/references.md#ref-129)</sup>.

**An apology from Windows Write.** In January 1988, the OEM Support Group<sup>[130](docs/references.md#ref-130)</sup> calls Windows Write a “weird bird” because it requires a separate set of tools. The group signs an apology and promises to try to fix it. Thirteen months later<sup>[131](docs/references.md#ref-131)</sup>, `pault` reports that the Windows 3.0 build is working with the shared development tools. By October 1989<sup>[132](docs/references.md#ref-132)</sup>, the same file records the removal of a printer feature “primarily because none of the other apps had it!”

## Further reading

- [Build and test the desktop](docs/build.md)
- [Explore the architecture and OS/2 changes](docs/architecture.md)
- [Browse the source references](docs/references.md)
- [Win31 CD files on the Internet Archive](https://archive.org/download/ibm-os2-v2.x-windows-3.1-source-code/) — the build tools use `Win31.bin`.

This repository excludes the original source, compilers, disc image, and rebuilt binaries.
