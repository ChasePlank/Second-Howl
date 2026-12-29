import bpy, math, random, sys
from mathutils import Vector
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def srgb(h):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i+2], 16) / 255) for i in (0, 2, 4)) + (1.0,)

mats = {}
def mat(h, rough=0.55, metal=0.0, emit=0.0):
    k = (h, rough, metal, emit)
    if k not in mats:
        m = bpy.data.materials.new(h)
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = srgb(h)
        b.inputs["Roughness"].default_value = rough
        b.inputs["Metallic"].default_value = metal
        if emit:
            b.inputs["Emission Color"].default_value = srgb(h)
            b.inputs["Emission Strength"].default_value = emit
        if not emit and metal < 0.5:
            textured(m, b, h, rough)
        mats[k] = m
    return mats[k]

WOOD = {"b5763f", "6e4426", "c98a4c", "8a5a34"}
STONE = {"e6cfa6", "c99a6b", "ead9b8", "d9c29a", "cdb187", "ecd3a4"}
def textured(m, b, h, rough):
    nt = m.node_tree; N = nt.nodes; L = nt.links
    tc = N.new("ShaderNodeNewGeometry")
    if h in {"d9c29a", "cdb187", "ecd3a4"}:
        vn = N.new("ShaderNodeTexNoise"); vn.inputs["Scale"].default_value = 1.1
        vn.inputs["Detail"].default_value = 9; vn.inputs["Distortion"].default_value = 2.6
        L.new(tc.outputs["Position"], vn.inputs["Vector"])
        r = N.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; base = srgb(h)
        e[0].position = 0.40; e[0].color = base
        e[1].position = 0.62; e[1].color = base
        mid = r.color_ramp.elements.new(0.50); mid.color = tuple(c*0.55 for c in base[:3]) + (1,)
        hi = r.color_ramp.elements.new(0.57); hi.color = tuple(min(1, c*1.35) for c in base[:3]) + (1,)
        L.new(vn.outputs["Fac"], r.inputs["Fac"]); L.new(r.outputs["Color"], b.inputs["Base Color"])
        return
    mp = N.new("ShaderNodeMapping")
    L.new(tc.outputs["Position"], mp.inputs["Vector"])
    wood = h in WOOD
    mp.inputs["Scale"].default_value = (1.2, 1.2, 14) if wood else (1, 1, 1)
    no = N.new("ShaderNodeTexNoise")
    no.inputs["Scale"].default_value = 2.2 if wood else (1.6 if h in STONE else 3.0)
    no.inputs["Detail"].default_value = 7; no.inputs["Roughness"].default_value = 0.65
    L.new(mp.outputs["Vector"], no.inputs["Vector"])
    rmp = N.new("ShaderNodeValToRGB")
    base = srgb(h); spread = 0.34 if wood else (0.2 if h in STONE else 0.1)
    rmp.color_ramp.elements[0].position = 0.32
    rmp.color_ramp.elements[0].color = tuple(c*(1-spread) for c in base[:3]) + (1,)
    rmp.color_ramp.elements[1].position = 0.7
    rmp.color_ramp.elements[1].color = tuple(min(1, c*(1+spread*0.6)) for c in base[:3]) + (1,)
    L.new(no.outputs["Fac"], rmp.inputs["Fac"])
    L.new(rmp.outputs["Color"], b.inputs["Base Color"])
    if rough > 0.3:
        bu = N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = 0.25; bu.inputs["Distance"].default_value = 0.05
        L.new(no.outputs["Fac"], bu.inputs["Height"]); L.new(bu.outputs["Normal"], b.inputs["Normal"])

def finish(o, m, bevel=0.0, smooth=True):
    o.data.materials.append(m)
    if bevel:
        md = o.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 3
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
        o.data.set_sharp_from_angle(angle=math.radians(40))
    return o

def mesh(name, verts, faces, m, bevel=0.0):
    d = bpy.data.meshes.new(name); d.from_pydata(verts, [], faces); d.update()
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o)
    return finish(o, m, bevel)

def box(x, y, z, sx, sy, sz, m, bevel=0.03, rot=0.0):
    v = [(a*sx/2, b*sy/2, c*sz/2) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    f = [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)]
    o = mesh("box", v, f, m, bevel); o.location = (x, y, z); o.rotation_euler.z = rot
    return o

def cyl(x, y, z, r, h, m, bevel=0.02, n=48, r2=None):
    r2 = r if r2 is None else r2
    v = [(math.cos(2*math.pi*i/n)*r, math.sin(2*math.pi*i/n)*r, -h/2) for i in range(n)]
    v += [(math.cos(2*math.pi*i/n)*r2, math.sin(2*math.pi*i/n)*r2, h/2) for i in range(n)]
    f = [(i, (i+1) % n, (i+1) % n + n, i+n) for i in range(n)]
    f += [tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))]
    o = mesh("cyl", v, f, m, bevel); o.location = (x, y, z)
    return o

def arc(cx, cy, r_in, r_out, z0, z1, a0, a1, m, bevel=0.04, n=64):
    v = []; f = []
    for i in range(n+1):
        a = math.radians(a0 + (a1-a0)*i/n)
        for r, z in ((r_in, z0), (r_out, z0), (r_out, z1), (r_in, z1)):
            v.append((cx + math.cos(a)*r, cy + math.sin(a)*r, z))
    for i in range(n):
        b = i*4
        for j in range(4):
            f.append((b+j, b+4+j, b+4+(j+1) % 4, b+(j+1) % 4))
    f += [(0,1,2,3), (n*4+3, n*4+2, n*4+1, n*4)]
    return mesh("arc", v, f, m, bevel)

