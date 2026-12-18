# Denoise Blender renders, add a phone-camera look and storyboard overlays.
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
RED = (215, 0, 21)


def load(name):
    im = cv2.imread(f"out/{name}.png")
    h = 13 if name == "hallway" else 5
    im = cv2.fastNlMeansDenoisingColored(im, None, h, h, 7, 21)
    im = cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_CUBIC)
    return Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))


def phone_look(im, tilt=0.0, seed=0):
    if tilt:
        im = im.rotate(tilt, resample=Image.BICUBIC, expand=False).crop((40, 24, 1880, 1056)).resize((1920, 1080))
    a = np.asarray(im).astype(np.int16)
    rng = np.random.default_rng(seed)
    a = a + rng.normal(0, 4, a.shape[:2])[..., None].astype(np.int16)
    yy, xx = np.mgrid[0:1080, 0:1920]
    v = 1 - 0.28 * (((xx - 960) / 960) ** 2 + ((yy - 540) / 540) ** 2)
    a = (a * v[..., None]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(a)


def tag(d, text="Previs render (Blender) · team films the real shot"):
    f = ImageFont.truetype(F % "Medium", 22)
    w = d.textlength(text, font=f)
    d.rounded_rectangle((1920 - w - 50, 1080 - 56, 1920 - 26, 1080 - 22), 6, fill=(0, 0, 0, 150))
    d.text((1920 - w - 38, 1080 - 52), text, font=f, fill="white")


def termbox(d, x, y, lines, red=False):
    f = ImageFont.truetype(MONO, 26)
    w = max(d.textlength(l, font=f) for l in lines) + 36
    h = 20 + 36 * len(lines)
    d.rounded_rectangle((x, y, x + w, y + h), 8, fill=(20, 20, 20, 215))
    for i, l in enumerate(lines):
        d.text((x + 18, y + 12 + i * 36), l, font=f, fill=(255, 105, 97) if red or l.startswith("agent") else (220, 220, 220))


def corner(d, text, color="white"):
    d.text((60, 46), text, font=ImageFont.truetype(MONO, 52), fill=color)


def drama(d):
    d.text((1560, 52), "Dramatization", font=ImageFont.truetype(F % "Medium", 30), fill=(255, 255, 255))


def lower(d, text):
    f = ImageFont.truetype(F % "Medium", 32)
    w = d.textlength(text, font=f)
    d.rectangle((60, 900, 60 + w + 50, 970), fill=(255, 255, 255, 235))
    d.rectangle((60, 900, 70, 970), fill=RED)
    d.text((90, 916), text, font=f, fill=(20, 20, 20))


def job(name, out, fn, tilt=0.0):
    im = phone_look(load(name), tilt, hash(name) % 100).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    fn(d); tag(d)
    Image.alpha_composite(im, ov).convert("RGB").save(f"out/{out}.png")


which = sys.argv[1:]
J = {
    "v01a": ("exterior_night", lambda d: (corner(d, "3:12 AM"), drama(d)), 0),
    "v01b": ("hallway", lambda d: (corner(d, "3:12 AM"), drama(d),
              termbox(d, 120, 560, ["GET /imaging/worklist  200"]),
              termbox(d, 1180, 470, ["GET /api/orders  200"]),
              termbox(d, 640, 760, ["GET /api/patients  200", "agent> found patient records"])), -1.2),
    "v02": ("nurse", lambda d: (drama(d), lower(d, "Brockton Hospital, MA, Apr 2026: ambulances diverted, chemo canceled")), 0.6),
    "v05": ("wb_idea", lambda d: None, 0),
    "v07": ("itdesk", lambda d: corner(d, "7:02 AM"), 0.8),
    "v08": ("wb_deploy", lambda d: None, 0),
    "v11a": ("exterior_dawn", lambda d: None, 0),
    "v11b": ("team", lambda d: d.text((640, 60), "“We're [team name]…”", font=ImageFont.truetype(F % "Medium", 48), fill="white"), 0),
}
for k in which or J:
    n, fn, t = J[k]
    job(n, k, fn, t)
    print("ok", k)
