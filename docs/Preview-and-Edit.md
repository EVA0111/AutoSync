# Preview & Edit

Preview & Edit shows what AutoSync did and lets you correct it. Your original files are never changed.

To open it, select a pair in the **Audio** tab and click **Preview & Edit**. AutoSync analyses the pair first, or reuses the analysis from the last run.

To open a saved plan (`….alignment.json`), start AutoSync and click **Preview & Edit** with both lists empty.

![Preview & Edit, stopped at a join where the source has a scene the target lacks](images/preview-and-edit.webp)

*Here the source has a 6-second scene that the target lacks, so the audio jumps at 18 seconds. At 36 seconds the target has a scene of its own, so its own audio plays.*

## Check a result

1. Click **Flagged** in the review list. If the list is empty, click **All** to go through every join.
2. Click a point, or press **L** for the next one.
3. Press **P** to play across the join. Press **A** to compare with the target's own audio.
4. If it sounds right, press **R** to tick it off.
5. If it's early or late, move the audio with **−1 fr / +1 fr** or **−10 ms / +10 ms**, then play it again.
6. When you're done, click **Save As…**, then **Export corrected audio**. The button says **Export edited video** if you changed the picture.

## The window

| Part | What it's for |
| --- | --- |
| **Review list** (left) | Every join and flagged point, with the reason. You can filter it, tick points off and add notes. |
| **Pictures** (centre) | Source and target at the same moment. **Overlay**, **Difference** and **Wipe** make small offsets easier to see. |
| **Selected clip** (right) | Exact timing, splitting, trimming, volume and fades for one clip |
| **Timeline** (bottom) | **V1** is the target picture, **A1** the source audio, **A2** the target audio and **MIX** the result |

In **Difference**, matching pictures go dark. Outlines that stay still are only a difference in framing. Outlines that jump when something moves mean the timing is off.

## Edit the audio

Audio edits never move the picture.

- **Move or trim:** with **Select** (V), drag a clip, or drag its edges on **MIX**.
- **Split:** press **S** at the playhead, or click with **Razor** (C).
- **Slip:** with **Slip** (Y), drag to move the sound inside its clip.
- **Use the other audio:** drag a clip from **A1** or **A2** onto **MIX**.

If you cut or trim a range, the target's own audio fills it.

## Edit the picture

- **Remove a section:** mark it with **I** and **O**, then press **Shift+Delete**. Picture and sound after it move up together.
- **Cover a section:** **Fill motion** (M) replaces the range with gentle movement made from the frame at **In**, for example over a frozen shot.
- **Add media:** import video, audio or pictures in the **Media** tab and drag them onto a track.
- **Work on a copy:** duplicate **V1** and edit the copy above it. Upper tracks cover lower ones, and each track can be locked or hidden.

## Keyboard shortcuts

Press **?** in the editor for the full list.

| Key | Action |
| --- | --- |
| **Space** | Play or pause |
| **←** / **→** | One frame (ten with **Shift**) |
| **J** / **L** | Previous or next point |
| **P** | Play across the join |
| **A** | Switch between result and target audio |
| **R** | Mark as checked |
| **,** / **.** | Move audio one frame earlier or later (10 ms with **Alt**) |
| **S** | Split |
| **F** / **Shift+F** | Zoom to the clip, or show everything |
| **Ctrl+Z** / **Ctrl+Y** | Undo or redo |
| **Ctrl+S** | Save As… |

## If the app closes

Edits are kept as you work. Open the same plan again and AutoSync offers to restore them.

[← Wiki home](Home.md)