def ball(x, y, z, r, m, sx=1, sy=1, sz=1, sub=3):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    d = bpy.data.meshes.new("ball"); bm.to_mesh(d); bm.free()
    o = bpy.data.objects.new("ball", d); sc.collection.objects.link(o)
    o.location = (x, y, z); o.scale = (sx, sy, sz)
    return finish(o, m)

def leaf(base, yaw, pitch, length, width, m):
    n = 10; v = []; f = []
    d = Vector((math.cos(yaw)*math.cos(pitch), math.sin(yaw)*math.cos(pitch), math.sin(pitch)))
    side = Vector((-math.sin(yaw), math.cos(yaw), 0))
    for i in range(n+1):
        t = i/n
        c = Vector(base) + d*length*t + Vector((0, 0, -0.55*length*t*t))
        w = width*math.sin(math.pi*min(0.96, t*0.9+0.05))
        v += [c - side*w, c + Vector((0, 0, w*0.35)), c + side*w]
    for i in range(n):
        b = i*3
        f += [(b, b+1, b+4, b+3), (b+1, b+2, b+5, b+4)]
    mesh("leaf", v, f, m)

def plant(x, y, s):
    cyl(x, y, 0.35*s, 0.32*s, 0.7*s, mat("c4603a", 0.6), 0.04, r2=0.45*s)
    greens = ["3f9a52", "57b35a", "2f7f4a"]
    for i in range(46):
        leaf((x, y, (0.7 + random.random()*0.5)*s), random.uniform(0, 6.28), random.uniform(0.35, 1.35),
             random.uniform(0.8, 1.5)*s, random.uniform(0.12, 0.2)*s, mat(random.choice(greens), 0.45))

# ---- floor: big polished tiles with an inlaid ring around the desk
for i in range(-10, 10):
    for j in range(-9, 9):
        c = "d9c29a" if (i+j) % 2 else "cdb187"
        box(i*1.4+0.7, j*1.4+0.7, -0.1, 1.385, 1.385, 0.2, mat(c, 0.16), 0.008)
box(0, 0, -0.16, 30, 30, 0.2, mat("8f7450"), 0)
arc(0, 4.4, 4.0, 4.35, 0.0, 0.006, 180, 360, mat("2f6f9e", 0.16), 0)
arc(0, 4.4, 4.5, 4.62, 0.0, 0.007, 180, 360, mat("e0a43a", 0.25, 0.6), 0)

# ---- the big round reception desk
DY = 4.4
wood, dark, top = mat("b5763f", 0.35), mat("6e4426", 0.4), mat("ecd3a4", 0.2)
arc(0, DY, 2.45, 2.85, 0.0, 0.16, 192, 348, dark)
arc(0, DY, 2.5, 2.8, 0.16, 1.16, 192, 348, wood)
arc(0, DY, 2.38, 2.98, 1.16, 1.30, 189, 351, top, 0.06)
arc(0, DY, 2.8, 2.83, 0.92, 0.99, 192, 348, mat("e8b04a", 0.25, 0.8), 0.01)
for k in range(9):
    a0 = 196 + k*16.5
    arc(0, DY, 2.79, 2.845, 0.28, 0.82, a0, a0+13, mat("c98a4c", 0.35), 0.02, n=12)
# plain gold shield on the front
def shield(x, y, z, s, m):
    pts = [(-0.5, 0.45), (0, 0.58), (0.5, 0.45), (0.45, -0.1), (0, -0.6), (-0.45, -0.1)]
    n = len(pts)
    v = [(x+px*s, y, z+pz*s) for px, pz in pts] + [(x+px*s, y+0.09, z+pz*s) for px, pz in pts]
    f = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))] + [(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)]
    mesh("shield", v, f, m, 0.025)
shield(0, DY-2.93, 0.62, 0.62, mat("f0b83e", 0.22, 0.85))
shield(0, DY-2.955, 0.62, 0.36, mat("2f6f9e", 0.3, 0.4))
# monitors and clutter on the desk
for x, rz in ((-1.35, -0.45), (1.2, 0.4)):
    yy = DY - math.sqrt(2.65**2 - x*x)
    cyl(x, yy, 1.33, 0.16, 0.05, mat("3a4756", 0.4, 0.5))
    box(x, yy, 1.45, 0.07, 0.07, 0.22, mat("3a4756", 0.4, 0.5), 0.01)
    box(x, yy, 1.76, 0.72, 0.06, 0.46, mat("3a4756", 0.3, 0.5), 0.03, rz)
for x, c in ((-0.55, "d9534f"), (-0.4, "4a90c8"), (2.0, "e9a23b")):
    yy = DY - math.sqrt(2.68**2 - x*x)
    cyl(x, yy, 1.40, 0.07, 0.17, mat(c, 0.3), 0.015)
for k in range(5):
    box(0.45, DY-2.62, 1.315+k*0.018, 0.42, 0.3, 0.016, mat("f4f0e6", 0.8), 0.003, random.uniform(-0.15, 0.15))

# ---- back wall: warm stone, a tall arched hallway and two doors
BY = 8.4
WALL = box(0, BY+0.3, 4.2, 26, 0.5, 8.6, mat("e6cfa6", 0.8), 0)
for sx in (-1, 1): box(sx*7.25, BY, 0.55, 11.5, 0.14, 1.1, mat("2f6f9e", 0.55), 0.03)
for sx in (-1, 1): box(sx*7.25, BY-0.03, 1.13, 11.5, 0.18, 0.09, mat("e8b04a", 0.3, 0.7), 0.02)

