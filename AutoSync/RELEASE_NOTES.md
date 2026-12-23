AutoSync v1.4.3 adds a 16-bit option for the synced audio, so files can be much smaller.

## Download

1. Download **AutoSync-v1.4.3-Windows-Portable.zip** under **Assets** below.
2. Extract it to a folder you can write to.
3. Open **AutoSync.exe**.

You need Windows 10 or 11 (64-bit). Python and FFmpeg are included. New here? Follow [Your first sync](https://github.com/EVA0111/AutoSync/blob/main/docs/Getting-Started.md).

## New: 16-bit audio

The synced FLAC was always 24-bit, which is more than a 16-bit or compressed source needs. You can now choose 16-bit:

1. In **Settings**, turn on **Enable advanced audio settings**.
2. In the **Audio** tab, open **Advanced settings** and set **Synced audio bit depth** to **16**.

- **Smaller files.** In a test with synthetic audio, files were about 41% smaller when the speed had been corrected or the source was lossy. A 16-bit source that needed no changes stayed the same size.
- **Clean sound.** Untouched audio from a 16-bit source stays identical, sample for sample.
- **Works everywhere,** including batches and Preview & Edit exports. On the command line, use `--bit-depth 16`.

24-bit is still the default, so nothing changes unless you switch.

Thanks to [djpain](https://github.com/djpain) for the prototype.

## Known issue

If you restore a censored dub's scenes and add subtitles for them, the app doesn't save `restored_scenes.srt` to the output folder. The video and audio aren't affected.

## Earlier in v1.4

- **[v1.4.2](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.2):** Preview & Edit opens about 4 times faster and shows its progress.
- **[v1.4.1](https://github.com/EVA0111/AutoSync/releases/tag/v1.4.1):** Preview & Edit fits smaller windows and always shows the right pictures. This release replaced v1.4.0.
- **v1.4.0:** Smooth joins without dips in the sound, analysis more than twice as fast, the **Recreate** option for censored dubs, video tracks and a media pool in Preview & Edit, and 10 more languages.

[All releases](https://github.com/EVA0111/AutoSync/releases) · [Guides](https://github.com/EVA0111/AutoSync/blob/main/docs/Home.md) · [Report a problem](https://github.com/EVA0111/AutoSync/issues)
