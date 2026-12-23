# How syncing works

## The idea

The source audio belongs to the source **picture**. So for each moment of the target, AutoSync finds the moment in the source that shows the same picture, and plays the source audio from there.

Lining up the two soundtracks instead sounds simpler, but it's less accurate. In real releases, a dub is often 90–250 ms off its own picture, and sometimes more than a second.

## Step by step

1. **Compare the pictures.** AutoSync reads both videos at low resolution, finds the area they share despite black bars or cropping, and works out any speed difference.
2. **Find the path.** It looks for matching source positions every half second, then picks the best route through the whole episode, allowing for cuts and added scenes. Recaps are recognised, so audio isn't played twice.
3. **Place the joins.** Each change becomes a join at an exact frame. If the picture is too still or too dark to tell, the audio decides.
4. **Fill the gaps.** Scenes only the target has play the target's own audio.
5. **Check for risk.** Joins that would repeat audio are refused, and uncertain ones are flagged for you.
6. **Export.** Speed is corrected without changing the pitch, and joins are crossfaded.

For audio files without video, AutoSync uses an older method that compares the soundtracks.

## How accurate is it?

Typical error is **9–17 ms**, less than one frame.

This was measured on v1.4.2 with 9 real episode pairs in all 4 output modes. They cover anime and live action, DVD and Blu-ray, 24 and 25 fps, different openings and censored scenes. A separate tool compared each finished file with the original source, without using anything the engine had calculated.

| Version | Runs passed |
| --- | --- |
| v1.4.2 | 36 of 36 |
| v1.3.0 | 64 of 64 (8 pairs, two matching methods) |
| v1.2.5 | 0 of 56 |

To pass, a run needs at least 95% of measured moments within 100 ms, no stretch of 2 seconds or more that is over 200 ms off, and no repeated audio. Two of the episodes pass with a noted exception, where the target's own picture and sound don't match each other.

The [full report](Sync-Audit-Report.md) has the method and the results for each case.

## Where it can go wrong

- **Very dark or frozen shots:** the picture can't place a join exactly. The audio decides, and the point is flagged.
- **Very short shots with changed timing:** a shot of a couple of seconds that is shifted by a fraction of a second may keep the timing around it.
- **A target that is out of sync with itself:** AutoSync can't fix the target's picture.
- **Audio files without video:** the older method is less accurate.

Always check flagged points in [Preview & Edit](Preview-and-Edit.md).

[← Wiki home](Home.md)
