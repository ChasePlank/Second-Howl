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
        mats[k] = m
    return mats[k]

def finish(o, m, bevel=0.0, smooth=True):
    o.data.materials.append(m)
    if bevel:
        md = o.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 4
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
box(0, BY+0.3, 4.2, 26, 0.5, 8.6, mat("e6cfa6", 0.8), 0)
box(0, BY, 0.55, 26, 0.14, 1.1, mat("2f6f9e", 0.55), 0.03)
box(0, BY-0.03, 1.13, 26, 0.18, 0.09, mat("e8b04a", 0.3, 0.7), 0.02)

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
arch(0, 3.0, 2.5, mat("4a6f8f", 0.9), stone)
for k in range(3):   # lit hallway doors seen through the arch
    box(-0.9+k*0.9, BY-0.1, 1.05, 0.55, 0.03, 1.9, mat("8fc4de", 0.5, 0, 0.35), 0.02)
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
    box(i*1.7, FY, 4.5, 0.2, 0.15, 9.5, mat("2a3240"), 0)
for z in (0.1, 3.0, 6.0, 9.0):
    box(0, FY, z, 24, 0.15, 0.22, mat("2a3240"), 0)
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 2.3; sun.color = (1.0, 0.9, 0.72); sun.angle = math.radians(1.5)
so = bpy.data.objects.new("sun", sun); sc.collection.objects.link(so)
so.rotation_euler = Vector((0.28, 0.8, -0.52)).normalized().to_track_quat("-Z", "Y").to_euler()
area(0, -8.5, 5.5, (0, 5, 1.5), 360, (0.82, 0.9, 1.0), 12, 6)
area(0, 2.0, 8.5, (0, 4, 0), 160, (1.0, 0.95, 0.88), 9, 5)

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = srgb("a9c9e8"); bg.inputs["Strength"].default_value = 0.42

cam = bpy.data.cameras.new("c"); cam.lens = 28; cam.shift_y = 0.0
cam.dof.use_dof = False
co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
co.location = (0, -6.0, 2.75); co.rotation_euler = (math.radians(88), 0, 0)

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
pct = int(sys.argv[-2]); sc.cycles.samples = int(sys.argv[-1])
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6
sc.render.resolution_x = 1280; sc.render.resolution_y = 720; sc.render.resolution_percentage = pct
sc.view_settings.view_transform = "Standard"
sc.render.filepath = "/tmp/bl/precinct.png"
bpy.ops.render.render(write_still=True)