def arch(x, width, height, inner, trim):
    r = width/2; n = 32
    pts = [(-r, 0)] + [(-math.cos(math.pi*i/n)*r, height + math.sin(math.pi*i/n)*r) for i in range(n+1)] + [(r, 0)]
    mesh("hole", [(x+px, BY-0.06, pz) for px, pz in pts], [tuple(range(len(pts)))], inner)
    for i in range(len(pts)-1):
        (ax, az), (bx, bz) = pts[i], pts[i+1]
        L = math.hypot(bx-ax, bz-az)
        o = box(x+(ax+bx)/2, BY-0.12, (az+bz)/2, L+0.06, 0.24, 0.24, trim, 0.05)
        o.rotation_euler.y = -math.atan2(bz-az, bx-ax)

stone = mat("c99a6b", 0.6)
arch_pts = [(-1.5, 0)] + [(-math.cos(math.pi*i/32)*1.5, 2.5 + math.sin(math.pi*i/32)*1.5) for i in range(33)] + [(1.5, 0)]
for (ax, az), (bx, bz) in zip(arch_pts, arch_pts[1:]):
    o = box((ax+bx)/2, BY-0.12, (az+bz)/2, math.hypot(bx-ax, bz-az)+0.06, 0.24, 0.24, stone, 0.05)
    o.rotation_euler.y = -math.atan2(bz-az, bx-ax)
for x in (-5.6, 5.6):
    arch(x, 1.7, 2.0, mat("8a5a34", 0.45), stone)
    ball(x+0.45, BY-0.2, 1.15, 0.08, mat("f0b83e", 0.2, 0.9))
    box(x, BY-0.1, 2.0, 1.05, 0.05, 0.75, mat("bfe3f0", 0.15, 0.2), 0.04)

# bulletin board and clock
box(-3.2, BY-0.1, 2.35, 2.1, 0.12, 1.45, mat("8a5a34", 0.5), 0.04)
box(-3.2, BY-0.17, 2.35, 1.92, 0.05, 1.27, mat("b98a5a", 0.95), 0.01)
for i in range(4):
    for j in range(3):
        box(-3.9+i*0.47+random.uniform(-.04, .04), BY-0.21, 1.97+j*0.39, 0.34, 0.02, 0.3,
            mat(random.choice(["f6f1e4", "f6f1e4", "f3d97a", "a9d4ea", "f2b0a0"]), 0.8), 0.004)
c = cyl(3.2, BY-0.12, 2.75, 0.62, 0.14, mat("e8b04a", 0.25, 0.8), 0.04); c.rotation_euler.x = math.pi/2
c = cyl(3.2, BY-0.2, 2.75, 0.52, 0.06, mat("fbf7ea", 0.5), 0.01); c.rotation_euler.x = math.pi/2
box(3.2, BY-0.25, 2.92, 0.05, 0.02, 0.36, mat("2a3240"), 0.008)
box(3.33, BY-0.25, 2.75, 0.28, 0.02, 0.05, mat("2a3240"), 0.008)

# ---- upper floor walkway with railing
box(0, BY-0.55, 4.45, 26, 1.3, 0.34, mat("b5763f", 0.45), 0.08)
box(0, BY-1.15, 5.45, 26, 0.12, 0.12, mat("e8b04a", 0.25, 0.8), 0.04)
for i in range(-30, 31):
    cyl(i*0.36, BY-1.15, 5.02, 0.035, 0.82, mat("3a5670", 0.4, 0.5), 0, 10)
for x in (-6, -3, 0, 3, 6):
    box(x, BY+0.04, 5.75, 1.45, 0.1, 2.35, mat("c99a6b", 0.6), 0.25)
    box(x, BY-0.03, 5.7, 1.15, 0.08, 2.15, mat("8a5a34", 0.45), 0.08)
    box(x, BY-0.09, 6.15, 0.7, 0.04, 0.75, mat("f6e3b0", 0.5, 0, 0.25), 0.05)
    ball(x+0.38, BY-0.13, 5.45, 0.07, mat("f0b83e", 0.2, 0.9))
# round banners, one each side
for x in (-4.45, 4.45):
    box(x, BY-1.28, 3.5, 0.95, 0.05, 1.6, mat("2f6f9e", 0.7), 0.02)
    shield(x, BY-1.36, 3.7, 0.55, mat("f0b83e", 0.25, 0.8))
    box(x, BY-1.28, 4.33, 1.15, 0.09, 0.09, mat("e8b04a", 0.25, 0.8), 0.02)

# ---- columns, plants, benches, lamps
for x in (-7.4, 7.4):
    for y in (3.6, 7.6):
        cyl(x, y, 2.3, 0.46, 4.6, mat("ead9b8", 0.5), 0.02)
        cyl(x, y, 0.22, 0.62, 0.44, mat("c99a6b", 0.55), 0.06)
        cyl(x, y, 4.3, 0.62, 0.36, mat("c99a6b", 0.55), 0.06)
    box(x, 3.0, 4.6, 1.4, 11, 0.4, mat("b5763f", 0.45), 0.08)
plant(-4.3, 6.9, 1.25); plant(4.3, 6.9, 1.25); plant(-6.1, 3.3, 1.45); plant(6.1, 3.3, 1.45)
for x in (-6.2, 6.2):
    box(x, 5.4, 0.52, 0.75, 2.2, 0.18, mat("d9534f", 0.6), 0.08)
    box(x+(-0.34 if x < 0 else 0.34), 5.4, 0.95, 0.18, 2.2, 0.7, mat("d9534f", 0.6), 0.08)
    for dy in (-0.9, 0.9):
        box(x, 5.4+dy, 0.22, 0.6, 0.12, 0.44, mat("6e4426", 0.4), 0.03)
