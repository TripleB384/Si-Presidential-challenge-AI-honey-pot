# Blender 4.0 previs renders for the honeypot storyboard's filmed scenes.
# Usage: blender -b --python scenes.py -- <scene> <out.png> [samples]
import bpy, sys, math, random
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SCENE, OUT = argv[0], argv[1]
SAMPLES = int(argv[2]) if len(argv) > 2 else 64
TEX = "/home/user/b3d/tex/"
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = False
try:
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.resolution_percentage = 60
sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.view_settings.look = "None"
sc.cycles.max_bounces = 6

world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]


def mat(name, color, rough=0.5, metal=0.0, emit=None, strength=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = strength
    return m


def img_mat(name, path, strength=1.0, rough=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs["Color"], p.inputs["Base Color"])
    if strength > 0:
        nt.links.new(t.outputs["Color"], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = strength
    p.inputs["Roughness"].default_value = rough
    return m


def box(loc, size, m, name="b"):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    if min(size) > 0.03:
        b = o.modifiers.new("bev", "BEVEL"); b.width = min(0.02, min(size) * 0.15); b.segments = 2
    return o


def plane_img(loc, w, h, rot, m):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = (w / 2, h / 2, 1)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    return o


def text(body, loc, rot, size, m, extrude=0.01, align="CENTER"):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object; o.data.body = body; o.data.size = size
    o.data.extrude = extrude; o.data.align_x = align; o.data.align_y = "CENTER"
    o.data.materials.append(m)
    return o


def cam(loc, target, lens=35):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object; c.data.lens = lens
    d = Vector(target) - Vector(loc)
    c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.camera = c
    return c


def area(loc, size, energy, color=(1, 1, 1), rot=(0, 0, 0)):
    bpy.ops.object.light_add(type="AREA", location=loc, rotation=rot)
    l = bpy.context.object; l.data.size = size; l.data.energy = energy; l.data.color = color
    return l


def point(loc, energy, color=(1, 0.85, 0.6), r=0.1):
    bpy.ops.object.light_add(type="POINT", location=loc)
    l = bpy.context.object; l.data.energy = energy; l.data.color = color; l.data.shadow_soft_size = r
    return l


def sun(rot, energy, color):
    bpy.ops.object.light_add(type="SUN", rotation=rot)
    l = bpy.context.object; l.data.energy = energy; l.data.color = color; l.data.angle = math.radians(2)
    return l


def sky(elev, rot, strength):
    nt = world.node_tree
    sk = nt.nodes.new("ShaderNodeTexSky"); sk.sky_type = "NISHITA"
    sk.sun_elevation = math.radians(elev); sk.sun_rotation = math.radians(rot); sk.altitude = 50; sk.air_density = 1.2; sk.dust_density = 2.0
    nt.links.new(sk.outputs["Color"], bg.inputs[0]); bg.inputs[1].default_value = strength


# ---------------------------------------------------------------- hospital exterior
def hospital(dawn=False):
    if dawn:
        sky(3, 215, 0.35)
    else:
        sky(-1.2, 215, 0.12)
    asphalt = mat("asphalt", (0.04, 0.04, 0.045), 0.85)
    concrete = mat("concrete", (0.35, 0.34, 0.32), 0.9)
    facade = mat("facade", (0.55, 0.52, 0.48) if dawn else (0.22, 0.22, 0.24), 0.8)
    glass_dark = mat("glassd", (0.02, 0.03, 0.04), 0.1, 0.0)
    warm = (1.0, 0.78, 0.5)
    win_on = mat("winon", (0.9, 0.8, 0.6), 0.4, emit=warm, strength=2.5 if not dawn else 0.6)
    win_cool = mat("wincool", (0.8, 0.9, 1.0), 0.4, emit=(0.8, 0.9, 1.0), strength=3.0 if not dawn else 0.6)
    box((0, 0, -0.05), (200, 200, 0.1), asphalt, "ground")
    box((0, -6, 0.08), (200, 4, 0.16), concrete, "sidewalk")
    box((0, 10, 0.08), (200, 6, 0.16), concrete, "plaza")
    # main tower
    W, D, H = 34, 16, 22
    box((-6, 22, H / 2), (W, D, H), facade, "tower")
    box((22, 18, 4), (22, 12, 8), facade, "wing")
    for fl in range(6):
        for i in range(12):
            on = random.random() < (0.55 if not dawn else 0.3)
            m = (win_cool if random.random() < 0.4 else win_on) if on else glass_dark
            box((-6 - W / 2 + 2 + i * 2.75, 22 - D / 2 - 0.05, 3 + fl * 3.3), (1.6, 0.1, 1.8), m, "win")
    band = mat("band", (0.6, 0.58, 0.54) if dawn else (0.3, 0.3, 0.32), 0.7)
    for fl in range(7):
        box((-6, 22 - D / 2 - 0.15, 1.7 + fl * 3.3), (W + 0.2, 0.3, 0.35), band, "band")
    box((-6, 22, H + 0.6), (W + 0.4, D + 0.4, 1.2), band, "parapet")
    box((-10, 24, H + 1.8), (6, 4, 2.4), band, "hvac")
    box((22, 18, 8.4), (22.4, 12.4, 0.8), band, "wingtop")
    for i in range(7):
        on = random.random() < 0.6
        box((12 + i * 3, 12 - 0.05, 5.8), (2, 0.1, 1.6), (win_on if on and not dawn else glass_dark), "wwin")
    carcols = [(0.5, 0.05, 0.05), (0.7, 0.7, 0.72), (0.05, 0.05, 0.06), (0.15, 0.2, 0.35), (0.8, 0.8, 0.78)]
    tail = mat("tail", (0.6, 0.02, 0.02), 0.3, emit=(1, 0.05, 0.02), strength=0 if dawn else 2)
    for i, x in enumerate((-30, -24, -18, 32, 38)):
        cm = mat(f"car{i}", carcols[i], 0.25, 0.6)
        box((x, 6, 0.75), (4.4, 1.8, 0.8), cm, "carbody")
        box((x + 0.2, 6, 1.4), (2.4, 1.6, 0.6), mat(f"cg{i}", (0.02, 0.02, 0.03), 0.05), "cabin")
        box((x - 2.21, 6, 0.85), (0.03, 1.5, 0.15), tail, "tail")
        for dx in (-1.4, 1.4):
            for dy in (-0.85, 0.85):
                bpy.ops.mesh.primitive_cylinder_add(radius=0.33, depth=0.25, location=(x + dx, 6 + dy, 0.33), rotation=(math.radians(90), 0, 0))
                bpy.context.object.data.materials.append(bpy.data.materials.get("tyre") or mat("tyre", (0.02, 0.02, 0.02), 0.7))
    # entrance canopy + emergency sign
    box((22, 11.3, 3.2), (16, 3.5, 0.3), concrete, "canopy")
    for x in (15, 29):
        box((x, 10, 1.6), (0.3, 0.3, 3.2), concrete, "pillar")
    red = mat("red", (0.8, 0.02, 0.02), 0.3, emit=(1, 0.05, 0.04), strength=9 if not dawn else 4)
    text("EMERGENCY", (22, 11.9 - 0.95, 4.35), (math.radians(90), 0, 0), 1.15, red, 0.05)
    glass_lobby = mat("lobby", (0.8, 0.85, 0.9), 0.2, emit=(0.85, 0.92, 1.0), strength=1.5 if not dawn else 0.3)
    box((22, 12.05, 1.6), (12, 0.1, 3.0), glass_lobby, "lobbyglass")
    # street lamps
    pole = mat("pole", (0.1, 0.1, 0.1), 0.4, 0.8)
    for x in (-20, 0, 20, 40):
        box((x, -3.8, 3), (0.15, 0.15, 6), pole, "pole")
        box((x, -3.2, 6), (0.5, 1.4, 0.15), pole, "head")
        if not dawn:
            point((x, -3.0, 5.7), 900, (1, 0.72, 0.42), 0.3)
    # lane markings
    paint = mat("paint", (0.8, 0.8, 0.75), 0.6)
    for x in range(-60, 80, 6):
        box((x, 2, 0.005), (3, 0.15, 0.01), paint, "lane")
    # trees (simple)
    leaf = mat("leaf", (0.03, 0.08, 0.03) if not dawn else (0.12, 0.2, 0.08), 0.8)
    for x in (-28, -12, -2, 42):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=2.2, location=(x, 9, 4.2), subdivisions=2)
        o = bpy.context.object; o.data.materials.append(leaf)
        box((x, 9, 1.6), (0.3, 0.3, 3.2), pole, "trunk")
    if dawn:
        sun((math.radians(82), 0, math.radians(-35)), 3.5, (1.0, 0.72, 0.48))
    else:
        bpy.ops.object.light_add(type="AREA", location=(22, 8, 0.5), rotation=(math.radians(-70), 0, 0))
        l = bpy.context.object; l.data.size = 8; l.data.energy = 400; l.data.color = (1, 0.1, 0.08)
    cam((2, -9.5, 1.55), (20, 12, 4.2), 30)


# ---------------------------------------------------------------- hallway
def hallway():
    bg.inputs[0].default_value = (0.02, 0.02, 0.02, 1)
    floor = mat("vinyl", (0.55, 0.56, 0.52), 0.25)
    wall = mat("wall", (0.78, 0.79, 0.76), 0.85)
    rail = mat("rail", (0.45, 0.6, 0.65), 0.5)
    door = mat("door", (0.45, 0.32, 0.22), 0.6)
    frame = mat("frame", (0.6, 0.62, 0.62), 0.4, 0.6)
    sign = mat("sign", (0.95, 0.95, 0.95), 0.5)
    ink = mat("ink", (0.05, 0.25, 0.32), 0.5)
    L, Wd, H = 40, 2.6, 2.8
    box((0, L / 2, -0.05), (Wd + 0.4, L, 0.1), floor, "floor")
    box((0, L / 2, H + 0.05), (Wd + 0.4, L, 0.1), wall, "ceil")
    box((-Wd / 2 - 0.05, L / 2, H / 2), (0.1, L, H), wall, "wl")
    box((Wd / 2 + 0.05, L / 2, H / 2), (0.1, L, H), wall, "wr")
    box((0, L + 0.05, H / 2), (Wd, 0.1, H), wall, "end")
    for s in (-1, 1):
        box((s * (Wd / 2 - 0.02), L / 2, 0.9), (0.05, L, 0.08), rail, "rail")
    lightm = mat("panel", (1, 1, 1), 0.5, emit=(1, 0.97, 0.92), strength=4)
    for y in range(2, int(L), 4):
        box((0, y, H - 0.01), (0.6, 1.2, 0.02), lightm, "panel")
        if y % 8 == 2:
            area((0, y, H - 0.05), 1.0, 45, (1, 0.96, 0.9), (math.pi, 0, 0))
    labels = [(-1, 5, "RADIOLOGY"), (1, 9, "PHARMACY"), (-1, 14, "MEDICAL RECORDS"), (1, 19, "LAB"), (-1, 24, "IMAGING"), (1, 29, "ICU")]
    for s, y, lab in labels:
        x = s * (Wd / 2 - 0.01)
        box((x, y, 1.05), (0.06, 1.1, 2.1), door, "door")
        box((x, y, 2.15), (0.08, 1.3, 0.1), frame, "frame")
        box((x - s * 0.04, y + 0.38, 1.0), (0.04, 0.04, 0.25), frame, "handle")
        sx = s * (Wd / 2 - 0.42)
        box((sx, y - 0.7, 2.38), (0.76, 0.03, 0.22), sign, "flag")
        box((s * (Wd / 2 - 0.03), y - 0.7, 2.38), (0.06, 0.06, 0.1), frame, "bracket")
        text(lab, (sx, y - 0.72, 2.38), (math.radians(90), 0, 0), 0.1 if len(lab) < 12 else 0.075, ink, 0.002)
    cam((0.25, -0.6, 1.6), (-0.1, 12, 1.45), 24)
    c = sc.camera; c.rotation_euler[1] += math.radians(2.5)


# ---------------------------------------------------------------- nurse station
def nurse():
    bg.inputs[0].default_value = (0.03, 0.03, 0.035, 1)
    counter = mat("counter", (0.62, 0.58, 0.5), 0.4)
    front = mat("front", (0.2, 0.33, 0.38), 0.6)
    wall = mat("wall", (0.75, 0.76, 0.72), 0.85)
    blk = mat("blk", (0.03, 0.03, 0.03), 0.4)
    paper = mat("paper", (0.92, 0.92, 0.9), 0.8)
    clip = mat("clip", (0.35, 0.22, 0.12), 0.5)
    box((0, 1.5, 1.6), (8, 0.1, 3.2), wall, "backwall")
    box((0, 0, -0.05), (8, 6, 0.1), mat("floor", (0.5, 0.5, 0.47), 0.3), "floor")
    box((0, 0, 0.9), (3.2, 0.8, 0.05), counter, "top")
    box((0, -0.38, 0.45), (3.2, 0.05, 0.9), front, "front")
    # monitor
    box((0.1, 0.15, 0.93), (0.25, 0.2, 0.02), blk, "base")
    box((0.1, 0.18, 1.05), (0.05, 0.05, 0.25), blk, "neck")
    box((0.1, 0.17, 1.33), (0.62, 0.04, 0.38), blk, "bezel")
    plane_img((0.1, 0.149, 1.33), 0.58, 0.34, (math.radians(90), 0, 0), img_mat("scr", TEX + "downtime.png", 0.8))
    # keyboard
    box((0.1, -0.12, 0.935), (0.44, 0.15, 0.02), mat("kb", (0.08, 0.08, 0.08), 0.6), "kb")
    # phone
    ph = mat("phone", (0.85, 0.85, 0.82), 0.5)
    box((-0.95, 0.0, 0.96), (0.22, 0.2, 0.07), ph, "phonebase")
    box((-0.95, -0.03, 1.01), (0.22, 0.06, 0.04), ph, "handset")
    box((-0.95, 0.05, 0.99), (0.08, 0.06, 0.01), mat("led", (1, 0.1, 0.05), 0.3, emit=(1, 0.1, 0.05), strength=30), "led")
    # clipboard + paper forms
    o = box((0.9, -0.1, 0.93), (0.24, 0.33, 0.01), clip, "clipboard"); o.rotation_euler[2] = math.radians(-14)
    o = box((0.9, -0.1, 0.938), (0.21, 0.28, 0.004), paper, "form"); o.rotation_euler[2] = math.radians(-14)
    ink = mat("ink2", (0.15, 0.15, 0.2), 0.6)
    for i in range(6):
        o = box((0.9 + 0.012 * i * math.sin(math.radians(14)), -0.02 - i * 0.035, 0.941), (0.15, 0.004, 0.001), ink, "line"); o.rotation_euler[2] = math.radians(-14)
    for i in range(6):
        o = box((-0.45 + random.uniform(-0.01, 0.01), -0.05, 0.94 + i * 0.006), (0.22, 0.29, 0.005), paper, "stack"); o.rotation_euler[2] = math.radians(random.uniform(-6, 6))
    # pen
    box((0.62, -0.2, 0.935), (0.14, 0.01, 0.01), mat("pen", (0.05, 0.1, 0.5), 0.3), "pen")
    # sign on wall
    sg = mat("sg", (0.95, 0.95, 0.95), 0.6)
    box((0, 1.44, 1.95), (1.6, 0.03, 0.3), sg, "wallsign")
    text("NURSE STATION  4 WEST", (0, 1.42, 1.95), (math.radians(90), 0, 0), 0.12, mat("t", (0.05, 0.25, 0.32), 0.5), 0.002)
    area((0, -0.5, 2.9), 1.5, 120, (1, 0.97, 0.92), (0, 0, 0))
    area((1.8, -1.2, 2.0), 1.0, 40, (0.8, 0.9, 1.0), (math.radians(60), 0, math.radians(50)))
    cam((-1.15, -1.9, 1.55), (0.0, 0.3, 1.3), 30)


# ---------------------------------------------------------------- IT desk at 7 AM
def itdesk():
    bg.inputs[0].default_value = (0.6, 0.65, 0.75, 1); bg.inputs[1].default_value = 0.4
    wood = mat("wood", (0.42, 0.27, 0.15), 0.45)
    wall = mat("wall", (0.82, 0.8, 0.75), 0.9)
    box((0, 0, 0.75), (1.6, 0.8, 0.04), wood, "desk")
    for lx in (-0.74, 0.74):
        for ly in (-0.34, 0.34):
            box((lx, ly, 0.365), (0.05, 0.05, 0.73), wood, "leg")
    box((0, 0, -0.05), (6, 6, 0.1), mat("floor", (0.35, 0.3, 0.25), 0.6), "floor")
    box((0, 0.9, 1.5), (6, 0.1, 3), wall, "wall")
    # window on wall (opening glow)
    box((-1.4, 0.84, 1.6), (1.2, 0.02, 1.2), mat("win", (1, 0.9, 0.75), 0.3, emit=(1, 0.85, 0.65), strength=4), "window")
    # laptop
    al = mat("alu", (0.6, 0.6, 0.62), 0.3, 0.9)
    box((0.35, 0.15, 0.78), (0.34, 0.24, 0.015), al, "lapbase")
    o = box((0.35, 0.27, 0.9), (0.34, 0.012, 0.23), al, "lid"); o.rotation_euler[0] = math.radians(-12)
    # phone with report, lying on desk
    box((-0.15, -0.12, 0.775), (0.08, 0.16, 0.009), mat("ph", (0.02, 0.02, 0.02), 0.3), "phone")
    o = plane_img((-0.15, -0.12, 0.7801), 0.072, 0.15, (0, 0, 0), img_mat("phs", TEX + "phone.png", 0.7)); o.rotation_euler[2] = 0
    # coffee mug
    bpy.ops.mesh.primitive_cylinder_add(radius=0.042, depth=0.1, location=(-0.42, 0.02, 0.82))
    bpy.context.object.data.materials.append(mat("mug", (0.9, 0.9, 0.88), 0.3))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.028, minor_radius=0.007, location=(-0.465, 0.02, 0.82), rotation=(math.radians(90), 0, 0))
    bpy.context.object.data.materials.append(bpy.data.materials["mug"])
    bpy.ops.mesh.primitive_cylinder_add(radius=0.038, depth=0.002, location=(-0.42, 0.02, 0.86))
    bpy.context.object.data.materials.append(mat("coffee", (0.12, 0.06, 0.02), 0.1))
    # notebook + pen
    box((0.0, 0.22, 0.776), (0.18, 0.24, 0.012), mat("nb", (0.1, 0.2, 0.35), 0.6), "notebook")
    sun((math.radians(70), 0, math.radians(150)), 4, (1.0, 0.8, 0.6))
    area((-1.4, 0.7, 1.6), 1.2, 60, (1, 0.85, 0.65), (math.radians(90), 0, 0))
    cam((-0.05, -0.62, 1.12), (-0.15, -0.08, 0.78), 40)


