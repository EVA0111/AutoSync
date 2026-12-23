# AutoSync

**Put the audio from one release of a video onto the picture of another, even when the two are edited differently.**

[![Latest release](https://img.shields.io/github/v/release/EVA0111/AutoSync?label=download)](https://github.com/EVA0111/AutoSync/releases/latest)
[![Tests](https://github.com/EVA0111/AutoSync/actions/workflows/core-regressions.yml/badge.svg?branch=main)](https://github.com/EVA0111/AutoSync/actions/workflows/core-regressions.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

![The AutoSync main window: three DVD episodes paired with three Blu-ray episodes](docs/images/main-window.webp)

You have an old DVD with the dub you like, and a Blu-ray with the picture you want. The two don't line up: the speed is different, scenes are missing, the opening has changed. AutoSync compares the pictures, works out what was cut, added or sped up, and writes a new audio track that fits the Blu-ray.

**[Download for Windows](https://github.com/EVA0111/AutoSync/releases/latest)** · [Your first sync](docs/Getting-Started.md) · [Wiki](docs/Home.md) · [Release notes](AutoSync/RELEASE_NOTES.md)

## What it does

- **Follows the picture.** The audio is matched to what is on screen, not to the other soundtrack. Typical error is 9–17 ms ([how this was measured](docs/How-Syncing-Works.md#how-accurate-is-it)).
- **Handles different edits.** Cuts, added footage, reordered shots, other openings and endings, and speed changes such as 24 to 25 fps.
- **Repairs censored dubs.** Lists the scenes a dub removed, and lets you restore or cut each one.
- **Works on whole seasons.** Drop in two folders and AutoSync pairs the episodes by number.
- **Syncs subtitles too,** using another subtitle, the video, the audio or speech recognition.
- **Shows its work.** Joins it is unsure about are flagged, and you can check and fix them in the built-in editor.

Your original files are never changed. The app is available in 11 languages.

## Get started

1. [Download the latest release](https://github.com/EVA0111/AutoSync/releases/latest) (Windows 10 or 11, 64-bit) and extract the ZIP.
2. Open **AutoSync.exe**. Python and FFmpeg are included.
3. Add the video with the **audio** you want under **Source**, and the video with the **picture** you want under **Target**.
4. Choose the audio track on each row, then click **Start selected jobs**.

The result is saved in **AutoSync Outputs** next to the target video. The [step-by-step guide](docs/Getting-Started.md) covers each step in detail.

## Check and fix the result

![Preview & Edit: source and target pictures side by side above a timeline with a removed scene and an added scene](docs/images/preview-and-edit.webp)

**Preview & Edit** shows both pictures side by side and lists every join. Play across a join, compare it with the target's own audio, and move the audio by a frame or by 10 ms if it needs it. [Read the guide](docs/Preview-and-Edit.md).

## Limits

- Very dark or frozen shots give the picture matching little to work with, so check the points AutoSync flags there.
- If the target's picture and sound are already out of sync with each other, AutoSync can't repair that.
- Audio files without video use an older, less accurate method.

More in [How syncing works](docs/How-Syncing-Works.md#where-it-can-go-wrong).

## Help

Start with [Troubleshooting](docs/Troubleshooting.md). If that doesn't solve it, [open an issue](https://github.com/EVA0111/AutoSync/issues).

## For developers

The app is Electron, and the sync engine is Python with NumPy, SciPy and FFmpeg.

| Path | Contents |
| --- | --- |
| `AutoSync/*.py` | Sync engine and its tests. `picture_timeline.py` is the main matcher. |
| `AutoSync/desktop/` | Electron app, editor and their tests |
| `AutoSync/sushi/` | Bundled Sushi subtitle support |
| `build/windows/` | Builds the portable app ([instructions](build/windows/README.md)) |

Run the tests with Python 3.12, Node.js 22 and a recent FFmpeg on your `PATH`:

```sh
cd AutoSync
pip install -r requirements.txt
python -m unittest discover -s . -p "test_*.py"
npm run test:editor
```

The engine also runs from the [command line](docs/Settings.md#command-line).

## License

[MIT](LICENSE). Made by [EVA0111](https://github.com/EVA0111). Subtitle matching can use [Sushi](AutoSync/sushi/), which is bundled with its own notices.