for x in (-3.0, 0, 3.0):
    cyl(x, 5.2, 6.0, 0.02, 3.2, mat("3a4756", 0.4, 0.6), 0, 8)
    cyl(x, 5.2, 4.35, 0.42, 0.32, mat("2f6f9e", 0.3, 0.3), 0.05, r2=0.12)
    ball(x, 5.2, 4.16, 0.17, mat("ffe3a8", 0.5, 0, 6.0))
    L = bpy.data.lights.new("l", "POINT"); L.energy = 45; L.color = (1.0, 0.78, 0.5); L.shadow_soft_size = 0.3
    o = bpy.data.objects.new("l", L); o.location = (x, 5.2, 3.95); sc.collection.objects.link(o)

# ---- the entrance wall of windows is BEHIND the camera: only its sunlight shows
def area(x, y, z, target, energy, color, sx, sy):
    L = bpy.data.lights.new("a", "AREA"); L.shape = "RECTANGLE"; L.size = sx; L.size_y = sy
    L.energy = energy; L.color = color
    o = bpy.data.objects.new("a", L); o.location = (x, y, z); sc.collection.objects.link(o)
    o.rotation_euler = (Vector(target) - Vector((x, y, z))).to_track_quat("-Z", "Y").to_euler()
    return o
# window frames, out of view, so the sun falls across the floor in panes
FY = -10.0
for i in range(-7, 8):
    box(i*1.7, FY, 4.5, 0.42, 0.15, 9.5, mat("2a3240"), 0)
for z in (0.1, 3.0, 6.0, 9.0):
    box(0, FY, z, 24, 0.15, 0.45, mat("2a3240"), 0)
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 3.2; sun.color = (1.0, 0.9, 0.72); sun.angle = math.radians(1.5)
so = bpy.data.objects.new("sun", sun); sc.collection.objects.link(so)
so.rotation_euler = Vector((0.3, 0.85, -0.43)).normalized().to_track_quat("-Z", "Y").to_euler()
area(0, -8.5, 5.5, (0, 5, 1.5), 230, (0.82, 0.9, 1.0), 12, 6)
area(0, 2.0, 8.5, (0, 4, 0), 110, (1.0, 0.95, 0.88), 9, 5)


gold = mat("e8b04a", 0.28, 0.8); blue = mat("2f6f9e", 0.5); cream = mat("f6f1e4", 0.7)
ink = mat("3a4756", 0.45, 0.4); brown = mat("8a5a34", 0.45); tan = mat("c99a6b", 0.6)

def lines(x, y, z, w, n, gap, m):
    for i in range(n):
        ww = w*random.uniform(0.55, 1.0)
        box(x-(w-ww)/2, y, z-i*gap, ww, 0.008, gap*0.32, m, 0)

