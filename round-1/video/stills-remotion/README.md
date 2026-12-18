# Storyboard stills (Remotion)

**v3 (current):** adds `src/sketch.tsx` (pencil shot sketches for filmed scenes, `n01a`–`n11`); tiled by `tile_v3.py` into `../honeypot-storyboard-stills-v3.jpg` (scene 10 has no Remotion still: put any 1920x1080 placeholder at `out/n10.png`). **v2 (realistic style):** `src/real.tsx` + `src/scenes2.tsx`, stills `r01`–`r09`, tiled by `tile_v2.py` into `../honeypot-storyboard-stills-v2.jpg`. Follows `../video-look-notes.md`: plain browser and terminal windows, light mode, one red accent, filmed-shot placeholders. v1 (`scenes.tsx`, `s01`–`s09`) was the neon look and is kept only for comparison.

One `<Still>` per storyboard scene (`src/scenes.tsx`), 1920x1080. Output: `../honeypot-storyboard-stills.jpg`.

```bash
npm install
npx remotion still src/index.ts s01 out/s01.png   # repeat for s02 ... s09
python3 tile.py ../honeypot-storyboard-stills.jpg  # run from this folder; reads out/*.png
```
In a cloud container add `--browser-executable=<path to chrome-headless-shell>`.

Remotion's free license covers teams of up to 3 people. We are 4, so check the license before using it for the final video.

## Full video draft (Dec 18): `Round1` composition
A 3:26 cut of storyboard v2 with a draft voice, captions and sound effects. Output: `honeypot-round1-video-draft.mp4` (project files, not in git).
1. Images: `public/img/` = Blender renders without text (`../previs-blender/bare.py`) + the mockup stills from `out/`.
2. Voice: `cd video && python voice.py` (Kokoro, same model as Isaac's demo-kit, voice `am_michael`). Writes `public/voice/*.wav` and word timings.
3. Sound effects: `python video/sfx.py` (made in code, nothing downloaded).
4. Render: `npx remotion render src/index.ts Round1 out.mp4`.

**The AI voice is a timing draft.** The guidebook says video content must be made by the team. To swap in real voices, record each line in `video/script.json` as `public/voice/<id>.wav`, then update the durations in `src/video/voice.json` (captions use those word times).

### v2 (Dec 18)
- Scene 6 = the mockup walkthrough re-recorded clean (no DRAFT box, no burned captions): run `round-1/mockup/video/record-walkthrough.js` from the mockup branch, then concat the frames to `public/clips/scene6-clean.mp4`. Voice lines `w1`–`w9` sit on its timing.
- New effects: walking camera (1b), fast zoom + glitch into the screen (2), whiteboard written in sync with the narration (5), phone buzz + floating notification (7).
- Hospital name is **I-Spark Medical Center** with a "fictional hospital" tag.
- Preview stills: `round-1/video/honeypot-video-v2-stills.jpg`. Full video not rendered yet (waiting for Isaac's go).

### Full render v2 (Dec 18)
- Narrator: Kokoro `af_heart` (Isaac didn't like `am_michael`). Still a timing draft: the team re-records.
- Effects now follow word times (`wt()` in Round1.tsx), so a new voice re-syncs on its own.
- Output: `honeypot-round1-final-draft.mp4` in project files (3:44, 1920×1080), and on Isaac's Mac in `~/Claude/video/honeypot-round1/`.
