/* Win16 desktop launcher. Capture=1 records the guest screen and exits. */
#include <windows.h>

static struct {
    BITMAPINFOHEADER header;
    RGBQUAD colors[16];
} info;
static BITMAPFILEHEADER file;
static BYTE pixels[320 * 16];

static BOOL capture(void)
{
    HDC screen = GetDC(NULL);
    HDC mem = CreateCompatibleDC(screen);
    HBITMAP image = CreateCompatibleBitmap(screen, 640, 480);
    HBITMAP previous = SelectObject(mem, image);
    HFILE out;
    UINT y;
    BOOL ok = BitBlt(mem, 0, 0, 640, 480, screen, 0, 0, SRCCOPY);
    SelectObject(mem, previous);
    file.bfType = 0x4d42;
    file.bfOffBits = sizeof(file) + sizeof(info);
    file.bfSize = file.bfOffBits + 320L * 480;
    info.header.biSize = sizeof(info.header);
    info.header.biWidth = 640;
    info.header.biHeight = 480;
    info.header.biPlanes = 1;
    info.header.biBitCount = 4;
    out = _lcreat("C:\\DESKTOP.BMP", 0);
    if (out == HFILE_ERROR) ok = FALSE;
    /* Read 16 rows at a time to keep the buffer within a Win16 data segment. */
    for (y = 0; ok && y < 480; y += 16) {
        if (GetDIBits(screen, image, y, 16, pixels, (LPBITMAPINFO)&info, DIB_RGB_COLORS) != 16) {
            ok = FALSE;
            break;
        }
        if (!y) {
            if (_lwrite(out, &file, sizeof(file)) != sizeof(file) ||
                _lwrite(out, &info, sizeof(info)) != sizeof(info)) {
                ok = FALSE;
                break;
            }
        }
        ok = _lwrite(out, pixels, sizeof(pixels)) == sizeof(pixels);
    }
    if (out != HFILE_ERROR) _lclose(out);
    DeleteObject(image);
    DeleteDC(mem);
    ReleaseDC(NULL, screen);
    return ok;
}

static void wait_for_paint(DWORD ms)
{
    DWORD start = GetTickCount();
    do {
        Yield();
    } while (GetTickCount() - start < ms);
}

static BOOL arrange(LPSTR className, int x, int y, int width, int height)
{
    HWND window = FindWindow(className, NULL);
    if (!window) return FALSE;
    ShowWindow(window, SW_RESTORE);
    SetWindowPos(window, HWND_TOP, x, y, width, height, SWP_SHOWWINDOW | (width ? 0 : SWP_NOSIZE));
    return IsWindowVisible(window);
}

/* MSCMOUSE.DRV reports a three-button fallback even on an empty port.
   Inquire (ordinal 1) returns the Win 3.1 MOUSEINFO fields from core/user/USER.H. */
static BOOL test_mouse(void)
{
    typedef void (FAR PASCAL *Inquire)(LPVOID);
    static struct {
        BYTE present, relative;
        int buttons, rate, xThreshold, yThreshold, xResolution, yResolution, port;
    } mouse;
    HMODULE driver = GetModuleHandle("MOUSE");
    Inquire inquire;
    if (!driver) return FALSE;
    inquire = (Inquire)GetProcAddress(driver, MAKEINTRESOURCE(1));
    if (!inquire) return FALSE;
    inquire(&mouse);
    return mouse.present && mouse.buttons == 2 && mouse.port == 1;
}

/* Button and display IDs from apps/calc/SCICALC.H. */
static BOOL test_calculator(void)
{
    enum { Clear = 81, Point = 85, Divide = 90, Multiply = 91, Add = 92,
           Root = 103, Equals = 111, Display = 414 };
    static BYTE keys[][10] = {
        {'1','2',Add,'3','0',Equals}, {'0',Point,'1',Add,'0',Point,'2',Equals},
        {'8',Multiply,'9',Equals}, {'8','1',Root}, {'1',Divide,'8',Equals},
        {'1',Divide,'0',Equals}, {'7',Divide,'2',Equals}
    };
    HWND calc = FindWindow("SciCalc", NULL);
    HFILE log;
    char text[96];
    UINT i, j, length;
    BOOL ok = TRUE;
    if (!calc) return FALSE;
    log = _lcreat("C:\\CALC.TXT", 0);
    if (log == HFILE_ERROR) return FALSE;
    for (i = 0; i < sizeof(keys)/sizeof(keys[0]); ++i) {
        SendMessage(calc, WM_COMMAND, Clear, 0L);
        for (j = 0; keys[i][j]; ++j)
            SendMessage(calc, WM_COMMAND, keys[i][j], 0L);
        length = GetDlgItemText(calc, Display, text, sizeof(text));
        ok &= length && _lwrite(log, text, length) == length;
        ok &= _lwrite(log, "\r\n", 2) == 2;
    }
    _lclose(log);
    return ok;
}

int PASCAL WinMain(HINSTANCE instance, HINSTANCE prev, LPSTR cmd, int show)
{
    HFILE result;
    BOOL ok, test = GetProfileInt("BootTest", "Capture", 0);
    WinExec("WINFILE.EXE", SW_SHOWNORMAL);
    WinExec("NOTEPAD.EXE WELCOME.TXT", SW_SHOWNORMAL);
    WinExec("CLOCK.EXE", SW_SHOWNORMAL);
    WinExec("CALC.EXE", SW_SHOWNORMAL);
    wait_for_paint(2000L);
    ok = arrange("Progman", 6, 6, 534, 327);
    ok &= arrange("WFS_Frame", 24, 53, 530, 367);
    ok &= arrange("Notepad", 22, 296, 340, 160);
    ok &= arrange("Clock", 456, 16, 164, 164);
    ok &= arrange("SciCalc", 369, 197, 0, 0);
    if (test) {
        ok &= test_mouse();
        ok &= test_calculator();
    }
    wait_for_paint(800L);
    if (test) {
        if (capture() && ok) {
            result = _lcreat("C:\\PASSED.TXT", 0);
            _lwrite(result, "PASS", 4);
            _lclose(result);
        }
        ExitWindows(0, 0);
    }
    return 0;
}
