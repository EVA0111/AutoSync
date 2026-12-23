# Subtitles

AutoSync can retime subtitles made for one release so they fit another. Subtitle jobs can run on their own or together with audio jobs.

![The Subtitles tab](images/subtitles.webp)

## Sync subtitles

1. Open the **Subtitles** tab and turn on **Include subtitle jobs**.
2. Choose a **Timing reference** from the table below.
3. Add the files each column asks for. Every column needs the same number of files, in the same order.
4. Check the pairs and tick **I checked the subtitle pairs and track choices**.
5. Click **Start selected jobs**.

## Which timing reference?

| Timing reference | You need | Good for |
| --- | --- | --- |
| **1 · Another already-synced subtitle** | A subtitle that already fits the target | The simplest choice, if you have one |
| **2 · Source encode → target encode** | Both videos | Subtitles with signs and typesetting, because it follows the picture |
| **3 · Target audio only** | The target's audio | When you have nothing else. Uses speech recognition. |
| **Sushi** | The audio of both releases | ASS and SRT files when both releases share the same soundtrack |
| **Reuse a saved timing map** | A map from an earlier run | Another subtitle for the same episode. One file at a time. |

Speech recognition, and matching subtitles in different languages, need an extra download: **Settings → Engine → Install subtitle AI**. The language option appears when you turn on **Enable advanced subtitle settings**.

## Files you can use

- **Text subtitles:** ASS, SSA, SRT, VTT, SBV, MicroDVD SUB, MPL2, SAMI and simple TTML or DFXP.
- **PGS (SUP):** only with **Source encode → target encode** or a saved timing map.
- **Tracks inside an MKV:** ASS, SRT, VTT and PGS. Fonts attached to ASS tracks are saved too.
- **Not supported:** VobSub and other picture formats. Convert them first; AutoSync has no text recognition.

## If the file says DRAFT

A name ending in `DRAFT-review-required` means AutoSync couldn't place every line with confidence. Lines it couldn't place keep their original time. Check them before you use the file, especially signs during silent scenes.

Positions and styling are kept as they are. They aren't rescaled if the target has a different shape.

[← Wiki home](Home.md)
