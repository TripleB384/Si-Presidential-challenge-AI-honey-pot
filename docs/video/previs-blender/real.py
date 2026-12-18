# Blender 4.0 previs v2: more realistic materials, geometry and lighting.
# Usage: blender -b --python real.py -- <scene> <out.png> [samples]
# Lighting HDRIs: Poly Haven (CC0) via the @pmndrs/assets npm package.
import bpy, sys, math, random, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SCENE, OUT = argv[0], argv[1]
SAMPLES = int(argv[2]) if len(argv) > 2 else 128
HERE = os.path.dirname(os.path.abspath(__file__))
TEX, HDR = HERE + "/tex/", HERE + "/hdri/"
random.seed(11)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = False; sc.cycles.max_bounces = 8
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = 60
vt = [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items]
sc.view_settings.view_transform = "AgX" if "AgX" in vt else "Filmic"
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
WN = world.node_tree; BG = WN.nodes["Background"]


# ------------------------------------------------------------------ world
def hdri(name, strength=1.0, rot=0.0):
    t = WN.nodes.new("ShaderNodeTexEnvironment"); t.image = bpy.data.images.load(HDR + name)
    m = WN.nodes.new("ShaderNodeMapping"); c = WN.nodes.new("ShaderNodeTexCoord")
    m.inputs["Rotation"].default_value[2] = math.radians(rot)
    WN.links.new(c.outputs["Generated"], m.inputs["Vector"]); WN.links.new(m.outputs["Vector"], t.inputs["Vector"])
    WN.links.new(t.outputs["Color"], BG.inputs["Color"]); BG.inputs["Strength"].default_value = strength


def sky_with_hdri_light(elev, rot, sky_strength, hdr, hdr_strength):
    """Camera sees a Nishita sky; everything else is lit by the HDRI."""
    sk = WN.nodes.new("ShaderNodeTexSky"); sk.sky_type = "NISHITA"
    sk.sun_elevation = math.radians(elev); sk.sun_rotation = math.radians(rot); sk.air_density = 1.3; sk.dust_density = 2.5
    b1 = WN.nodes.new("ShaderNodeBackground"); WN.links.new(sk.outputs["Color"], b1.inputs["Color"]); b1.inputs["Strength"].default_value = sky_strength
    t = WN.nodes.new("ShaderNodeTexEnvironment"); t.image = bpy.data.images.load(HDR + hdr)
    b2 = WN.nodes.new("ShaderNodeBackground"); WN.links.new(t.outputs["Color"], b2.inputs["Color"]); b2.inputs["Strength"].default_value = hdr_strength
    lp = WN.nodes.new("ShaderNodeLightPath"); mix = WN.nodes.new("ShaderNodeMixShader")
    WN.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0]); WN.links.new(b2.outputs[0], mix.inputs[1]); WN.links.new(b1.outputs[0], mix.inputs[2])
    WN.links.new(mix.outputs[0], WN.nodes["World Output"].inputs["Surface"])


# ------------------------------------------------------------------ materials
def _m(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; return m, nt, nt.nodes["Principled BSDF"]


def _coord(nt, scale):
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); return mp.outputs["Vector"]


def _bump(nt, p, height_socket, strength):
    b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = strength
    nt.links.new(height_socket, b.inputs["Height"]); nt.links.new(b.outputs["Normal"], p.inputs["Normal"])


def plain(name, color, rough=0.5, metal=0.0, emit=None, strength=0.0, coat=0.0):
    m, nt, p = _m(name)
    p.inputs["Base Color"].default_value = (*color, 1); p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal; p.inputs["Coat Weight"].default_value = coat
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1); p.inputs["Emission Strength"].default_value = strength
    return m


