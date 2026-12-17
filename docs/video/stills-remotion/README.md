# Storyboard stills (Remotion)

One `<Still>` per storyboard scene (`src/scenes.tsx`), 1920x1080. Output: `../honeypot-storyboard-stills.jpg`.

```bash
npm install
npx remotion still src/index.ts s01 out/s01.png   # repeat for s02 ... s09
python3 tile.py ../honeypot-storyboard-stills.jpg  # run from this folder; reads out/*.png
```
In a cloud container add `--browser-executable=<path to chrome-headless-shell>`.

Remotion's free license covers teams of up to 3 people. We are 4, so check the license before using it for the final video.
