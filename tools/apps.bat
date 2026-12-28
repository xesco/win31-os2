@echo off
d:
path d:\win31\dev\tools;z:\
set include=d:\win31\core\inc;d:\win31\dev\inc;d:\win31\sdk\commdlg;d:\win31\win386r\include
set lib=d:\win31\core\libw;d:\win31\core\libw\clib;d:\win31\sdk\commdlg;d:\win31\dev\lib
set tmp=d:\
set temp=d:\
set make=xmsmake
goto %1

:libs
cd \win31\core\libw
nmake libw.lib kernel.lib shell.lib user.lib > d:\imp.log
if errorlevel 1 goto fail
cd clib
nmake slibcaw.lib mlibcew.lib slibcew.lib > d:\clib.log
if errorlevel 1 goto fail
nmake mdllcew.lib sdllcew.lib > d:\mdll.log
if errorlevel 1 goto fail
goto done

:apps
cd \win31\sdk\commdlg
nmake > d:\commdlg.log
if errorlevel 1 goto fail
cd \win31\apps\clock
nmake OS2=1 > d:\clock.log
if errorlevel 1 goto fail
cd ..\notepad
nmake OS2=1 > d:\notepad.log
if errorlevel 1 goto fail
cd ..\calc
nmake OS2=1 > d:\calc.log
if errorlevel 1 goto fail
goto done

:altcalc
cd \win31\core\libw\clib
nmake mlibcaw.lib > d:\altlib.log
if errorlevel 1 goto fail
cd \win31\apps\calc
nmake OS2=1 > d:\altcalc.log
if errorlevel 1 goto fail
goto done

:kernel
cd \win31\core\kernel
xmsmake 286P=1 DEST=RETAIL2 A1FLAGS=-DPROTECTMODE CFLAGS= BREAK= > d:\krnl286.log
if errorlevel 1 goto fail
xmsmake 386P=1 DEST=RETAIL3 A1FLAGS="-DPROTECTMODE -DPM386" CFLAGS=-DPM386 BREAK= > d:\krnl386.log
if errorlevel 1 goto fail
goto done

:user
cd \win31\core\user
xmsmake RETAIL=1 > d:\user.log
if errorlevel 1 goto fail
goto done

:gdi
cd \win31\core\gdi
xmsmake RETAIL=1 > d:\gdi.log
if errorlevel 1 goto fail
goto done

:shell
cd \win31\core\shell\library
xmsmake > d:\shell.log
if errorlevel 1 goto fail
cd ..\progman
xmsmake > d:\progman.log
if errorlevel 1 goto fail
cd ..\winfile
xmsmake > d:\winfile.log
if errorlevel 1 goto fail
goto done

:drivers
cd \win31\core\system
nmake -f system > d:\system.log
if errorlevel 1 goto fail
cd \win31\drivers\comm
nmake > d:\comm.log
if errorlevel 1 goto fail
cd ..\keyboard
nmake kbd.drv > d:\kbd.log
if errorlevel 1 goto fail
cd ..\mouse\msmouse
nmake -f mouse1 > d:\mouse.log
if errorlevel 1 goto fail
mapsym mouse > d:\msym.log
if errorlevel 1 goto fail
cd \win31\drivers\display\4plane\vga
xmsmake > d:\vga.log
if errorlevel 1 goto fail
goto done

:startup
cd \
cl -c -u -G2ws -Zpe -Os boottest.c > d:\boottest.log
if errorlevel 1 goto fail
link boottest,boottest/noe/nod/align:16,,libw snocrt,boottest.def; >> d:\boottest.log
if errorlevel 1 goto fail
cd \win31\core\winoldap\setup
xmsmake wincom.vga > d:\win.log
if errorlevel 1 goto fail
cd \win31\core\dosx
xmsmake SRC=.. DEST=retail OPTIONS= > d:\dosx.log
if errorlevel 1 goto fail
cd \sonic\mmsound
set include=d:\sonic\inc;d:\sonic\mmsystem;%include%
path %path%;d:\sonic\tools\bin
nmake DEBUG=NO > d:\sound.log
if errorlevel 1 goto fail
goto done

:winoldap
cd \win31\core\winoldap\woa286rm
xmsmake -f winnewap > d:\woa.log
if errorlevel 1 goto fail
cd ..\swapper
xmsmake -f winoldap > d:\wswap.log
if errorlevel 1 goto fail
xmsmake > d:\dswap.log
if errorlevel 1 goto fail
cd ..\grabbers\vga\vgacolor
xmsmake > d:\grab.log
if errorlevel 1 goto fail
cd \win31\core\fonts
nmake fonts.obj > d:\fonts.log
if errorlevel 1 goto fail
cd system\vga
nmake > d:\vgasys.log
if errorlevel 1 goto fail
cd ..\..\fixed\vga
nmake vgafix.fon vgaoem.fon > d:\vgafix.log
if errorlevel 1 goto fail

:done
echo ok > d:\done.txt
:fail
exit
