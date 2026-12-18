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
