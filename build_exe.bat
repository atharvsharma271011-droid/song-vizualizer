@echo off
echo ============================================
echo   Building WeyvDesktop.exe (Windows x64)
echo ============================================
python -m pip install --upgrade pip pywebview pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "WeyvDesktop" --add-data "index.html;." weyv_desktop.py
echo.
echo Done! Your standalone executable is at: dist\WeyvDesktop.exe
pause
