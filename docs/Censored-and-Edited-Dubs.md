# Censored and edited dubs

Many older dubs removed scenes, or covered them with a frozen picture or a repeated shot. If you want such a dub on the uncut video, AutoSync can find each change and let you decide what to do with it.

Use the **dub as Source** and the **uncut original as Target**.

## Choose what happens to removed scenes

In the **Audio** tab, open **Censored or edited dub**:

| Choice | Result |
| --- | --- |
| **Off** | For a source with nothing removed |
| **Restore with the original audio** | The scene stays and plays the target's audio, matched in loudness to the dub |
| **Cut from the video** | The scene is cut from the exported video, as in the dub |
| **Recreate the dub's version** | The scene is cut, and the freezes, repeats and replaced shots the dub used are rebuilt from the original's better picture |

## Decide scene by scene

Your choice is only the starting point. In [Preview & Edit](Preview-and-Edit.md), click the **Censorship** filter to list the changes. Select a scene and click **Restore (original audio)** or **Cut from video**. Scenes that will be cut are hatched on the picture track.

## What gets listed

- **Removed scenes:** in the original but not in the dub, with a note if the dub showed something else there.
- **Dub-only footage:** in the dub but not in the original. There's no original picture for it, so its audio isn't used unless you choose **Recreate**.

In one real episode, AutoSync found 6 removed scenes (44 seconds in total) and 11 short dub-only spots.

To keep the list as a file, turn on **Save reports and timing plans** in Settings before you sync. The job's report folder then has `censorship_report.txt`.

## Subtitles for restored scenes

Restored scenes play in the original language. With **Restore**, you can add subtitles of the original version, and AutoSync writes `restored_scenes.srt` with only the lines viewers need.

> **Known issue in v1.4.3:** the app doesn't copy this file to the output folder. For now it's only available from the [command line](Settings.md#command-line), with `--censored-dub restore --restored-subtitles FILE`.

## Limits

- Loudness is adjusted by at most 20 dB. A very quiet original can still sound quieter than the dub.
- Small changes can be missed, so watch the result once before you share it.

[← Wiki home](Home.md)
