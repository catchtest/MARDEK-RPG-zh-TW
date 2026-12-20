@echo off
setlocal EnableExtensions DisableDelayedExpansion
chcp 65001 >nul
cd /d "%~dp0" || exit /b 1
set "download=https://www.python.org/downloads/windows/"
rem Never let a Python launcher install a runtime during detection.
set "PYTHON_MANAGER_AUTOMATIC_INSTALL=false"
set "PYLAUNCHER_ALLOW_INSTALL="
set "PYLAUNCHER_ALWAYS_INSTALL="

call :findPython
if not errorlevel 1 goto play

echo.
echo MARDEK RPG 需要 Python 3 才能在這台電腦上啟動遊戲。
echo 目前找不到可用的 Python。安裝時需要網路，之後可離線遊玩。
echo.
for %%W in (winget.exe) do set "winget=%%~$PATH:W"
if not defined winget (
    echo 這台電腦找不到 WinGet，請依照下方說明手動安裝。
    goto manual
)
echo [1] 使用 WinGet 為目前的使用者安裝 Python 3.14，完成後自動啟動遊戲
echo [2] 開啟 Python 官方下載頁，查看手動安裝步驟
echo [Q] 離開，不安裝
"%SystemRoot%\System32\choice.exe" /c 12Q /n /m "請按 1、2 或 Q。"
if errorlevel 3 exit /b 0
if errorlevel 2 goto download
if not errorlevel 1 exit /b 0

echo 正在安裝 Python 3.14，請依照畫面提示操作……
"%winget%" install --id Python.Python.3.14 --exact --source winget --scope user --no-upgrade
call :findPython
if not errorlevel 1 goto play
echo.
echo 仍找不到可用的 Python。若剛安裝完成，請先關閉此視窗，再按兩下「開始遊戲.cmd」。
goto manual

:manual
echo.
echo %download%
"%SystemRoot%\System32\choice.exe" /c YN /n /m "要開啟官方下載頁嗎？[Y] 開啟  [N] 只看步驟"
if errorlevel 2 goto steps
if not errorlevel 1 exit /b 0

:download
start "" "%download%"
:steps
echo.
echo 手動安裝步驟
echo 1. 前往 %download%
echo 2. 找到 Python 3.14.x，選擇符合電腦的 Windows installer，一般電腦可選 64-bit。
echo 3. 執行安裝程式，勾選 Add python.exe to PATH，再按 Install Now。
echo 4. 安裝完成後關閉此視窗，再按兩下「開始遊戲.cmd」。
echo.
echo 按任意鍵關閉視窗。
pause >nul
exit /b 0

:findPython
set "args="
set "probe=from http.server import ThreadingHTTPServer; import pathlib, webbrowser"
rem Skip the Windows Store shortcuts that open a store page instead of running Python.
for /f "delims=" %%P in ('%SystemRoot%\System32\where.exe $PATH:python.exe $PATH:python3.exe 2^>nul') do (
    if /i not "%%~dpP"=="%LocalAppData%\Microsoft\WindowsApps\" (
        "%%P" -I -c "%probe%" >nul 2>&1
        if not errorlevel 1 (
            set "python=%%P"
            exit /b 0
        )
    )
)
for %%P in (py.exe) do set "python=%%~$PATH:P"
if defined python (
    "%python%" -3 -I -c "%probe%" >nul 2>&1
    if not errorlevel 1 (
        set "args=-3"
        exit /b 0
    )
)
rem The current window may still have the PATH from before installation.
for /d %%D in ("%LocalAppData%\Programs\Python\Python3*" "%LocalAppData%\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3*") do (
    if exist "%%D\python.exe" (
        "%%D\python.exe" -I -c "%probe%" >nul 2>&1
        if not errorlevel 1 (
            set "python=%%D\python.exe"
            exit /b 0
        )
    )
)
exit /b 1

:play
"%python%" %args% -I serve.py
if not errorlevel 1 exit /b 0
echo 遊戲啟動失敗，請查看上方的錯誤訊息。
echo 按任意鍵關閉視窗。
pause >nul
exit /b 1
