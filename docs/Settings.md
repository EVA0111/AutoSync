# Settings and command line

Most people never need these. Open **Settings** at the top right to turn features on.

## Features

| Setting | What it adds |
| --- | --- |
| **Save reports and timing plans** | A folder per job with `report.txt` and the detailed results, in **AutoSync Reports** next to the app unless you choose another folder |
| **Enable advanced audio settings** | The **Advanced** card in the Audio tab |
| **Enable advanced subtitle settings** | Extra subtitle options, such as matching between languages |
| **Enable CSV job import** | Run a batch from a spreadsheet |
| **Enable saved-plan rendering** | A **Saved plan** tab that exports a timing plan again without a new analysis |
| **Show activity log** | The full log in the **Jobs** tab |

When an advanced setting is off, its options go back to their defaults.

## Smaller files with 16-bit audio

By default, AutoSync matches the source: a 16-bit source gives a 16-bit FLAC, and anything else gives a 24-bit one. (Version 1.4.3 and earlier always write 24-bit unless you change the setting.)

Compressed sources such as AAC, AC3 and DTS count as "anything else". For those, choosing 16-bit yourself can make the file much smaller:

1. Turn on **Enable advanced audio settings**.
2. In the **Audio** tab, open **Advanced settings**.
3. Set **Synced audio bit depth** to **16**.

In a test with synthetic audio, files were about 41% smaller when the speed had been corrected or the source was lossy. A 16-bit source that needed no changes came out the same size, and its samples stayed identical.

The setting also applies to exports from Preview & Edit.

## WAV instead of FLAC

FLAC is lossless, so it holds exactly the same audio as WAV in a smaller file. If another program has trouble with FLAC, turn on **Enable advanced audio settings**, open **Advanced settings** in the **Audio** tab and set **Synced audio format** to **WAV**. Videos that AutoSync exports still use FLAC.

There's no option to re-encode to Dolby or DTS, because that would lose quality.

## Setting the episode boundaries yourself

If **Main episode only** or **Keep opening & ending** finds the wrong start or end, enter **Main start** and **Main end** under **Advanced settings**. Both are in seconds of the target video.

## Updates

AutoSync checks GitHub for a new version when it starts, and asks before it installs anything. To check yourself, click **Check for updates** under **Updates**. To stop the automatic check, turn off **Check for updates when AutoSync starts**.

When you click **Update now**, AutoSync closes. A small window downloads the new version, checks that the file is the published one, installs it and opens AutoSync again. Your settings, reports and optional AI packages stay. If something goes wrong, the old version is put back.

The app folder keeps its original name, so it may still show an older version number. The version at the top of the window is the correct one.

Your version doesn't have **Updates** in Settings? [Download the latest one](https://github.com/EVA0111/AutoSync/releases/latest) once by hand.

## Folders

Large temporary files go in **AutoSync Temp** next to the target video and are removed after each run. To use a drive with more space, set **Settings → Folders → Temporary work folder**.

## Command line

The engine runs without the app. From the source code, with Python 3.12, the packages in `requirements.txt` and FFmpeg installed:

```sh
cd AutoSync
python autosync.py --source dvd.mkv --target bluray.mkv --audio dvd.mkv --reference bluray.mkv --out result
```

| Option | Use |
| --- | --- |
| `--main-only` | Main episode only |
| `--keep-target-op-ed` | Keep the target's opening and ending |
| `--audio-stream 1` | Use the second source audio track (numbering starts at 0) |
| `--bit-depth 16` | Write a 16-bit FLAC. Also `24`, or `auto` (default) to match the source. |
| `--audio-format wav` | Write a WAV instead of a FLAC |
| `--censored-dub restore` | Restore removed scenes. Also `cut` and `recreate`. |
| `--analyze-only` | Write the plan and report without exporting |
| `--render-plan result/plan.json` | Export an existing plan |
| `--batch jobs.csv` | Run many jobs. See [`jobs_example.csv`](https://github.com/EVA0111/AutoSync/blob/main/AutoSync/jobs_example.csv). |

`python autosync.py --help` lists everything.

[← Wiki home](Home.md)
