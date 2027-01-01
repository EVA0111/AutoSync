# Your first sync

You need a 64-bit Windows 10 or 11 computer, two releases of the same video, and some free disk space.

## 1. Install AutoSync

1. Open the [latest release](https://github.com/EVA0111/AutoSync/releases/latest).
2. Under **Assets**, download the file ending in **Windows-Portable.zip**, not the "Source code" ZIP.
3. Right-click it, choose **Extract All…**, and pick a folder you can write to, such as Documents.
4. Open the extracted folder and double-click **AutoSync.exe**.

Python and FFmpeg are included, and AutoSync tells you when there's [a new version](Settings.md#updates).

## 2. Add your videos

![The main window with Source and Target lists, output choices and the Start button](images/main-window.webp)

In the **Audio** tab:

1. Under **Source**, click **Add files** and choose the video with the **audio** you want.
2. Under **Target**, click **Add files** and choose the video with the **picture** you want.

You can also drag files into the lists.

**For a whole season,** use **Add folder** on both sides. Row 1 is paired with row 1, row 2 with row 2, and so on. **Match episode numbers** lines the rows up by the numbers in their names. Check the pairs before you start, and use **Reorder rows** to fix any that are wrong.

## 3. Choose the audio tracks

Each row has a track menu, for example *Track 2 · jpn*.

- **Source:** the track you want in the result. It isn't always track 1.
- **Target:** the target's own soundtrack. AutoSync uses it for comparison, and for scenes the source doesn't have.

## 4. Choose the output

Pick **Full target audio** for your first try. The [wiki home page](Home.md#which-output-should-i-choose) compares the three choices.

Leave **Censored or edited dub** set to **Off**, unless your source is [a dub with scenes removed](Censored-and-Edited-Dubs.md).

Under **Save to**, leave the folder blank to use **AutoSync Outputs** next to the target video. Existing files are never overwritten.

## 5. Start

When the bottom bar says **Ready to sync the selected jobs**, click **Start selected jobs**. If something is missing, the bar tells you what, and **Show me** takes you to it.

When it finishes, the **Jobs** tab shows each result as **Finished**, **Needs review** or **Failed**. Click **Open output** to see the files:

| File | What it is |
| --- | --- |
| `….synced.flac` | The synced audio (`….synced.wav` if you [chose WAV](Settings.md#wav-instead-of-flac)) |
| `….synced.mkv` | The full target video with your audio (**Keep opening & ending**) |
| `….main.mkv` | The episode without opening and ending (**Main episode only**) |
| `….edited.mkv` | The video with scenes cut, if you chose to cut any |
| `….trimmed.mkv` | The target cut to the range you marked, if you marked one |
| `….alignment.json` | The timing plan. Open it later in **Preview & Edit**. |

## 6. Listen before you use it

Play a bit near the start, the middle and the end. If the job says **Needs review**, select the pair, click **Preview & Edit** and [check the flagged points](Preview-and-Edit.md).

## 7. Add the audio to your video

**Full target audio** gives you an audio file, not a video. Add it to the target with a tool such as MKVToolNix. The delay is normally 0 ms. If your file needs a different one, the activity log in the **Jobs** tab says so.

If AutoSync also exported a video, use the FLAC from that same job with it. It may not fit the original target.

## Using only part of a video

The play icon on a file row opens a preview where you can mark a start and end, for example to skip a recap. Your original file isn't changed.

[← Wiki home](Home.md)