# ---------------------------------------------------------------- whiteboard in a classroom
def whiteboard(img):
    bg.inputs[0].default_value = (0.05, 0.05, 0.05, 1)
    wall = mat("wall", (0.78, 0.77, 0.72), 0.85)
    box((0, 0.05, 1.5), (8, 0.1, 3.2), wall, "wall")
    box((0, -2, -0.05), (8, 6, 0.1), mat("floor", (0.45, 0.42, 0.38), 0.4), "floor")
    fr = mat("frame", (0.7, 0.7, 0.72), 0.3, 0.8)
    box((0, -0.005, 1.55), (2.7, 0.02, 1.45), fr, "frame")
    plane_img((0, -0.02, 1.55), 2.6, 1.38, (math.radians(90), 0, 0), img_mat("wb", TEX + img, 0.0, 0.25))
    box((0, -0.06, 0.82), (2.4, 0.1, 0.03), fr, "tray")
    for i, c in enumerate([(0.1, 0.2, 0.8), (0.8, 0.1, 0.1), (0.05, 0.05, 0.05)]):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.01, depth=0.13, location=(-0.6 + i * 0.1, -0.06, 0.845), rotation=(0, math.radians(90), 0))
        bpy.context.object.data.materials.append(mat(f"mk{i}", c, 0.4))
    area((0, -2.0, 2.9), 2.0, 250, (1, 0.97, 0.92), (math.radians(20), 0, 0))
    area((-2.5, -1.5, 2.0), 1.2, 60, (0.85, 0.9, 1.0), (math.radians(60), 0, math.radians(-50)))
    cam((0.45, -3.3, 1.45), (0, 0, 1.5), 35)


