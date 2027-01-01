# Troubleshooting

## Starting a job

**Start selected jobs is greyed out.**
Read the message in the bottom bar and click **Show me**. Usually a list is empty, or the two lists have different numbers of files.

**The app says the engine isn't ready.**
Open **Settings → Engine** and click **Check / set up engine**.

**Episodes are paired wrongly.**
Click **Match episode numbers**, or fix the order under **Reorder rows**.

**An update doesn't install.**
The old version is put back, so you can keep working. Make sure AutoSync is in a folder you can write to, such as Documents, and that no other AutoSync window is open. You can always [download the new version](https://github.com/EVA0111/AutoSync/releases/latest) yourself.

**The disk fills up.**
Choose a drive with more space in **Settings → Folders → Temporary work folder**.

## The result

**I can't find the files.**
Open the **Jobs** tab and click **Open output**. Unless you chose a folder, they're in **AutoSync Outputs** next to the target video.

**I got an audio file but no video.**
That's what **Full target audio** makes. [Add the audio to your video](Getting-Started.md#7-add-the-audio-to-your-video), or choose **Keep opening & ending** to get a video.

**It's in the wrong language.**
Check the track menu on the source row. The track you want isn't always track 1.

**The job says Needs review.**
The files were made, but AutoSync wants you to check some points. Open [Preview & Edit](Preview-and-Edit.md) and go through them.

**The opening or ending is cut in the wrong place.**
Try **Keep opening & ending**, or [set the boundaries yourself](Settings.md#setting-the-episode-boundaries-yourself).

**A restored scene is too quiet or too loud.**
Select the clip in Preview & Edit and change its **Gain**.

**The files are too large.**
Switch to [16-bit audio](Settings.md#smaller-files-with-16-bit-audio).

## Error messages

**"Unverified backwards source-audio joins"**
A join would play some audio twice, so AutoSync stopped. Open the pair in Preview & Edit, go to that point and correct the clip's timing.

**"Source-only cut positions are unresolved"**
AutoSync knows something was cut but not exactly where. Find the point in Preview & Edit and place the join by ear.

**"Decoded audio ends too early … no padding was added"**
Older versions stop an export with this message when a clip runs past the end of the source audio, for example because the dub stops before the credits do. Select that clip, move the playhead to where the source stops and click **Trim end**, so the target's own audio plays from there. The [latest version](https://github.com/EVA0111/AutoSync/releases/latest) exports the clip and leaves the rest silent.

**An export from Preview & Edit fails when the folder or file names have accents.**
Download the [latest version](https://github.com/EVA0111/AutoSync/releases/latest). If you have v1.4.4 from 1 January 2027, download it again, because the first build had this problem.

## In Preview & Edit

**The target's audio is quieter than the dub.**
Select that clip, raise its **Gain** and click **Apply volume**. This is common when the target is 5.1 and the dub is stereo.

**The video doesn't play at first.**
Some formats can't be played directly. AutoSync makes a preview copy in the background, so give it a moment.

## Still stuck?

[Open an issue](https://github.com/EVA0111/AutoSync/issues). Say which AutoSync version you use and what you expected, and paste the activity log from the **Jobs** tab. If you can, turn on **Save reports and timing plans** in Settings, run the job again and attach its `report.txt`. The log and report include file names and folder paths, so remove anything private first.

[← Wiki home](Home.md)
