# Weyv Desktop (.exe Builder)

## Why YouTube Links Now Work Properly
YouTube's embedded player rejects `file://` origins with **Error 153 / Error 150**. `weyv_desktop.py` automatically serves `index.html` over a local `http://127.0.0.1` server with `youtube-nocookie.com` and `strict-origin-when-cross-origin`, fixing YouTube playback.

## Option 1: Build `WeyvDesktop.exe` on Your Windows PC (1 Click)
1. Make sure Python 3.10+ is installed on Windows.
2. Double-click **`build_exe.bat`**.
3. Grab your standalone executable at **`dist\WeyvDesktop.exe`**.

## Option 2: Build `WeyvDesktop.exe` in the Cloud via GitHub Actions
1. Upload this folder to a GitHub repository.
2. Go to **Actions -> Build Windows EXE -> Run workflow**.
3. Download **`WeyvDesktop-Windows-EXE`** from the completed run's artifacts.