# ---------------------------------------------------------------- team table (no people)
def team():
    bg.inputs[0].default_value = (0.5, 0.55, 0.65, 1); bg.inputs[1].default_value = 0.4
    wood = mat("wood", (0.5, 0.36, 0.22), 0.4)
    box((0, 0, 0.74), (2.4, 1.0, 0.04), wood, "table")
    for lx in (-1.1, 1.1):
        for ly in (-0.42, 0.42):
            box((lx, ly, 0.36), (0.06, 0.06, 0.72), wood, "leg")
    box((0, 0, -0.05), (8, 8, 0.1), mat("floor", (0.3, 0.3, 0.32), 0.6), "floor")
    box((0, 2.5, 1.5), (8, 0.1, 3), mat("wall", (0.8, 0.79, 0.75), 0.9), "wall")
    box((-1.6, 2.44, 1.6), (1.4, 0.02, 1.3), mat("win", (1, 0.9, 0.75), 0.3, emit=(1, 0.86, 0.66), strength=4), "window")
    al = mat("alu", (0.6, 0.6, 0.62), 0.3, 0.9)
    scr = mat("scr", (0.2, 0.3, 0.4), 0.2, emit=(0.6, 0.75, 0.9), strength=1.5)
    chair = mat("chair", (0.08, 0.08, 0.09), 0.5)
    for i, x in enumerate((-0.8, -0.27, 0.27, 0.8)):
        y = -0.25
        box((x, y, 0.765), (0.32, 0.22, 0.012), al, "base")
        o = box((x, y + 0.12, 0.88), (0.32, 0.01, 0.22), al, "lid"); o.rotation_euler[0] = math.radians(-15)
        o = box((x, y + 0.112, 0.88), (0.3, 0.002, 0.2), scr, "screen"); o.rotation_euler[0] = math.radians(-15)
    for x, c in ((-0.55, (0.9, 0.9, 0.88)), (0.55, (0.8, 0.2, 0.15))):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.1, location=(x, 0.2, 0.81))
        bpy.context.object.data.materials.append(mat("mug" + str(x), c, 0.3))
    o = box((0.05, 0.25, 0.765), (0.3, 0.22, 0.006), mat("pap", (0.92, 0.92, 0.88), 0.8), "notes"); o.rotation_euler[2] = 0.2
    sun((math.radians(65), 0, math.radians(200)), 3.5, (1.0, 0.82, 0.62))
    area((0, 0, 2.8), 2, 150, (1, 0.96, 0.9))
    cam((1.9, -2.3, 1.75), (-0.1, 0.1, 0.8), 32)


{"exterior_night": lambda: hospital(False), "exterior_dawn": lambda: hospital(True), "hallway": hallway,
 "nurse": nurse, "itdesk": itdesk, "wb_idea": lambda: whiteboard("wb_r04.png"),
 "wb_deploy": lambda: whiteboard("wb_n08.png"), "wb_blank": lambda: whiteboard("wb_blank.png"), "team": team}[SCENE]()

if SCENE.startswith("wb"):
    bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector as _V
    for nm, c in (("tl", (-1.3, -0.021, 1.55 + 0.69)), ("tr", (1.3, -0.021, 1.55 + 0.69)), ("br", (1.3, -0.021, 1.55 - 0.69)), ("bl", (-1.3, -0.021, 1.55 - 0.69))):
        v = world_to_camera_view(sc, sc.camera, _V(c))
        print("CORNER", nm, round(v.x * 1920, 1), round((1 - v.y) * 1080, 1))
sc.render.filepath = OUT
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print("DONE", OUT)