def noisy(name, c1, c2, scale=4.0, rough=0.7, bump=0.15, detail=8, metal=0.0):
    """Concrete, asphalt, painted plaster, fabric."""
    m, nt, p = _m(name)
    v = _coord(nt, scale); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Detail"].default_value = detail
    nt.links.new(v, n.inputs["Vector"])
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(n.outputs["Fac"], r.inputs["Fac"]); nt.links.new(r.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 60; n2.inputs["Detail"].default_value = 4
    nt.links.new(v, n2.inputs["Vector"]); _bump(nt, p, n2.outputs["Fac"], bump)
    return m


def panels(name, c1, c2, mortar, pw, ph, rough=0.8, scale=1.0):
    """Precast panels / tiles / ceiling grid using the brick texture."""
    m, nt, p = _m(name)
    v = _coord(nt, scale); b = nt.nodes.new("ShaderNodeTexBrick")
    b.inputs["Color1"].default_value = (*c1, 1); b.inputs["Color2"].default_value = (*c2, 1)
    b.inputs["Mortar"].default_value = (*mortar, 1); b.inputs["Scale"].default_value = 1.0
    b.inputs["Mortar Size"].default_value = 0.012; b.inputs["Brick Width"].default_value = pw; b.inputs["Row Height"].default_value = ph
    b.offset = 0.0
    nt.links.new(v, b.inputs["Vector"]); nt.links.new(b.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(b.outputs["Fac"], inv.inputs[1]); _bump(nt, p, inv.outputs[0], 0.4)
    return m


def wood(name, c1, c2, scale=6.0, rough=0.35, coat=0.3):
    m, nt, p = _m(name)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale * 0.15, scale, scale)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); v = mp.outputs["Vector"]
    w = nt.nodes.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "Y"
    w.inputs["Distortion"].default_value = 1.5; w.inputs["Detail"].default_value = 4; w.inputs["Detail Scale"].default_value = 2; w.inputs["Scale"].default_value = 1.2
    nt.links.new(v, w.inputs["Vector"])
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(w.outputs["Fac"], r.inputs["Fac"]); nt.links.new(r.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough; p.inputs["Coat Weight"].default_value = coat
    _bump(nt, p, w.outputs["Fac"], 0.03)
    return m


def glass_dark(name, tint=(0.02, 0.03, 0.035)):
    m, nt, p = _m(name)
    p.inputs["Base Color"].default_value = (*tint, 1); p.inputs["Roughness"].default_value = 0.03
    p.inputs["Metallic"].default_value = 0.2; p.inputs["Specular IOR Level"].default_value = 0.8
    return m


def room_glow(name, color, strength):
    """Lit room behind a window: emission with a vertical gradient (ceiling light)."""
    m, nt, p = _m(name)
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (color[0] * 0.25, color[1] * 0.25, color[2] * 0.25, 1)
    r.color_ramp.elements[1].color = (*color, 1); nt.links.new(sep.outputs["Z"], r.inputs["Fac"])
    nt.links.new(r.outputs["Color"], p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value = strength
    p.inputs["Base Color"].default_value = (0, 0, 0, 1)
    return m


def screen(name, img, strength=1.0):
    m, nt, p = _m(name)
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(TEX + img)
    nt.links.new(t.outputs["Color"], p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value = strength
    p.inputs["Base Color"].default_value = (0.01, 0.01, 0.01, 1); p.inputs["Roughness"].default_value = 0.08
    return m


# ------------------------------------------------------------------ geometry
def box(loc, size, m, bevel=None, rot=(0, 0, 0), name="b"):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    bw = bevel if bevel is not None else min(0.015, min(size) * 0.2)
    if bw > 0:
        b = o.modifiers.new("bev", "BEVEL"); b.width = bw; b.segments = 3; b.limit_method = "ANGLE"
    bpy.ops.object.shade_smooth(); o.data.use_auto_smooth = True if hasattr(o.data, "use_auto_smooth") else None
    return o


def cyl(loc, r, depth, m, rot=(0, 0, 0), verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    b = o.modifiers.new("bev", "BEVEL"); b.width = min(0.004, r * 0.2); b.segments = 2; b.limit_method = "ANGLE"
    return o


def plane(loc, w, h, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    o = bpy.context.object; o.scale = (w / 2, h / 2, 1); bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m); return o


def array(o, count, offset, axis=0, count2=None, offset2=None, axis2=1):
    a = o.modifiers.new("arr", "ARRAY"); a.count = count; a.use_relative_offset = False; a.use_constant_offset = True
    v = [0, 0, 0]; v[axis] = offset; a.constant_offset_displace = v
    if count2:
        a2 = o.modifiers.new("arr2", "ARRAY"); a2.count = count2; a2.use_relative_offset = False; a2.use_constant_offset = True
        v2 = [0, 0, 0]; v2[axis2] = offset2; a2.constant_offset_displace = v2
    return o


def text(body, loc, rot, size, m, extrude=0.005, font="Bold"):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object; o.data.body = body; o.data.size = size; o.data.extrude = extrude
    o.data.align_x = "CENTER"; o.data.align_y = "CENTER"
    f = f"/usr/share/fonts/opentype/inter/Inter-{font}.otf"
    if os.path.exists(f):
        o.data.font = bpy.data.fonts.load(f)
    o.data.materials.append(m); return o


def cam(loc, target, lens=35, fstop=None):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lens
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); sc.camera = c
    if fstop:
        c.data.dof.use_dof = True; c.data.dof.focus_distance = d.length; c.data.dof.aperture_fstop = fstop
    return c


def area(loc, size, energy, color=(1, 1, 1), rot=(0, 0, 0), shape="RECTANGLE", sy=None):
    bpy.ops.object.light_add(type="AREA", location=loc, rotation=rot); l = bpy.context.object
    l.data.shape = shape; l.data.size = size
    if sy:
        l.data.size_y = sy
    l.data.energy = energy; l.data.color = color; return l


def point(loc, energy, color=(1, 0.8, 0.55), r=0.15):
    bpy.ops.object.light_add(type="POINT", location=loc); l = bpy.context.object
    l.data.energy = energy; l.data.color = color; l.data.shadow_soft_size = r; return l


def spot(loc, rot, energy, color, angle=70):
    bpy.ops.object.light_add(type="SPOT", location=loc, rotation=rot); l = bpy.context.object
    l.data.energy = energy; l.data.color = color; l.data.spot_size = math.radians(angle); l.data.spot_blend = 0.6
    l.data.shadow_soft_size = 0.2; return l


def sun(rot, energy, color, angle=1.5):
    bpy.ops.object.light_add(type="SUN", rotation=rot); l = bpy.context.object
    l.data.energy = energy; l.data.color = color; l.data.angle = math.radians(angle); return l


def glare():
    sc.use_nodes = True; nt = sc.node_tree
    rl = nt.nodes["Render Layers"]; comp = nt.nodes["Composite"]
    g = nt.nodes.new("CompositorNodeGlare"); g.glare_type = "FOG_GLOW"; g.quality = "HIGH"; g.threshold = 0.8; g.size = 8
    nt.links.new(rl.outputs["Image"], g.inputs["Image"]); nt.links.new(g.outputs["Image"], comp.inputs["Image"])


# ------------------------------------------------------------------ props
def tree(x, y, h, leaf, bark):
    cyl((x, y, h * 0.3), 0.14, h * 0.6, bark, verts=16)
    for i in range(5):
        r = h * random.uniform(0.18, 0.26)
        bpy.ops.mesh.primitive_ico_sphere_add(radius=r, subdivisions=4, location=(x + random.uniform(-0.6, 0.6), y + random.uniform(-0.6, 0.6), h * random.uniform(0.62, 0.85)))
        o = bpy.context.object; o.data.materials.append(leaf)
        tx = bpy.data.textures.new("cl", "CLOUDS"); tx.noise_scale = 0.35
        d = o.modifiers.new("disp", "DISPLACE"); d.texture = tx; d.strength = r * 0.45
        bpy.ops.object.shade_smooth()


def streetlight(x, y, pole, on):
    cyl((x, y, 4.5), 0.08, 9, pole, verts=16)
    box((x, y + 0.9, 8.95), (0.12, 1.8, 0.1), pole, 0.01)
    box((x, y + 1.7, 8.85), (0.35, 0.6, 0.12), pole, 0.02)
    if on:
        plane((x, y + 1.7, 8.78), 0.28, 0.5, plain("lamp" + str(x), (1, 1, 1), emit=(1, 0.72, 0.42), strength=40), rot=(math.pi, 0, 0))
        spot((x, y + 1.7, 8.7), (0, 0, 0), 2500, (1, 0.72, 0.45), 110)


def monitor(x, y, z, scr, plastic, w=0.6, h=0.36, rotz=0):
    g = []
    g.append(box((x, y + 0.08, z + 0.006), (0.24, 0.18, 0.012), plastic, 0.004))
    g.append(box((x, y + 0.1, z + 0.17), (0.05, 0.02, 0.32), plastic, 0.006))
    g.append(box((x, y + 0.075, z + 0.17 + h / 2), (w + 0.02, 0.022, h + 0.02), plastic, 0.006))
    g.append(plane((x, y + 0.0635, z + 0.17 + h / 2), w, h, scr, rot=(math.radians(90), 0, 0)))
    return g


def keyboard(x, y, z, body, keycap):
    box((x, y, z + 0.008), (0.44, 0.14, 0.016), body, 0.004)
    k = box((x - 0.2, y - 0.055, z + 0.019), (0.022, 0.022, 0.008), keycap, 0.002)
    array(k, 15, 0.0275, 0, 5, 0.0275, 1)
    box((x + 0.31, y, z + 0.015), (0.06, 0.1, 0.03), body, 0.012)  # mouse


def laptop(x, y, z, scr, alu, keycap, open_deg=110, rotz=0):
    objs = []
    W, D = 0.31, 0.215
    objs.append(box((x, y, z + 0.007), (W, D, 0.014), alu, 0.004))
    k = box((x - 0.12, y + 0.0, z + 0.0145), (0.015, 0.015, 0.002), keycap, 0.001)
    array(k, 13, 0.02, 0, 5, 0.019, 1); objs.append(k)
    objs.append(box((x, y - 0.065, z + 0.0142), (0.11, 0.065, 0.0008), plain("pad", (0.55, 0.55, 0.57), 0.3, 0.7), 0.0))
    a = math.radians(open_deg - 90); H = 0.2
    hy, hz = y + D / 2, z + 0.014
    cy, cz = hy + math.sin(a) * H / 2, hz + math.cos(a) * H / 2
    objs.append(box((x, cy, cz), (W, 0.006, H), alu, 0.003, rot=(-a, 0, 0)))
    objs.append(plane((x - 0.0, cy - 0.0035 * math.cos(a), cz + 0.0035 * math.sin(a)), W - 0.02, H - 0.025, scr, rot=(math.radians(90) - a, 0, 0)))
    if rotz:
        for o in objs:
            o.select_set(True)
    return objs


def mug(x, y, z, m, coffee):
    cyl((x, y, z + 0.05), 0.04, 0.1, m)
    cyl((x, y, z + 0.093), 0.034, 0.004, coffee)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.026, minor_radius=0.006, location=(x - 0.045, y, z + 0.05), rotation=(math.radians(90), 0, 0))
    o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()


def office_chair(x, y, rotz, fabric, black, chrome):
    box((x, y, 0.48), (0.48, 0.46, 0.08), fabric, 0.03)
    o = box((x, y - 0.24, 0.78), (0.44, 0.05, 0.4), fabric, 0.03); o.rotation_euler[0] = math.radians(8)
    box((x, y - 0.25, 0.53), (0.05, 0.03, 0.14), black, 0.008)
    cyl((x, y, 0.3), 0.025, 0.36, chrome, verts=16)
    for i in range(5):
        a = math.radians(i * 72 + rotz)
        box((x + math.cos(a) * 0.15, y + math.sin(a) * 0.15, 0.1), (0.3, 0.04, 0.03), black, 0.008, rot=(0, 0, a))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(x + math.cos(a) * 0.3, y + math.sin(a) * 0.3, 0.03))
        bpy.context.object.data.materials.append(black)


# ------------------------------------------------------------------ scenes
def hospital(dawn):
    if dawn:
        sky_with_hdri_light(4, 205, 0.32, "sunrise.exr", 0.5)
        sun((math.radians(85), 0, math.radians(-30)), 3.0, (1.0, 0.74, 0.5))
    else:
        sky_with_hdri_light(-2.5, 205, 0.1, "night.exr", 0.9)
    glare()
    concrete = noisy("concrete", (0.42, 0.41, 0.39), (0.55, 0.54, 0.51), 0.8, 0.85, 0.2)
    precast = panels("precast", (0.62, 0.6, 0.56), (0.58, 0.56, 0.52), (0.3, 0.3, 0.3), 3.0, 1.65, 0.85, 1.0)
    brick = panels("brick", (0.32, 0.14, 0.09), (0.36, 0.17, 0.11), (0.5, 0.48, 0.45), 0.22, 0.07, 0.9, 1.0)
    asphalt = noisy("asphalt", (0.03, 0.03, 0.032), (0.07, 0.07, 0.072), 3.0, 0.9, 0.3)
    grass = noisy("grass", (0.03, 0.07, 0.02), (0.08, 0.14, 0.04), 2.0, 0.95, 0.5)
    alu = plain("mullion", (0.25, 0.26, 0.27), 0.35, 0.9)
    gl = glass_dark("glass")
    warm = room_glow("room_warm", (1.0, 0.8, 0.55), 3.0 if not dawn else 0.8)
    cool = room_glow("room_cool", (0.85, 0.93, 1.0), 3.5 if not dawn else 0.8)
    paint = plain("paint", (0.85, 0.85, 0.8), 0.6)
    # ground
    box((0, 0, -0.1), (240, 240, 0.2), asphalt, 0, name="road")
    box((0, -8, 0.08), (240, 4, 0.16), concrete, 0.02, name="sidewalk")
    box((0, -6.05, 0.08), (240, 0.25, 0.18), concrete, 0.02, name="curb")
    box((0, 16, 0.06), (240, 18, 0.12), concrete, 0.0, name="plaza")
    box((-30, 11, 0.1), (34, 6, 0.2), grass, 0.05, name="lawn")
    for xx in range(-80, 100, 7):
        box((xx, 1.5, 0.005), (3.5, 0.14, 0.01), paint, 0, name="lane")
    box((0, -5.6, 0.005), (240, 0.14, 0.01), paint, 0, name="edge")
    # main tower: precast + recessed windows
    TX, TY, TW, TD, TH = -18, 30, 40, 18, 24
    box((TX, TY, TH / 2), (TW, TD, TH), precast, 0.05, name="tower")
    box((TX, TY, TH + 0.6), (TW + 0.6, TD + 0.6, 1.2), concrete, 0.05, name="parapet")
    box((TX - 6, TY + 2, TH + 2.0), (8, 5, 2.8), concrete, 0.05, name="hvac")
    fy = TY - TD / 2
    for fl in range(6):
        for i in range(10):
            wx = TX - TW / 2 + 2.6 + i * 3.9; wz = 4.0 + fl * 3.3
            box((wx, fy + 0.02, wz), (2.9, 0.3, 1.9), plain("reveal", (0.2, 0.2, 0.2), 0.8), 0.01, name="hole")
            r = random.random()
            m = (cool if r < 0.35 else warm) if r < (0.55 if not dawn else 0.25) else gl
            plane((wx, fy - 0.14, wz), 2.8, 1.8, m, rot=(math.radians(90), 0, 0))
            plane((wx, fy - 0.15, wz), 2.8, 1.8, gl if m is not gl else plain("x", (0, 0, 0)), rot=(math.radians(90), 0, 0)) if False else None
            box((wx, fy - 0.16, wz), (0.06, 0.06, 1.8), alu, 0.005)
            box((wx, fy - 0.16, wz - 0.9), (2.8, 0.08, 0.06), alu, 0.005)
            box((wx, fy - 0.16, wz + 0.9), (2.8, 0.06, 0.05), alu, 0.005)
    # ER wing: brick + glass entrance + canopy
    WX, WY, WW, WD, WH = 18, 22, 30, 14, 9
    box((WX, WY, WH / 2), (WW, WD, WH), brick, 0.03, name="wing")
    box((WX, WY, WH + 0.4), (WW + 0.4, WD + 0.4, 0.8), concrete, 0.03, name="wingcap")
    wy = WY - WD / 2
    for i in range(8):
        wx = WX - WW / 2 + 2.5 + i * 3.6
        box((wx, wy + 0.02, 6.6), (2.4, 0.3, 1.5), plain("reveal2", (0.2, 0.2, 0.2), 0.8), 0.01)
        on = random.random() < (0.6 if not dawn else 0.2)
        plane((wx, wy - 0.14, 6.6), 2.3, 1.4, (warm if on else gl), rot=(math.radians(90), 0, 0))
        box((wx, wy - 0.16, 5.86), (2.4, 0.1, 0.06), concrete, 0.005)
    # entrance glazing
    plane((WX + 4, wy - 0.05, 1.6), 11, 3.1, (cool if not dawn else room_glow("lobby_d", (0.9, 0.95, 1.0), 1.2)), rot=(math.radians(90), 0, 0))
    for k in range(7):
        box((WX + 4 - 5.5 + k * 1.833, wy - 0.12, 1.6), (0.08, 0.1, 3.2), alu, 0.005)
    box((WX + 4, wy - 0.12, 3.2), (11.2, 0.12, 0.1), alu, 0.005)
    # canopy with fascia and columns
    box((WX + 4, wy - 3.2, 3.7), (16, 6.4, 0.35), concrete, 0.03, name="canopy")
    box((WX + 4, wy - 6.35, 3.95), (16, 0.15, 0.9), plain("fascia", (0.9, 0.9, 0.88), 0.4), 0.02)
    for cx in (WX - 3.5, WX + 11.5):
        cyl((cx, wy - 5.8, 1.85), 0.22, 3.7, concrete)
    if not dawn:
        for cx in range(-2, 3):
            plane((WX + 4 + cx * 2.8, wy - 3.2, 3.51), 1.2, 0.6, plain("dl", (1, 1, 1), emit=(1, 0.95, 0.88), strength=25), rot=(math.pi, 0, 0))
        area((WX + 4, wy - 3.2, 3.4), 6, 1500, (1, 0.95, 0.88), (math.pi, 0, 0))
    text("I-SPARK MEDICAL CENTER", (TX, fy - 0.35, TH - 1.4), (math.radians(90), 0, 0), 1.05, plain("lett", (0.95, 0.95, 0.93), 0.4, emit=(1, 1, 1), strength=6 if not dawn else 0), 0.08)
    red = plain("ersign", (0.9, 0.05, 0.04), 0.3, emit=(1, 0.04, 0.03), strength=14 if not dawn else 3)
    text("EMERGENCY", (WX + 4, wy - 6.45, 3.95), (math.radians(90), 0, 0), 0.62, red, 0.04)
    # bollards, signs, trees, lamps
    bol = plain("bollard", (0.85, 0.7, 0.05), 0.5)
    for bx in range(int(WX - 4), int(WX + 13), 2):
        cyl((bx, wy - 6.9, 0.5), 0.1, 1.0, bol, verts=20)
    pole = plain("pole", (0.12, 0.12, 0.13), 0.45, 0.8)
    for x in (-40, -12, 16, 44):
        streetlight(x, -9.5, pole, not dawn)
    bark = plain("bark", (0.12, 0.08, 0.05), 0.9)
    leaf = noisy("leaf", (0.02, 0.06, 0.02) if not dawn else (0.05, 0.12, 0.03), (0.05, 0.12, 0.03) if not dawn else (0.12, 0.22, 0.06), 3, 0.8, 0.4)
    for x in (-44, -32, -20, 2, 40):
        tree(x, 11, 7.5, leaf, bark)
    cam((-3, -26, 1.7), (6, 22, 9.5), 26)


def hallway():
    hdri("lobby.exr", 0.15)
    floor = panels("vinyl", (0.62, 0.62, 0.58), (0.58, 0.58, 0.55), (0.5, 0.5, 0.47), 0.6, 0.6, 0.25)
    wall = noisy("wallp", (0.8, 0.8, 0.77), (0.84, 0.84, 0.81), 2, 0.85, 0.05)
    ceil = panels("ceiltile", (0.86, 0.86, 0.84), (0.84, 0.84, 0.82), (0.7, 0.7, 0.7), 0.6, 1.2, 0.9)
    bumper = plain("bumper", (0.35, 0.52, 0.58), 0.45)
    doorm = wood("door", (0.45, 0.3, 0.18), (0.55, 0.38, 0.24), 8, 0.4, 0.2)
    frame = plain("frame", (0.55, 0.57, 0.58), 0.35, 0.8)
    sign = plain("sign", (0.96, 0.96, 0.95), 0.5); ink = plain("ink", (0.04, 0.24, 0.3), 0.5)
    L, Wd, H = 40, 2.6, 2.8
    box((0, L / 2, -0.05), (Wd + 0.4, L, 0.1), floor, 0, name="floor")
    box((0, L / 2, H + 0.05), (Wd + 0.4, L, 0.1), ceil, 0, name="ceil")
    for s in (-1, 1):
        box((s * (Wd / 2 + 0.05), L / 2, H / 2), (0.1, L, H), wall, 0, name="w")
        box((s * (Wd / 2 - 0.02), L / 2, 0.95), (0.05, L, 0.12), bumper, 0.01)
        box((s * (Wd / 2 - 0.01), L / 2, 0.06), (0.03, L, 0.12), plain("base", (0.2, 0.2, 0.2), 0.5), 0)
    box((0, L + 0.05, H / 2), (Wd, 0.1, H), wall, 0)
    lm = plain("panel", (1, 1, 1), emit=(1, 0.97, 0.92), strength=6)
    for y in range(2, int(L), 4):
        box((0, y, H - 0.01), (0.6, 1.2, 0.03), lm, 0.005)
        area((0, y, H - 0.06), 0.6, 60, (1, 0.96, 0.9), (math.pi, 0, 0), sy=1.2)
    for s, y, lab in [(-1, 5, "RADIOLOGY"), (1, 9, "PHARMACY"), (-1, 14, "MEDICAL RECORDS"), (1, 19, "LAB"), (-1, 24, "IMAGING"), (1, 29, "ICU")]:
        x = s * (Wd / 2 - 0.01)
        box((x, y, 1.05), (0.06, 1.0, 2.1), doorm, 0.01)
        box((x - s * 0.01, y - 0.25, 1.5), (0.065, 0.12, 0.5), glass_dark("dw"), 0.003)
        box((x, y, 2.14), (0.09, 1.16, 0.08), frame, 0.005)
        for dy in (-0.54, 0.54):
            box((x, y + dy, 1.05), (0.09, 0.08, 2.18), frame, 0.005)
        box((x - s * 0.05, y + 0.38, 1.0), (0.03, 0.03, 0.2), frame, 0.008)
        sx = s * (Wd / 2 - 0.42)
        box((sx, y - 0.7, 2.38), (0.76, 0.03, 0.22), sign, 0.006)
        box((s * (Wd / 2 - 0.03), y - 0.7, 2.38), (0.06, 0.06, 0.1), frame, 0.005)
        text(lab, (sx, y - 0.718, 2.38), (math.radians(90), 0, 0), 0.1 if len(lab) < 12 else 0.075, ink, 0.002)
    cam((0.25, -0.6, 1.6), (-0.1, 12, 1.45), 24, 4.0)
    sc.camera.rotation_euler[1] += math.radians(2.5)


def nurse():
    hdri("lobby.exr", 0.5)
    wall = noisy("wallp", (0.78, 0.79, 0.76), (0.82, 0.83, 0.8), 2, 0.85, 0.05)
    lam = wood("laminate", (0.62, 0.55, 0.45), (0.7, 0.63, 0.52), 4, 0.3, 0.1)
    front = noisy("frontpanel", (0.18, 0.32, 0.37), (0.2, 0.35, 0.4), 3, 0.6, 0.05)
    plastic = plain("plastic", (0.03, 0.03, 0.035), 0.4)
    keycap = plain("keycap", (0.06, 0.06, 0.065), 0.5)
    paper = noisy("paper", (0.9, 0.9, 0.88), (0.94, 0.94, 0.92), 30, 0.85, 0.02)
    box((0, 1.5, 1.6), (8, 0.1, 3.2), wall, 0)
    box((0, 0, -0.05), (8, 6, 0.1), panels("floor", (0.5, 0.5, 0.47), (0.47, 0.47, 0.45), (0.4, 0.4, 0.38), 0.6, 0.6, 0.3), 0)
    box((0, 0, 0.9), (3.2, 0.8, 0.04), lam, 0.006)
    box((0, -0.4, 0.55), (3.2, 0.04, 1.1), front, 0.006)
    box((0, -0.45, 1.12), (3.3, 0.16, 0.035), lam, 0.006)  # transaction ledge
    monitor(0.1, 0.12, 0.92, screen("scr", "downtime.png", 0.9), plastic)
    keyboard(0.05, -0.12, 0.92, plastic, keycap)
    # desk phone
    ph = plain("deskphone", (0.12, 0.12, 0.13), 0.45)
    o = box((-0.95, 0.02, 0.96), (0.22, 0.2, 0.06), ph, 0.015); o.rotation_euler[0] = math.radians(-10)
    box((-1.03, 0.0, 1.0), (0.05, 0.2, 0.04), ph, 0.015)
    box((-0.9, 0.06, 0.99), (0.01, 0.01, 0.005), plain("led", (1, 0.1, 0.05), emit=(1, 0.1, 0.05), strength=60), 0)
    # clipboard with forms, paper stack, pen
    o = box((0.95, -0.12, 0.925), (0.24, 0.33, 0.006), wood("clip", (0.35, 0.22, 0.12), (0.42, 0.27, 0.15), 10), 0.002); o.rotation_euler[2] = math.radians(-14)
    o = box((0.95, -0.12, 0.93), (0.21, 0.28, 0.002), paper, 0); o.rotation_euler[2] = math.radians(-14)
    o = box((0.95 + 0.03, -0.12 + 0.135, 0.935), (0.1, 0.03, 0.012), plain("clipm", (0.6, 0.6, 0.62), 0.25, 1.0), 0.003); o.rotation_euler[2] = math.radians(-14)
    for i in range(14):
        o = box((-0.45, -0.05, 0.922 + i * 0.0012), (0.215, 0.28, 0.001), paper, 0); o.rotation_euler[2] = math.radians(random.uniform(-4, 4))
    cyl((0.62, -0.22, 0.927), 0.004, 0.14, plain("pen", (0.05, 0.1, 0.5), 0.3), rot=(0, math.radians(90), math.radians(20)), verts=12)
    mug(-0.7, 0.25, 0.92, plain("mug", (0.85, 0.85, 0.82), 0.25), plain("cof", (0.08, 0.04, 0.02), 0.05))
    sg = plain("sg", (0.96, 0.96, 0.95), 0.5)
    box((0, 1.44, 1.95), (1.6, 0.03, 0.3), sg, 0.006)
    text("NURSE STATION  4 WEST", (0, 1.425, 1.95), (math.radians(90), 0, 0), 0.11, plain("t", (0.05, 0.25, 0.32), 0.5), 0.002, "SemiBold")
    area((0, -0.4, 2.9), 1.2, 140, (1, 0.97, 0.92), sy=0.6)
    area((1.8, -1.6, 2.0), 1.0, 40, (0.85, 0.92, 1.0), (math.radians(60), 0, math.radians(50)))
    cam((-0.55, -1.0, 1.72), (0.1, 0.15, 1.08), 30, 3.2)


def itdesk():
    hdri("apartment.exr", 0.8, 40)
    desk = wood("desk", (0.32, 0.19, 0.1), (0.42, 0.26, 0.14), 5, 0.35, 0.3)
    alu = plain("alu", (0.62, 0.62, 0.64), 0.32, 1.0); keycap = plain("kc", (0.05, 0.05, 0.055), 0.5)
    box((0, 0, 0.75), (1.4, 0.75, 0.035), desk, 0.006)
    for lx in (-0.66, 0.66):
        for ly in (-0.33, 0.33):
            box((lx, ly, 0.365), (0.04, 0.04, 0.73), plain("leg", (0.1, 0.1, 0.1), 0.4, 0.8), 0.004)
    box((0, 0, -0.05), (6, 6, 0.1), wood("floor", (0.3, 0.22, 0.15), (0.36, 0.27, 0.18), 1.5, 0.5, 0.1), 0)
    laptop(0.36, 0.12, 0.7675, screen("lapscr", "scr_r05b.png", 0.9), alu, keycap, 112)
    # phone with report
    if os.environ.get("NOPHONE") != "1":
        ph = plain("phbody", (0.02, 0.02, 0.025), 0.25, 0.3)
        box((-0.12, -0.16, 0.7735), (0.075, 0.155, 0.008), ph, 0.004)
        plane((-0.12, -0.16, 0.7778), 0.068, 0.146, screen("phs", "phone.png", 0.75))
    mug(-0.4, 0.0, 0.7675, plain("mug", (0.9, 0.9, 0.88), 0.25), plain("cof", (0.08, 0.04, 0.02), 0.05))
    o = box((0.0, 0.2, 0.774), (0.17, 0.23, 0.012), noisy("nb", (0.1, 0.18, 0.32), (0.12, 0.2, 0.35), 20, 0.7, 0.05), 0.003); o.rotation_euler[2] = 0.15
    sun((math.radians(62), 0, math.radians(150)), 3.5, (1.0, 0.82, 0.62))
    cam((-0.35, -0.95, 1.3), (0.05, 0.02, 0.8), 34, 3.5)


def team():
    hdri("apartment.exr", 0.9, 120)
    desk = wood("table", (0.55, 0.42, 0.28), (0.63, 0.49, 0.33), 4, 0.35, 0.2)
    alu = plain("alu", (0.62, 0.62, 0.64), 0.32, 1.0); keycap = plain("kc", (0.05, 0.05, 0.055), 0.5)
    box((0, 0, 0.74), (2.4, 1.0, 0.035), desk, 0.008)
    for lx in (-1.12, 1.12):
        for ly in (-0.44, 0.44):
            box((lx, ly, 0.36), (0.05, 0.05, 0.72), plain("leg", (0.12, 0.12, 0.12), 0.4, 0.8), 0.005)
    box((0, 0, -0.05), (10, 10, 0.1), panels("carpet", (0.25, 0.26, 0.28), (0.24, 0.25, 0.27), (0.22, 0.23, 0.25), 0.5, 0.5, 0.95), 0)
    box((0, 2.5, 1.5), (10, 0.1, 3), noisy("wall", (0.8, 0.79, 0.75), (0.83, 0.82, 0.78), 2, 0.85, 0.04), 0)
    imgs = ["scr_r05a.png", "scr_r05b.png", "scr_r05d.png", "scr_r03.png"]
    fabric = noisy("fabric", (0.06, 0.07, 0.09), (0.09, 0.1, 0.12), 40, 0.9, 0.3)
    black = plain("black", (0.02, 0.02, 0.02), 0.4); chrome = plain("chrome", (0.8, 0.8, 0.82), 0.15, 1.0)
    for i, x in enumerate((-0.84, -0.28, 0.28, 0.84)):
        laptop(x, -0.2, 0.7575, screen(f"ls{i}", imgs[i], 0.9), alu, keycap, 108)
        office_chair(x, -0.95, 90, fabric, black, chrome)
    mug(-0.56, 0.25, 0.7575, plain("m1", (0.9, 0.9, 0.88), 0.25), plain("c1", (0.08, 0.04, 0.02), 0.05))
    mug(0.6, 0.28, 0.7575, plain("m2", (0.75, 0.15, 0.1), 0.3), plain("c2", (0.08, 0.04, 0.02), 0.05))
    for i in range(3):
        o = box((0.02 + i * 0.01, 0.22, 0.7585 + i * 0.001), (0.21, 0.297, 0.001), noisy("pp", (0.92, 0.92, 0.9), (0.95, 0.95, 0.93), 30, 0.85, 0.02), 0); o.rotation_euler[2] = 0.2 + i * 0.1
    sun((math.radians(60), 0, math.radians(200)), 3.0, (1.0, 0.84, 0.66))
    cam((1.55, -1.85, 1.6), (-0.1, -0.1, 0.82), 32, 4.0)


{"exterior_night": lambda: hospital(False), "exterior_dawn": lambda: hospital(True), "hallway": hallway,
 "nurse": nurse, "itdesk": itdesk, "team": team}[SCENE]()
if SCENE == "itdesk":
    bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view
    for c in ((-0.12, -0.16, 0.778), (-0.1575, -0.2375, 0.778), (-0.0825, -0.0825, 0.778)):
        v = world_to_camera_view(sc, sc.camera, Vector(c)); print("PHONE", round(v.x * 1920, 1), round((1 - v.y) * 1080, 1))
sc.render.filepath = OUT; sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print("DONE", OUT)
