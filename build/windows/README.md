# Build the Windows app

You only need this to build AutoSync yourself. To use it, [download the latest release](https://github.com/EVA0111/AutoSync/releases/latest).

You need Windows 10 or 11 (64-bit) and an internet connection.

1. Download or clone this repository.
2. Double-click `build\windows\build-portable.cmd`.
3. Find the ZIP in `dist`. Extract it and open `AutoSync.exe`.

The script needs Node.js 22 or newer and Python 3.12. If one is missing, it installs it with winget, or tells you what to install. It then runs all the tests and bundles Electron, Python, NumPy, SciPy and FFmpeg, so the finished app needs nothing else. It also compiles `AutoSync updater.exe` from `updater.cs`, which installs updates, and tests it.

It never replaces an earlier build. Move the old one first, or choose another folder:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File build\windows\build-portable.ps1 -OutputDirectory "D:\Builds"
```

The optional subtitle AI isn't included. Users install it from **Settings → Engine**.

## Publishing a release

GitHub Actions uses the same script. To publish, open **Actions → Build AutoSync from source (Windows x64) → Run workflow** on `main` and tick **publish**. A version that is already released is skipped, so change the version number first.