# cut the hallway and side doorways out of the back wall
wall = WALL
def cutter(x, w, h):
    r = w/2; n = 24
    pts = [(-r, -0.2)] + [(-math.cos(math.pi*i/n)*r, h + math.sin(math.pi*i/n)*r) for i in range(n+1)] + [(r, -0.2)]
    k = len(pts)
    v = [(x+px, BY-0.6, pz) for px, pz in pts] + [(x+px, BY+1.0, pz) for px, pz in pts]
    f = [tuple(range(k)), tuple(range(2*k-1, k-1, -1))] + [(i, i+k, (i+1) % k+k, (i+1) % k) for i in range(k)]
    d = bpy.data.meshes.new("cut"); d.from_pydata(v, [], f); d.update()
    import bmesh
    bm = bmesh.new(); bm.from_mesh(d); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(d); bm.free()
    o = bpy.data.objects.new("cut", d); sc.collection.objects.link(o); o.hide_render = True
    md = wall.modifiers.new("cut", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = o; md.solver = "EXACT"
cutter(0, 2.9, 2.5)

# the hallway behind the arch, running away from the lobby
for i in range(-2, 2):
    for j in range(8):
        box(i*0.75+0.375, BY+0.6+j*0.75, -0.02, 0.73, 0.73, 0.06, mat("d9c29a" if (i+j) % 2 else "cdb187", 0.16), 0.006)
for sx in (-1.55, 1.55):
    box(sx, BY+3.4, 2.0, 0.12, 6.0, 4.0, mat("e6cfa6", 0.8), 0)
    box(sx*0.955, BY+3.4, 0.55, 0.05, 6.0, 1.1, blue, 0.01)
    for j in range(3):
        yy = BY+1.3+j*1.7
        box(sx*0.945, yy, 1.12, 0.06, 0.85, 2.15, brown, 0.03)
        box(sx*0.915, yy, 1.6, 0.03, 0.5, 0.6, mat("bfe3f0", 0.2, 0, 0.5), 0.02)
box(0, BY+6.4, 2.0, 3.2, 0.12, 4.2, mat("e6cfa6", 0.8), 0)
box(0, BY+6.3, 1.9, 1.5, 0.08, 2.4, mat("9fd0e6", 0.3, 0, 1.2), 0.05)
for dx in (-0.38, 0.38):
    box(dx, BY+6.22, 1.9, 0.07, 0.04, 2.4, brown, 0.01)
box(0, BY+3.4, 3.95, 3.2, 6.0, 0.12, mat("ead9b8", 0.7), 0)
for j in range(3):
    ball(0, BY+1.4+j*1.8, 3.82, 0.14, mat("ffe3a8", 0.5, 0, 7.0), sz=0.5)
box(0, BY+0.9, 3.28, 1.5, 0.08, 0.42, ink, 0.05)
lines(0, BY+0.84, 3.34, 1.1, 2, 0.13, cream)

# stone blocks round the big arch, and wall panelling either side
for i in range(13):
    a = math.pi*i/12
    o = box(-math.cos(a)*1.78, BY-0.16, 2.5+math.sin(a)*1.78, 0.34, 0.2, 0.36, mat("ead9b8" if i % 2 else "c99a6b", 0.65), 0.05)
    o.rotation_euler.y = a - math.pi/2
box(0, BY-0.24, 4.14, 0.34, 0.2, 0.34, gold, 0.07)
for sx in (-1, 1):
    for k in range(5):
        box(sx*1.78, BY-0.14, 0.25+k*0.5, 0.38 if k % 2 else 0.3, 0.2, 0.46, mat("ead9b8" if k % 2 else "c99a6b", 0.65), 0.05)
for i in range(-22, 23):
    x = i*0.45
    if abs(x) > 2.1 and not 4.6 < abs(x) < 6.6:
        box(x, BY-0.09, 0.56, 0.32, 0.05, 0.76, mat("3f83b3", 0.55), 0.03)
box(0, BY-0.05, 0.06, 26, 0.2, 0.12, brown, 0.02) if False else None
for x in (-7.0, -4.55, -2.2, 2.2, 4.55, 7.0):
    box(x, BY-0.1, 2.3, 0.13, 0.1, 2.3, tan, 0.04)
    box(x, BY-0.12, 3.5, 0.28, 0.14, 0.12, gold, 0.03)
for i in range(-40, 41):
    box(i*0.3, BY-0.12, 4.17, 0.15, 0.12, 0.16, tan, 0.02)

# wall lamps
for x in (-4.45, 4.45, -2.2, 2.2):
    box(x, BY-0.2, 2.55, 0.16, 0.14, 0.3, gold, 0.05)
    ball(x, BY-0.34, 2.82, 0.14, mat("ffe3a8", 0.5, 0, 3.0), sz=1.2)
    cyl(x, BY-0.34, 2.66, 0.11, 0.07, gold, 0.02)

# posters and a framed city plan
def poster(x, z, w, h, c, mark):
    box(x, BY-0.1, z, w, 0.06, h, brown, 0.02)
    box(x, BY-0.14, z, w-0.1, 0.02, h-0.1, cream, 0.005)
    box(x, BY-0.155, z+h*0.14, w-0.22, 0.01, h*0.45, mat(c, 0.7), 0)
    ball(x, BY-0.17, z+h*0.14, w*0.14, mat(mark, 0.6), sy=0.12)
    lines(x, BY-0.155, z-h*0.18, w-0.24, 3, h*0.08, ink)
poster(-4.05, 1.85, 0.62, 0.9, "4a90c8", "f3d97a")
poster(2.75, 1.7, 0.6, 0.85, "d9534f", "f6f1e4")
poster(3.55, 1.7, 0.6, 0.85, "57b35a", "f3d97a")
for i in range(12):   # clock marks
    a = 2*math.pi*i/12
    box(3.2+math.sin(a)*0.42, BY-0.25, 2.75+math.cos(a)*0.42, 0.04, 0.02, 0.04, ink, 0.008)
for i in range(4):    # writing and pins on the notices
    for j in range(3):
        lines(-3.9+i*0.47, BY-0.23, 2.03+j*0.39, 0.25, 3, 0.065, mat("5a6472", 0.8))
        ball(-3.9+i*0.47, BY-0.25, 2.09+j*0.39, 0.028, mat(random.choice(["d9534f", "2f6f9e", "57b35a"]), 0.3))
box(-3.2, BY-0.12, 3.2, 1.5, 0.08, 0.28, ink, 0.04); lines(-3.2, BY-0.17, 3.23, 1.1, 2, 0.09, cream)

# side doors
for x in (-5.6, 5.6):
    for dz in (0.55, 1.35):
        box(x, BY-0.1, dz, 1.15, 0.05, 0.6, mat("9c6a40", 0.45), 0.05)
    box(x, BY-0.14, 2.0, 0.05, 0.03, 0.75, brown, 0.005)
    box(x, BY-0.22, 3.2, 0.9, 0.08, 0.24, ink, 0.04); lines(x, BY-0.27, 3.22, 0.6, 2, 0.08, cream)

# the desk: brass studs, trim, lamps, phone, folders, bell, sign
for i in range(33):
    a = math.radians(194 + i*4.75)
    for z in (0.21, 1.11):
        ball(math.cos(a)*2.83, DY+math.sin(a)*2.83, z, 0.026, gold, sub=2)
for k in range(10):
    a = math.radians(194.5 + k*16.5)
    o = box(math.cos(a)*2.83, DY+math.sin(a)*2.83, 0.66, 0.09, 0.09, 0.96, mat("6e4426", 0.4), 0.025, a)
for x in (-2.0, 1.75):
    yy = DY - math.sqrt(2.66**2 - x*x)
    cyl(x, yy, 1.32, 0.13, 0.04, gold); cyl(x, yy, 1.50, 0.022, 0.34, gold, 0)
    cyl(x, yy, 1.70, 0.17, 0.15, mat("2f8a62", 0.25, 0.2), 0.04, r2=0.07)
    ball(x, yy, 1.62, 0.06, mat("ffe3a8", 0.5, 0, 5.0))
x = -0.95; yy = DY - math.sqrt(2.66**2 - x*x)
box(x, yy, 1.345, 0.3, 0.24, 0.09, ink, 0.035); box(x, yy-0.02, 1.43, 0.34, 0.08, 0.06, ink, 0.03)
for k, c in enumerate(["e9a23b", "d9534f", "4a90c8", "e9a23b"]):
    box(-1.72, DY - math.sqrt(2.66**2 - 1.72**2), 1.32+k*0.032, 0.34, 0.26, 0.028, mat(c, 0.7), 0.005, random.uniform(-0.3, 0.3))
x = 0.0; yy = DY-2.68
box(x, yy, 1.335, 0.62, 0.14, 0.07, brown, 0.015); box(x, yy-0.03, 1.43, 0.56, 0.04, 0.13, gold, 0.015)
lines(x, yy-0.056, 1.45, 0.4, 2, 0.04, ink)
ball(0.95, DY-2.56, 1.35, 0.085, gold, sz=0.65); ball(0.95, DY-2.56, 1.42, 0.022, ink)

# queue posts and ropes
for sx in (-1, 1):
    pts = [(sx*3.35, 0.7), (sx*3.55, 2.1), (sx*3.75, 3.5)]
    for x, y in pts:
        cyl(x, y, 0.05, 0.2, 0.08, gold, 0.03); cyl(x, y, 0.55, 0.045, 0.95, gold, 0.01); ball(x, y, 1.07, 0.085, gold)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        for i in range(17):
            t = i/16
            ball(ax+(bx-ax)*t, ay+(by-ay)*t, 0.98 - 0.2*math.sin(math.pi*t), 0.05, mat("b8323a", 0.55), sub=2)

# water cooler and bin
cyl(-4.75, 7.7, 0.55, 0.3, 1.1, cream, 0.08); cyl(-4.75, 7.7, 1.4, 0.24, 0.58, mat("7fc4e8", 0.1), 0.09)
cyl(4.95, 7.8, 0.4, 0.27, 0.8, ink, 0.04, r2=0.32); cyl(4.95, 7.8, 0.82, 0.34, 0.06, gold, 0.02)

# columns: flutes and collars
for x in (-7.4, 7.4):
    for y in (3.6, 7.6):
        for i in range(14):
            a = 2*math.pi*i/14
            cyl(x+math.cos(a)*0.46, y+math.sin(a)*0.46, 2.3, 0.04, 3.5, mat("dcc59c", 0.55), 0.01, 10)
        for z in (0.5, 4.05):
            cyl(x, y, z, 0.55, 0.1, gold, 0.03)

# balcony: posts, hanging vines and plaques between the doors
for x in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5):
    box(x, BY-1.15, 5.05, 0.16, 0.16, 0.95, brown, 0.04); ball(x, BY-1.15, 5.62, 0.11, gold)
    box(x, BY-0.08, 5.9, 0.42, 0.08, 0.55, gold, 0.06); box(x, BY-0.13, 5.9, 0.3, 0.03, 0.42, blue, 0.03)
