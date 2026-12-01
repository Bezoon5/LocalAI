@echo off
setlocal
cd /d "%~dp0"
py -3.12 -m venv .venv
if errorlevel 1 (
 echo Python 3.12 is required. Install it from python.org.
 pause
 exit /b 1
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller pytest
if errorlevel 1 goto fail
python -m pytest -q
if errorlevel 1 goto fail
pyinstaller --noconfirm --clean --onefile --windowed --name LocalAIWorkbench --collect-all pypdf --collect-all docx --collect-all openpyxl app.py
if errorlevel 1 goto fail
echo.
echo EXE built: dist\LocalAIWorkbench.exe
echo To create installer, open installer.iss with Inno Setup and click Compile.
pause
exit /b 0
:fail
echo Build or tests failed. Review the error output above.
pause
exit /b 1
