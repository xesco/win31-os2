# Source references

Each path starts at the root of the [extracted Win31 CD](build.md#prepare-the-disc). Line numbers refer to the original files. Follow the section links to return to the analysis.

- [Discoveries](#discoveries)
- [Architecture](#architecture)
- [Build guide](#build-guide)

## Discoveries

| Ref | File on disc | Line | Section |
| ---: | --- | ---: | --- |
| <a name="ref-1"></a>1 | `win31/win31/core/shell/library/MAKEFILE` | 40 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-2"></a>2 | `win31/win31/core/shell/progman/PMCOMMAN.C` | 652 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-3"></a>3 | `win31/win31/core/shell/library/WATSON.C` | 147 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-4"></a>4 | `win31/win31/core/shell/library/WATSON.C` | 334 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-5"></a>5 | `win31/win31/core/shell/library/WATSON.C` | 206 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-6"></a>6 | `win31/win31/core/shell/library/WATSON02.RLE` | — | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-7"></a>7 | `win31/win31/core/shell/library/messages/usa/WATSON.SRC` | 16 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-8"></a>8 | `win31/win31/core/shell/library/messages/usa/WATSON.SRC` | 103 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-9"></a>9 | `win31/win31/core/shell/library/messages/usa/WATSON.RC` | 9 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-10"></a>10 | `win31/win31/core/shell/library/WATSON.C` | 52 | [Hidden credits](../README.md#hidden-credits) |
| <a name="ref-11"></a>11 | `win31/win31/apps/calc/SCICOMM.C` | 443 | [Calculator on repeat](../README.md#calculator-on-repeat) |
| <a name="ref-12"></a>12 | `win31/win31/apps/calc/SCICOMM.C` | 455 | [Calculator on repeat](../README.md#calculator-on-repeat) |
| <a name="ref-13"></a>13 | `win31/win31/apps/calc/SCICALC.H` | 90 | [Calculator on repeat](../README.md#calculator-on-repeat) |
| <a name="ref-14"></a>14 | `win31/win31/apps/notepad/NPFILE.C` | 224 | [Notepad’s diary](../README.md#notepads-diary) |
| <a name="ref-15"></a>15 | `win31/win31/apps/notepad/NPFILE.C` | 257 | [Notepad’s diary](../README.md#notepads-diary) |
| <a name="ref-16"></a>16 | `win31/win31/apps/calc/SCIDISP.C` | 3 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-17"></a>17 | `win31/win31/apps/calc/SCIMENU.C` | 233 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-18"></a>18 | `win31/win31/apps/calc/messages/usa/CALC.RC` | 266 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-19"></a>19 | `win31/win31/apps/calc/SCIDISP.C` | 14 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-20"></a>20 | `win31/win31/apps/calc/SCIDISP.C` | 114 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-21"></a>21 | `win31/win31/apps/calc/SCIDISP.C` | 100 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-22"></a>22 | `win31/win31/apps/clock/CLKINIT.C` | 133 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-23"></a>23 | `win31/win31/apps/notepad/NPFILE.C` | 162 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-24"></a>24 | `win31/win31/apps/notepad/NOTEPAD.H` | 204 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-25"></a>25 | `win31/win31/drivers/mouse/spag/INIT.ASM` | 1328 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-26"></a>26 | `win31/win31/core/gdi/FLOOD.ASM` | 10 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-27"></a>27 | `win31/win31/core/gdi/BRUTE.ASM` | 1164 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-28"></a>28 | `win31/win31/core/gdi/truetype/src/THUNK32.ASM` | 11 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-29"></a>29 | `win31/win31/core/gdi/truetype/src/SCP.ASM` | 9 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-30"></a>30 | `win31/win31/apps/games/sol/SOL.C` | 534 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-31"></a>31 | `win31/win31/apps/games/sol/messages/usa/SOL.RC` | 51 | [Who built Windows?](../README.md#who-built-windows) |
| <a name="ref-32"></a>32 | `win31/win31/apps/games/winmine/MAIN.C` | 91 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-33"></a>33 | `win31/win31/apps/games/winmine/MAIN.C` | 560 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-34"></a>34 | `win31/win31/apps/games/winmine/MAIN.C` | 634 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-35"></a>35 | `win31/win31/apps/games/winmine/MAIN.H` | 3 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-36"></a>36 | `win31/win31/apps/games/winmine/MAIN.C` | 693 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-37"></a>37 | `win31/win31/apps/games/sol/KLOND.C` | 465 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-38"></a>38 | `win31/win31/apps/games/sol/MARQ.C` | 166 | [Game secrets](../README.md#game-secrets) |
| <a name="ref-39"></a>39 | `win31/win31/apps/tutor/database/WINTUTOR.REF` | 1007 | [The sundae tutorial](../README.md#the-sundae-tutorial) |
| <a name="ref-40"></a>40 | `win31/win31/apps/tutor/database/WINTUTOR.REF` | 1019 | [The sundae tutorial](../README.md#the-sundae-tutorial) |
| <a name="ref-41"></a>41 | `win31/win31/apps/tutor/messages/usa/STRTABLE.RC` | 98 | [The sundae tutorial](../README.md#the-sundae-tutorial) |
| <a name="ref-42"></a>42 | `win31/win31/apps/tutor/DIALOG.C` | 289 | [The sundae tutorial](../README.md#the-sundae-tutorial) |
| <a name="ref-43"></a>43 | `win31/win31/apps/tutor/BUSYBOX.C` | 55 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-44"></a>44 | `win31/win31/apps/tutor/BUSYBOX.C` | 243 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-45"></a>45 | `win31/win31/apps/tutor/database/WINTUTOR.REF` | 1656 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-46"></a>46 | `win31/win31/apps/tutor/messages/usa/STRTABLE.RC` | 68 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-47"></a>47 | `win31/win31/apps/tutor/BUSYBOX.C` | 327 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-48"></a>48 | `win31/win31/apps/tutor/BUSYBOX.C` | 411 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-49"></a>49 | `win31/win31/apps/tutor/BUSYBOX.C` | 466 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-50"></a>50 | `win31/win31/apps/tutor/BUSYBOX.C` | 746 | [Maple yogurt math](../README.md#maple-yogurt-math) |
| <a name="ref-51"></a>51 | `win31/win31/apps/tutor/MAKEFILE` | 3 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-52"></a>52 | `win31/win31/apps/tutor/HELPER.C` | 94 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-53"></a>53 | `win31/win31/apps/tutor/HELPER.C` | 116 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-54"></a>54 | `win31/win31/apps/tutor/messages/usa/PRIVATE.DLG` | 6 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-55"></a>55 | `win31/win31/apps/tutor/HELPER.C` | 135 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-56"></a>56 | `win31/win31/apps/tutor/HELPER.C` | 152 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-57"></a>57 | `win31/win31/apps/tutor/HELPER.C` | 96 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-58"></a>58 | `win31/win31/apps/tutor/HELPER.C` | 187 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-59"></a>59 | `win31/win31/apps/tutor/HELPER.C` | 200 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-60"></a>60 | `win31/win31/apps/tutor/COMMON.C` | 664 | [The testers’ menu](../README.md#the-testers-menu) |
| <a name="ref-61"></a>61 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | — | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-62"></a>62 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 217 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-63"></a>63 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 1264 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-64"></a>64 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 3828 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-65"></a>65 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 3943 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-66"></a>66 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 3606 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-67"></a>67 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 4466 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-68"></a>68 | `win31/winhelp/help3.1/src/zeck/LUNCH.N` | 5373 | [Microsoft Lunch 3.0](../README.md#microsoft-lunch-30) |
| <a name="ref-69"></a>69 | `win31/winhelp/help3.1/src/os2layer/ASSERTF.C` | 16 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-70"></a>70 | `win31/winhelp/help3.1/src/sort/README` | 1 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-71"></a>71 | `win31/winhelp/help3.1/inc/FRAME.H` | 223 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-72"></a>72 | `win31/winhelp/help3.1/src/winpmlyr/TEXTOUT.C` | 69 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-73"></a>73 | `win31/winhelp/help3.1/src/sort/MSLSORT.ASM` | 165 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-74"></a>74 | `win31/winhelp/help3.1/src/sort/HCSORT.ASM` | 170 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-75"></a>75 | `win31/winhelp/help3.1/src/sort/TXTSORT.ASM` | 165 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-76"></a>76 | `win31/winhelp/help3.1/src/winapp/HWPROC.C` | 398 | [WinHelp banter](../README.md#winhelp-banter) |
| <a name="ref-77"></a>77 | `win31/win31/core/dosx/DXVCPIBT.ASM` | 261 | [DOS and the kernel](../README.md#dos-and-the-kernel) |
| <a name="ref-78"></a>78 | `win31/win31/core/dosx/DXVCPIBT.ASM` | 284 | [DOS and the kernel](../README.md#dos-and-the-kernel) |
| <a name="ref-79"></a>79 | `win31/win31/core/dosx/DXVCPIBT.ASM` | 204 | [DOS and the kernel](../README.md#dos-and-the-kernel) |
| <a name="ref-80"></a>80 | `win31/win31/core/dosx/DXVCPIBT.ASM` | 291 | [DOS and the kernel](../README.md#dos-and-the-kernel) |
| <a name="ref-81"></a>81 | `win31/win31/core/dosx/DXVCPIBT.ASM` | 301 | [DOS and the kernel](../README.md#dos-and-the-kernel) |
| <a name="ref-82"></a>82 | `win31/win31/core/dosx/DXVCPIBT.ASM` | 313 | [DOS and the kernel](../README.md#dos-and-the-kernel) |
| <a name="ref-83"></a>83 | `win31/win31/core/kernel/LDINT.ASM` | 143 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-84"></a>84 | `win31/win31/core/kernel/LDINT.ASM` | 274 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-85"></a>85 | `win31/dos/dev/ramdrive/RAMDRIVE.ASM` | 356 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-86"></a>86 | `win31/dos/dev/ramdrive/RAMDRIVE.ASM` | 396 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-87"></a>87 | `win31/dos/dev/ramdrive/RAMDRIVE.ASM` | 2257 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-88"></a>88 | `win31/win31/win386r/vmm/SYSCTRL.ASM` | 1491 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-89"></a>89 | `win31/win31/win386r/vmm/SYSCTRL.ASM` | 1487 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-90"></a>90 | `win31/win31/core/kernel/LDSEG.ASM` | 1049 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-91"></a>91 | `win31/win31/core/kernel/CONTEXT.ASM` | 960 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-92"></a>92 | `win31/win31/core/user/LB.H` | 244 | [The Box of Doom](../README.md#the-box-of-doom) |
| <a name="ref-93"></a>93 | `win31/win31/core/shell/printman/SPINIT.C` | 499 | [Printing on faith](../README.md#printing-on-faith) |
| <a name="ref-94"></a>94 | `win31/win31/sdk/commdlg/SPINNER.C` | 659 | [Printing on faith](../README.md#printing-on-faith) |
| <a name="ref-95"></a>95 | `win31/win31/apps/calendar/CALCMD.C` | 300 | [App oddities](../README.md#app-oddities) |
| <a name="ref-96"></a>96 | `win31/win31/apps/sysedit/SYSEDIT.C` | 839 | [App oddities](../README.md#app-oddities) |
| <a name="ref-97"></a>97 | `win31/win31/apps/clock/messages/usa/CLOCK.DLG` | 18 | [App oddities](../README.md#app-oddities) |
| <a name="ref-98"></a>98 | `win31/win31/apps/clock/CLOCK.H` | 104 | [App oddities](../README.md#app-oddities) |
| <a name="ref-99"></a>99 | `win31/win31/apps/clock/CLOCK.C` | 1561 | [App oddities](../README.md#app-oddities) |
| <a name="ref-100"></a>100 | `win31/win31/apps/packager/PANE.C` | 362 | [App oddities](../README.md#app-oddities) |
| <a name="ref-101"></a>101 | `win31/win31/core/shell/winfile/WFDIRSRC.C` | 847 | [App oddities](../README.md#app-oddities) |
| <a name="ref-102"></a>102 | `win31/win31/core/shell/winfile/WFDIRSRC.C` | 701 | [App oddities](../README.md#app-oddities) |
| <a name="ref-103"></a>103 | `win31/sonic/soundrec/SOUNDREC.C` | 7 | [App oddities](../README.md#app-oddities) |
| <a name="ref-104"></a>104 | `win31/sonic/soundrec/NOCRAP.H` | 13 | [App oddities](../README.md#app-oddities) |
| <a name="ref-105"></a>105 | `win31/sonic/tools/inc/WINDOWS.H` | 5286 | [App oddities](../README.md#app-oddities) |
| <a name="ref-106"></a>106 | `win31/sonic/cpl/midi/PATCH.C` | 556 | [App oddities](../README.md#app-oddities) |
| <a name="ref-107"></a>107 | `win31/sonic/cpl/midi/PATCH.C` | 197 | [App oddities](../README.md#app-oddities) |
| <a name="ref-108"></a>108 | `win31/sonic/cpl/midi/PATCH.C` | 721 | [App oddities](../README.md#app-oddities) |
| <a name="ref-109"></a>109 | `win31/sonic/cpl/midi/README.TXT` | 158 | [App oddities](../README.md#app-oddities) |
| <a name="ref-110"></a>110 | `win31/win31/core/user/USER.DEF` | 371 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-111"></a>111 | `win31/win31/core/user/EDITASM.ASM` | 16 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-112"></a>112 | `win31/win31/win386r/vmm/debug/DEBUGTR.ASM` | 380 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-113"></a>113 | `win31/win31/drivers/display/4plane/SPECIAL.INC` | 1843 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-114"></a>114 | `win31/win31/win386r/vmdosapp/FONTDLG.C` | 183 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-115"></a>115 | `win31/win31/core/user/USER.DEF` | 73 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-116"></a>116 | `win31/win31/drivers/display/4plane/SCANLINE.ASM` | 3325 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-117"></a>117 | `win31/win31/drivers/display/4plane/SCANLINE.ASM` | 1250 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-118"></a>118 | `win31/win31/core/user/WMMOVE.C` | 89 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-119"></a>119 | `win31/win31/core/user/MNCOMPUT.C` | 91 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-120"></a>120 | `win31/win31/core/user/WINHOOK.ASM` | 143 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-121"></a>121 | `win31/win31/drivers/mouse/spag/MOUSE.ASM` | 1074 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-122"></a>122 | `win31/win31/drivers/mouse/spag/MOUSEVAR.ASM` | 1513 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-123"></a>123 | `win31/win31/core/winoldap/swapper/WOAMOUSE.ASM` | 333 | [Drivers and debugging](../README.md#drivers-and-debugging) |
| <a name="ref-124"></a>124 | `win31/win31/apps/setup/common/BOOTUTIL.C` | 54 | [Build stories](../README.md#build-stories) |
| <a name="ref-125"></a>125 | `win31/win31/apps/setup/common/TEST.C` | 59 | [Build stories](../README.md#build-stories) |
| <a name="ref-126"></a>126 | `win31/win31/apps/setup/common/TEST.C` | 88 | [Build stories](../README.md#build-stories) |
| <a name="ref-127"></a>127 | `win31/winhelp/help3.1/bin/HMAKE.BAT` | 46 | [Build stories](../README.md#build-stories) |
| <a name="ref-128"></a>128 | `win31/sonic/build/DOITALL.BAT` | 11 | [Build stories](../README.md#build-stories) |
| <a name="ref-129"></a>129 | `win31/sonic/build/DOITALL.BAT` | 124 | [Build stories](../README.md#build-stories) |
| <a name="ref-130"></a>130 | `win31/win31/apps/write/README.TXT` | 5 | [Build stories](../README.md#build-stories) |
| <a name="ref-131"></a>131 | `win31/win31/apps/write/README.TXT` | 17 | [Build stories](../README.md#build-stories) |
| <a name="ref-132"></a>132 | `win31/win31/apps/write/README.TXT` | 143 | [Build stories](../README.md#build-stories) |

## Architecture

| Ref | File on disc | Line | Section |
| ---: | --- | ---: | --- |
| <a name="ref-133"></a>133 | `readme.txt` | — | [Windows 3.1 for OS/2 source map](architecture.md#windows-31-for-os2-source-map) |
| <a name="ref-134"></a>134 | `win31/win31/core/inc/VERSION.H` | — | [Windows 3.1 for OS/2 source map](architecture.md#windows-31-for-os2-source-map) |
| <a name="ref-135"></a>135 | `win31/dos/dev/MAKEFILE` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-136"></a>136 | `win31/sonic/build/README` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-137"></a>137 | `win31/winhelp/SETENV.CMD` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-138"></a>138 | `win31/win31/BUILD.BAT` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-139"></a>139 | `win31/win31/core/MAKEFILE` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-140"></a>140 | `win31/win31/core/kernel/LDBOOT.ASM` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-141"></a>141 | `win31/win31/core/kernel/TASK.ASM` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-142"></a>142 | `win31/win31/MAKEFILE` | — | [Project boundaries](architecture.md#project-boundaries) |
| <a name="ref-143"></a>143 | `win31/win31/apps/clock/CLOCK.C` | 1811 | [How Clock reads the time and paints a window](architecture.md#how-clock-reads-the-time-and-paints-a-window) |
| <a name="ref-144"></a>144 | `win31/win31/apps/clock/CLOCK.C` | 1700 | [How Clock reads the time and paints a window](architecture.md#how-clock-reads-the-time-and-paints-a-window) |
| <a name="ref-145"></a>145 | `win31/win31/apps/clock/CLOCK.C` | 1226 | [How Clock reads the time and paints a window](architecture.md#how-clock-reads-the-time-and-paints-a-window) |
| <a name="ref-146"></a>146 | `win31/win31/apps/clock/GETTIME.ASM` | 28 | [How Clock reads the time and paints a window](architecture.md#how-clock-reads-the-time-and-paints-a-window) |
| <a name="ref-147"></a>147 | `win31/win31/core/user/PAINT.ASM` | — | [How Clock reads the time and paints a window](architecture.md#how-clock-reads-the-time-and-paints-a-window) |
| <a name="ref-148"></a>148 | `win31/win31/core/user/WMPAINT.C` | — | [How Clock reads the time and paints a window](architecture.md#how-clock-reads-the-time-and-paints-a-window) |
| <a name="ref-149"></a>149 | `win31/win31/apps/notepad/NOTEPAD.H` | 204 | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-150"></a>150 | `win31/win31/apps/notepad/MAKEFILE` | — | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-151"></a>151 | `win31/win31/apps/notepad/messages/usa/NOTEPAD.DLG` | 58 | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-152"></a>152 | `win31/win31/apps/clock/MAKEFILE` | 13 | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-153"></a>153 | `win31/win31/apps/clock/CLOCK.C` | 6 | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-154"></a>154 | `win31/win31/core/shell/winfile/WINFILE.C` | 406 | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-155"></a>155 | `win31/win31/core/kernel/TASK.ASM` | 468 | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |
| <a name="ref-156"></a>156 | `win31/win31/drivers/display/8plane/xga/asm/BITBLT.ASM` | — | [OS/2 behavior and IBM attribution](architecture.md#os2-behavior-and-ibm-attribution) |

## Build guide

| Ref | File on disc | Line | Section |
| ---: | --- | ---: | --- |
| <a name="ref-157"></a>157 | `win31/win31/core/libw/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-158"></a>158 | `win31/win31/sdk/commdlg/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-159"></a>159 | `win31/win31/core/kernel/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-160"></a>160 | `win31/win31/core/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-161"></a>161 | `win31/win31/core/user/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-162"></a>162 | `win31/win31/core/gdi/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-163"></a>163 | `win31/win31/core/gdi/truetype/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-164"></a>164 | `win31/win31/core/libw/clib/MAKEFILE` | — | [Build order](build.md#build-order) |
| <a name="ref-165"></a>165 | `win31/win31/core/shell/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-166"></a>166 | `win31/win31/core/system/SYSTEM` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-167"></a>167 | `win31/win31/drivers/comm/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-168"></a>168 | `win31/win31/drivers/keyboard/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-169"></a>169 | `win31/win31/drivers/mouse/msmouse/MOUSE1` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-170"></a>170 | `win31/win31/drivers/display/4plane/vga/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-171"></a>171 | `win31/win31/core/winoldap/setup/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-172"></a>172 | `win31/win31/core/dosx/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-173"></a>173 | `win31/sonic/mmsound/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-174"></a>174 | `win31/sonic/mmsound/MMSOUND.DEF` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-175"></a>175 | `win31/win31/core/winoldap/woa286rm/WINNEWAP` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-176"></a>176 | `win31/win31/core/winoldap/swapper/WINOLDAP` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-177"></a>177 | `win31/win31/core/winoldap/swapper/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-178"></a>178 | `win31/win31/core/winoldap/grabbers/vga/vgacolor/MAKEFILE` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-179"></a>179 | `win31/win31/apps/setup/SYSTEM.SRC` | — | [Standard-mode desktop](build.md#standard-mode-desktop) |
| <a name="ref-180"></a>180 | `win31/win31/apps/calc/MAKEFILE` | 12 | [Two Calculator builds](build.md#two-calculator-builds) |
| <a name="ref-181"></a>181 | `win31/win31/apps/calc/SCICALC.LNK` | — | [Two Calculator builds](build.md#two-calculator-builds) |
| <a name="ref-182"></a>182 | `win31/win31/dev/lib/WIN87EM.LIB` | — | [Two Calculator builds](build.md#two-calculator-builds) |
| <a name="ref-183"></a>183 | `win31/win31/core/libw/clib/MAKEFILE` | 39 | [Two Calculator builds](build.md#two-calculator-builds) |
| <a name="ref-184"></a>184 | `win31/win31/BUILD.BAT` | — | [Scope](build.md#scope) |