for x in (-6.6, -2.6, 2.6, 6.6):
    box(x, BY-1.2, 4.72, 0.85, 0.28, 0.22, mat("c4603a", 0.6), 0.06)
    for i in range(34):
        leaf((x+random.uniform(-0.38, 0.38), BY-1.28, 4.82), random.uniform(3.6, 5.8), random.uniform(-0.3, 0.9),
             random.uniform(0.25, 0.6), 0.07, mat(random.choice(["3f9a52", "57b35a", "2f7f4a"]), 0.45))
# bench cushions
for x in (-6.2, 6.2):
    for dy, c in ((-0.6, "f3c55a"), (0.55, "4a90c8")):
        ball(x, 5.4+dy, 0.82, 0.26, mat(c, 0.8), sx=0.75, sy=1.1, sz=0.85)

def torus(x, y, z, R, r, m, rx=0.0):
    nu, nv = 40, 10; v = []; f = []
    for i in range(nu):
        a = 2*math.pi*i/nu
        for j in range(nv):
            b = 2*math.pi*j/nv
            v.append(((R+r*math.cos(b))*math.cos(a), (R+r*math.cos(b))*math.sin(a), r*math.sin(b)))
    for i in range(nu):
        for j in range(nv):
            f.append((i*nv+j, ((i+1) % nu)*nv+j, ((i+1) % nu)*nv+(j+1) % nv, i*nv+(j+1) % nv))
    o = mesh("torus", v, f, m); o.location = (x, y, z); o.rotation_euler.x = rx
    return o

# ---- upstairs: replace the doors with open offices full of shelves
for o in list(sc.collection.objects):
    if o.name.startswith(("box", "ball")) and abs(o.location.y-BY) < 0.3 and 4.9 < o.location.z < 7.2:
        x = o.location.x
        if any(abs(x-c) < 0.8 for c in (-6, -3, 0, 3, 6)):
            bpy.data.objects.remove(o, do_unlink=True)
BOOKS = ["a6403a", "2f6f9e", "3f7a55", "d9a23b", "6d4c8c", "c96f3b", "e8e0c8", "35586e"]
def books(x0, x1, y, z, hmax):
    x = x0
    while x < x1:
        w = random.uniform(0.035, 0.085); h = random.uniform(hmax*0.62, hmax)
        lean = random.uniform(-0.25, 0.25) if random.random() < 0.07 else 0
        o = box(x+w/2, y, z+h/2, w*0.9, 0.18, h, mat(random.choice(BOOKS), 0.6), 0.008)
        o.rotation_euler.y = lean
        if random.random() < 0.6:
            box(x+w/2, y-0.095, z+h*0.78, w*0.8, 0.006, h*0.07, mat("e8b04a", 0.3, 0.8), 0)
        x += w + (0.12 if lean else 0.004)
