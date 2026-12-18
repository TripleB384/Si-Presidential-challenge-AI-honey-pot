# Previs renders (Blender 4.0, Cycles)

Rough 3D previews of the shots the team will **film for real**. These are for planning only, not footage for the final video: the guidebook says video content must be made by team members.

Scenes: `exterior_night`, `exterior_dawn`, `hallway`, `nurse`, `itdesk`, `wb_idea`, `wb_deploy`, `team`.

```bash
blender -b --python scenes.py -- hallway out/hallway.png 160   # last arg = samples
python3 post.py v01b    # denoise (OpenCV), phone-camera look, overlays -> out/v01b.png
```
Run from this folder. The Ubuntu Blender build has no OpenImageDenoise, so `post.py` denoises with OpenCV instead. The whiteboard textures in `tex/` come from the Remotion stills r04 and n08.
