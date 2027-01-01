AutoSync v1.4.4 matches the bit depth of your source audio automatically, and saves the subtitles for restored scenes.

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

## Fixed

- **Subtitles for restored scenes are saved.** If you restore a censored dub's scenes and add subtitles for them, `<name>.restored_scenes.srt` now appears next to your other files. Before, the app lost it.

## Earlier in v1.4

- **[v1.4.3](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.3):** A 16-bit option for the synced audio.
- **[v1.4.2](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.2):** Preview & Edit opens about 4 times faster and shows its progress.
- **[v1.4.1](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.1):** Preview & Edit fits smaller windows and always shows the right pictures. This release replaced v1.4.0.
- **v1.4.0:** Smooth joins without dips in the sound, analysis more than twice as fast, the **Recreate** option for censored dubs, video tracks and a media pool in Preview & Edit, and 10 more languages.

[All releases](https://github.com/EVA0111/AutoSync/releases) · [Guides](https://github.com/EVA0111/AutoSync/blob/main/docs/Home.md) · [Report a problem](https://github.com/EVA0111/AutoSync/issues)