for cx in (-6, -3, 0, 3, 6):
    cutter_x = cx
    r = 0.78; pts = [(-r, 4.62)] + [(-math.cos(math.pi*i/20)*r, 6.0 + math.sin(math.pi*i/20)*r) for i in range(21)] + [(r, 4.62)]
    k = len(pts)
    v = [(cx+px, BY-0.6, pz) for px, pz in pts] + [(cx+px, BY+1.0, pz) for px, pz in pts]
    f = [tuple(range(k)), tuple(range(2*k-1, k-1, -1))] + [(i, i+k, (i+1) % k+k, (i+1) % k) for i in range(k)]
    d = bpy.data.meshes.new("cut2"); d.from_pydata(v, [], f); d.update()
    import bmesh
    bm = bmesh.new(); bm.from_mesh(d); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(d); bm.free()
    o = bpy.data.objects.new("cut2", d); sc.collection.objects.link(o); o.hide_render = True
    md = WALL.modifiers.new("c2", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = o; md.solver = "EXACT"
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        t = box(cx+(ax+bx)/2, BY-0.1, (az+bz)/2, math.hypot(bx-ax, bz-az)+0.05, 0.2, 0.15, mat("c99a6b", 0.6), 0.04)
        t.rotation_euler.y = -math.atan2(bz-az, bx-ax)
    box(cx, BY+1.55, 5.7, 1.9, 0.1, 2.6, mat(random.choice(["5d8aa8", "7a9e7e", "b8785a"]), 0.8), 0)
    box(cx, BY+1.0, 4.55, 1.9, 1.2, 0.1, mat("8a5a34", 0.5), 0)
    for zz in (4.95, 5.45, 5.95):
        box(cx, BY+1.38, zz-0.035, 1.55, 0.28, 0.05, mat("6e4426", 0.45), 0.008)
        books(cx-0.74, cx+0.74, BY+1.34, zz, 0.4)
    for sx in (-0.79, 0.79):
        box(cx+sx, BY+1.36, 5.6, 0.07, 0.32, 1.9, mat("6e4426", 0.45), 0.012)
    ball(cx, BY+0.55, 6.5, 0.11, mat("ffe3a8", 0.5, 0, 9.0))
    cyl(cx, BY+0.55, 6.72, 0.015, 0.36, ink, 0, 8)
    cyl(cx+0.45, BY+0.6, 4.72, 0.09, 0.24, mat("c4603a", 0.6), 0.02)
    for i in range(14):
        leaf((cx+0.45, BY+0.6, 4.84), random.uniform(0, 6.28), random.uniform(0.6, 1.3), 0.32, 0.07, mat("3f9a52", 0.45))

# ---- ashlar stonework over the whole back wall
def clear_of_openings(x, z, w):
    if z < 4.3:
        if abs(x) < 2.05+w/2 and z < 4.2: return False
        if any(abs(x-c) < 1.05+w/2 for c in (-5.6, 5.6)) and z < 3.1: return False
    else:
        if any(abs(x-c) < 0.86+w/2 for c in (-6, -3, 0, 3, 6)) and z < 6.95: return False
    return True
shades = ["e6cfa6", "ead9b8", "dcc193", "e2c89e", "d6b98c"]
z = 1.3; row = 0
while z < 8.0:
    x = -10.0 - (row % 2)*0.35
    while x < 10.0:
        w = random.uniform(0.55, 0.95)
        if clear_of_openings(x+w/2, z, w) and not 4.1 < z < 4.75:
            box(x+w/2, BY+0.01+random.uniform(-0.012, 0.012), z, w-0.035, 0.12, 0.33, mat(random.choice(shades), 0.75), 0.022)
        x += w
    z += 0.365; row += 1

# ---- raised wainscot panels with inner frames
for i in range(-20, 21):
    x = i*0.45
    if abs(x) > 2.1 and not 4.6 < abs(x) < 6.6:
        for dz in (0.2, 0.92):
            box(x, BY-0.13, dz, 0.26, 0.03, 0.035, gold, 0.008)
        for dx in (-0.12, 0.12):
            box(x+dx, BY-0.13, 0.56, 0.035, 0.03, 0.72, gold, 0.008)

# ---- mosaic medallion set into the floor in front of the desk
cols = ["2f6f9e", "3f83b3", "e8b04a", "f6f1e4", "c4603a", "7fc4e8"]
for ring in range(2, 27):
    rr = ring*0.095; n = max(8, int(rr*2*math.pi/0.1))
    band = ring // 3
    for i in range(n):
        a = 2*math.pi*i/n
        c = cols[(band + (1 if (int(a/(2*math.pi)*12) % 2) and ring % 6 > 2 else 0)) % len(cols)]
        o = box(math.cos(a)*rr, 0.2+math.sin(a)*rr*0.95, 0.008, 0.082, 0.082, 0.012, mat(c, 0.2), 0, a)

# ---- columns: carved capitals and ringed bases
for x in (-7.4, 7.4):
    for y in (3.6, 7.6):
        for z, R, r in ((0.5, 0.56, 0.06), (0.62, 0.5, 0.035), (3.95, 0.5, 0.035), (4.1, 0.58, 0.07)):
            torus(x, y, z, R, r, gold)
        for i in range(16):
            a = 2*math.pi*i/16
            leaf((x+math.cos(a)*0.48, y+math.sin(a)*0.48, 3.62), a, 1.25, 0.55, 0.09, mat("e8d3a8", 0.5))

# ---- desk: carved panels, drawers, papers, pens, keyboard, donuts, mugs
for k in range(9):
    a0 = 196 + k*16.5
    for z0, z1 in ((0.34, 0.37), (0.73, 0.76)):
        arc(0, DY, 2.84, 2.87, z0, z1, a0+1.2, a0+11.8, mat("6e4426", 0.4), 0.006, n=10)
    a = math.radians(a0+6.5)
    ball(math.cos(a)*2.87, DY+math.sin(a)*2.87, 0.55, 0.045, gold, sub=2)
    for dz in (0.47, 0.63):
        o = box(math.cos(a)*2.855, DY+math.sin(a)*2.855, dz, 0.02, 0.3, 0.02, gold, 0.004, a)
def on_desk(x, r=2.66):
    return DY - math.sqrt(r*r - x*x)
for x in (-1.6, -0.2, 0.75, 1.6, 2.1):
    for k in range(3):
        box(x+random.uniform(-0.1, 0.1), on_desk(x)+random.uniform(-0.08, 0.1), 1.303+k*0.004, 0.24, 0.3, 0.004,
            mat("f6f1e4", 0.85), 0, random.uniform(-0.6, 0.6))
for x in (-2.2, 0.62, 2.2):
    y = on_desk(x); cyl(x, y, 1.37, 0.065, 0.14, mat("2f6f9e", 0.35), 0.012)
    for i in range(6):
        t = cyl(x+random.uniform(-.03, .03), y+random.uniform(-.03, .03), 1.49, 0.008, 0.2, mat(random.choice(BOOKS), 0.4), 0, 8)
        t.rotation_euler = (random.uniform(-.3, .3), random.uniform(-.3, .3), 0)
for x in (-0.55, -0.4, 2.0):
    torus(x+0.08, on_desk(x, 2.68), 1.40, 0.045, 0.014, mat("f6f1e4", 0.3), math.pi/2)
x = -0.62; y = on_desk(x, 2.5)
box(x, y, 1.315, 0.5, 0.2, 0.025, ink, 0.008)
for i in range(11):
    for j in range(4):
        box(x-0.21+i*0.042, y-0.065+j*0.043, 1.333, 0.032, 0.032, 0.012, cream, 0.003)
x = 1.5; y = on_desk(x, 2.62)
box(x, y, 1.33, 0.46, 0.34, 0.06, mat("f29ab0", 0.7), 0.012)
for i, c in enumerate(["f4a9c0", "8a4a2e", "e9b25a", "f4a9c0", "e9b25a", "8a4a2e"]):
    dx = (i % 3 - 1)*0.135; dy = (i//3 - 0.5)*0.14
    torus(x+dx, y+dy, 1.385, 0.043, 0.024, mat("d99b4e", 0.6))
    torus(x+dx, y+dy, 1.398, 0.043, 0.019, mat(c, 0.25))
    for k in range(9):
        a = random.uniform(0, 6.28)
        box(x+dx+math.cos(a)*0.043, y+dy+math.sin(a)*0.043, 1.419, 0.014, 0.004, 0.004,
            mat(random.choice(["ffffff", "4a90c8", "f3d97a", "57b35a"]), 0.4), 0, random.uniform(0, 3.14))
# chair behind the desk
box(0.1, 3.0, 1.2, 0.75, 0.14, 0.85, mat("35586e", 0.5), 0.14)
for dx in (-0.4, 0.4):
    box(0.1+dx, 2.85, 1.2, 0.09, 0.45, 0.09, ink, 0.02)

# ---- scale doors: a mouse-sized one and a giraffe-sized one
def little_door(x, w, h):
    box(x, BY-0.14, h/2, w+0.09, 0.1, h+0.07, tan, 0.04)
    box(x, BY-0.2, h/2-0.01, w, 0.05, h, mat("9c6a40", 0.45), 0.02)
    ball(x+w*0.28, BY-0.25, h*0.48, max(0.02, w*0.06), gold, sub=2)
    box(x, BY-0.24, h*0.74, w*0.5, 0.02, h*0.18, mat("bfe3f0", 0.2, 0, 0.5), 0.01)
little_door(-2.55, 0.26, 0.42); little_door(2.55, 0.26, 0.42)

# ---- banner fringe and hanging cords
for x in (-4.45, 4.45):
    for i in range(17):
        cyl(x-0.44+i*0.055, BY-1.3, 2.63, 0.016, 0.16, gold, 0, 8)
    for dx in (-0.55, 0.55):
        ball(x+dx, BY-1.28, 4.33, 0.07, gold, sub=2)

# ---- files and folders stacked along the side walls
for x in (-4.9, -3.55, 3.55, 4.9):
    if abs(x) < 4: continue
for x0 in (-8.6, 8.6):
    for k in range(3):
        for zz in (0.35, 0.85, 1.35):
            box(x0+(k-1)*0.62*(1 if x0 < 0 else 1), 7.9, zz, 0.6, 0.55, 0.48, mat("7b8794", 0.4, 0.6), 0.02)
            box(x0+(k-1)*0.62, 7.6, zz+0.04, 0.2, 0.03, 0.05, gold, 0.008)
# leaves scattered fuller in the big planters
for x, y, sz in ((-4.3, 6.9, 1.25), (4.3, 6.9, 1.25), (-6.1, 3.3, 1.45), (6.1, 3.3, 1.45)):
    cyl(x, y, 0.71*sz, 0.43*sz, 0.02, mat("4a3222", 0.95), 0)
    torus(x, y, 0.7*sz, 0.45*sz, 0.04*sz, mat("d2704a", 0.5))
    for i in range(70):
        leaf((x+random.uniform(-.2, .2), y+random.uniform(-.2, .2), (0.75+random.random()*0.7)*sz),
             random.uniform(0, 6.28), random.uniform(0.1, 1.4), random.uniform(0.4, 0.95)*sz,
             random.uniform(0.07, 0.13)*sz, mat(random.choice(["3f9a52", "57b35a", "2f7f4a", "7cc45a"]), 0.4))

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = srgb("a9c9e8"); bg.inputs["Strength"].default_value = 0.3

cam = bpy.data.cameras.new("c"); cam.lens = 28; cam.shift_y = 0.0
cam.dof.use_dof = False
co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
co.location = (0, -6.0, 2.75); co.rotation_euler = (math.radians(88), 0, 0)

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
pct = int(sys.argv[-2]); sc.cycles.samples = int(sys.argv[-1])
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6
sc.render.resolution_x = 1280; sc.render.resolution_y = 720; sc.render.resolution_percentage = pct
sc.view_settings.view_transform = "Standard"
sc.render.filepath = "/tmp/bl/precinct_max.png"
bpy.ops.render.render(write_still=True)
