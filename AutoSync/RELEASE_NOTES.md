AutoSync v1.4.4 can update itself, matches the bit depth of your source audio, and fixes exports that failed in Preview & Edit.

> **Updated build:** this replaces the first v1.4.4 download, published on 1 January 2027 at about 09:40 UTC. If you have that one, download it again to get everything below.

## Download

1. Download **AutoSync-v1.4.4-Windows-Portable.zip** under **Assets** below.
2. Extract it to a folder you can write to.
3. Open **AutoSync.exe**.

You need Windows 10 or 11 (64-bit). Python and FFmpeg are included. New here? Follow [Your first sync](https://github.com/EVA0111/AutoSync/blob/main/docs/Getting-Started.md).

## New: the right bit depth by default

The synced FLAC used to be 24-bit unless you changed a setting, which made it larger than needed for 16-bit sources. AutoSync now matches the source:

| Source audio | Synced FLAC |
| --- | --- |
| 16-bit | 16-bit |
| 24-bit | 24-bit |
| Compressed, such as AAC, AC3 or DTS | 24-bit |

This also applies to batches, Preview & Edit exports and the command line.

To choose 16-bit or 24-bit yourself, turn on **Enable advanced audio settings** in **Settings**, then set **Synced audio bit depth** under **Advanced settings** in the **Audio** tab. For compressed sources, 16-bit can make the file much smaller.

Thanks to [djpain](https://github.com/djpain) for raising this and for the original 16-bit prototype.

## Also new

- **Updates from inside the app.** AutoSync tells you when there's a new version and installs it if you say yes. You can also check in **Settings → Updates**, or turn the automatic check off there.
- **WAV export.** With advanced audio settings on, set **Synced audio format** to **WAV**. It holds the same audio as the FLAC, for programs that have trouble with FLAC.
- **A link to the guide.** It's always in the top bar, and AutoSync points to it the first time you open the app.

## Fixed

- **Accents and special characters.** Exporting from Preview & Edit no longer fails when a file or folder name has accents or other special characters.
- **Deep folders.** Exports to long folder paths work, and new saves are suggested next to the last one instead of inside it.
- **Another try after a failed export.** Click **Save As…** to choose a different folder. Before, you had to start over.
- **Source audio that ends early.** If a clip you edited runs past the end of the source audio, the rest is now silent instead of stopping the export. The review list flags it, so you can use the target's own audio there instead.
- **Subtitles for restored scenes are saved.** If you restore a censored dub's scenes and add subtitles for them, `<name>.restored_scenes.srt` now appears next to your other files. Before, the app lost it.

## Earlier in v1.4

- **[v1.4.3](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.3):** A 16-bit option for the synced audio.
- **[v1.4.2](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.2):** Preview & Edit opens about 4 times faster and shows its progress.
- **[v1.4.1](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.1):** Preview & Edit fits smaller windows and always shows the right pictures. This release replaced v1.4.0.
- **v1.4.0:** Smooth joins without dips in the sound, analysis more than twice as fast, the **Recreate** option for censored dubs, video tracks and a media pool in Preview & Edit, and 10 more languages.

[All releases](https://github.com/EVA0111/AutoSync/releases) · [Guides](https://github.com/EVA0111/AutoSync/blob/main/docs/Home.md) · [Report a problem](https://github.com/EVA0111/AutoSync/issues)
