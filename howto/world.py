"""The place of the GetYr ECE films: a small town at a river, at sunset. Lit windows, violet hills, warm light."""
import math, random
import bpy, bmesh
import numpy as np
from mathutils import Matrix, Vector, noise
from look import *

G = 1.676 / 2
RAIL = .62


def height(x, y):
    n = lambda s, o=0: noise.fractal(Vector((x * s + o, y * s, o)), 1, 2, 4)
    if y < 5: return -.02 + .03 * n(.4)
    d = y - 5; return max(.02, 9 * (1 - math.exp(-d / 60)) * (1 + .7 * n(.016, 3)) + .25 * n(.1, 8) * min(1, d / 8))


def build(seed=3, rail=False):
    r = random.Random(seed); b = bmesh.new(); xs = np.concatenate([np.linspace(-230, -40, 50)[:-1], np.linspace(-40, 40, 140)[:-1], np.linspace(40, 230, 50)]); ys = np.concatenate([np.linspace(-60, 5, 24)[:-1], np.linspace(5, 90, 90)[:-1], np.linspace(90, 240, 40)])
    g = [[b.verts.new((x, y, height(x, y))) for x in xs] for y in ys]
    for i in range(len(ys) - 1):
        for j in range(len(xs) - 1): b.faces.new((g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]))
    land = obj("land", b, None, smooth=True); me = land.data; me.materials.append(mat(["#7d4f63", "#96606b", "#ab7073", "#bd8078"], "ground", .35)); me.materials.append(mat(["#1f5560", "#2b6d6a", "#3c8574", "#55a07c"], "ground", .12)); me.materials.append(mat(["#256a66", "#35866f", "#54a37c"], "ground", .4))
    for p in me.polygons: y = p.center.y; p.material_index = 1 if y > 5 else 2 if y > 2.6 or y < -9 else 0
    for i, (dist, hh, col) in enumerate(((250, 26, ["#5a4a86", "#66538f", "#735c98"]), (330, 46, ["#7a5a9a", "#8a66a2", "#9a72aa"]))):   # two rows of round violet hills
        for k in range(8):
            b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=5, radius=1)
            for v in b.verts: v.co = Vector((v.co.x * 95, v.co.y * 60, max(-.02, v.co.z) * hh * (.75 + .1 * ((k * 5 + i) % 5)) * (1 + .22 * noise.fractal(v.co * 2.2 + Vector((k * 7, i, 0)), 1, 2, 4))))
            obj("far", b, mat(col, "ground", .03), at=(-400 + 118 * k + 50 * i, dist, -4), smooth=True)
    # the river, with the evening light on it
    obj("river", box(300, 5.4, .06, 0), mat(["#6a5aa0", "#c9738f", "#f5a56f", "#ffd08c"], "wood", .55), at=(0, -.2, .0)); bank = [mat(c, "metal") for c in ("#7e6a8e", "#6b5a7d", "#947a98", "#87708f")]; x = -30
    while x < 60:
        for y in (-3.0, 2.6): w = r.uniform(.25, .6); q = obj("bank", ball(w * .55, sq=(1.2, .8, .6), sub=2), bank[r.randrange(4)], at=(x + r.uniform(0, .3), y + r.uniform(-.1, .1), .04), idx=7600 + r.randrange(300))
        x += .48
    # the town: houses with flat roofs, lit windows, water tanks
    walls = ["#c97b7a", "#8f6fae", "#5f86ab", "#d99a72", "#a8658f", "#6b9a99"]; lit, dim, tank = mat("#ffd66b", glow=1.15), mat("#4a3f74"), mat("#3d4c7a")
    def house(x, y, w, h, c):
        z = height(x, y) - .4; m = mat(walls[c]); obj("hs", box(w, 2.6, h, .02), m, at=(x, y, z + h / 2)); obj("rf", box(w + .24, 2.84, .16, .02), mat("#5b4a7c"), at=(x, y, z + h)); obj("pr", box(w + .1, 2.7, .30, .02), m, at=(x, y, z + h + .16)); n = max(1, int(w / .95)); f = max(1, int(h / 1.35))
        for i in range(n):
            for j in range(f):
                on = r.random() < .62; px, pz = x - w / 2 + w * (i + .5) / n, z + .4 + 1.35 * (j + .5); obj("wf", box(.52, .06, .70, 0), dim, at=(px, y - 1.31, pz)); obj("w", box(.40, .06, .56, 0), lit if on else mat("#6f7bb0"), at=(px, y - 1.34, pz)); obj("wb", box(.62, .20, .05, 0), mat("#5b4a7c"), at=(px, y - 1.38, pz - .38))
        if r.random() < .6: tx = x + r.uniform(-.3, .3) * w; obj("tk", cyl(.42, .72, "z", 20), tank, at=(tx, y, z + h + .85)); [obj("tl", box(.06, .06, .5, 0), dim, at=(tx + s * .3, y - .1, z + h + .4)) for s in (-1, 1)]
    x = -34
    while x < 66: w = r.uniform(1.9, 3.4); house(x + w / 2, 8.5 + r.uniform(-.4, .8), w, r.uniform(2.2, 4.6), r.randrange(6)); x += w + (r.uniform(1.0, 2.6) if r.random() < .4 else .12)
    x = -44
    while x < 78: w = r.uniform(2.2, 4.0); house(x + w / 2, 15 + r.uniform(-1, 1.5), w, r.uniform(3.4, 7.4), r.randrange(6)); x += w + r.uniform(.2, 2.0)
    # round trees at the river, tufts and stones in front
    leaf, tr = mat(["#1d4f5c", "#2a6b69", "#3f8c78"], "ground", 1.1), mat("#5a4058", "wood")
    for x, y, h in [(-9, 5.2, 3.4), (-4.4, 5.6, 2.7), (2.2, 5.4, 3.1), (6.9, 5.8, 2.6), (10.4, 5.3, 3.3), (14.8, 5.7, 2.8), (19.6, 5.4, 3.4), (25, 5.6, 3), (-15, 5.4, 3)]:
        z = height(x, y); b = bmesh.new(); rod((0, 0, 0), (0, 0, h * .6), .09, 8, b); obj("trunk", b, tr, at=(x, y, z)); b = bmesh.new(); [ball(h * q, (dx * h, 0, dz * h), bm=b) for q, dx, dz in ((.27, 0, .72), (.19, -.20, .60), (.20, .20, .62), (.17, .04, .93))]; obj("crown", b, leaf, at=(x, y, z), smooth=True)
    st = []; grass = []
    for k in range(5):
        q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=2, radius=.075); me = bpy.data.meshes.new("stone"); q.to_mesh(me); q.free(); me.materials.append(bank[k % 4]); st.append(me)
    for k in range(3):
        q = bmesh.new()
        for i in range(7): a, l = r.random() * 6.28, r.uniform(.12, .30); c = Vector((r.gauss(0, .05), r.gauss(0, .05), 0)); d = Vector((math.cos(a), math.sin(a), 0)); w = Vector((-d.y, d.x, 0)) * .018; q.faces.new([q.verts.new(p) for p in (c - w, c + w, c + d * l * .4 + Vector((0, 0, l)))])
        me = bpy.data.meshes.new("tuft"); q.to_mesh(me); q.free(); me.materials.append(mat(["#2f8072", "#46a07f", "#68b98a"][k])); grass.append(me)
    for i in range(1500): put("t", grass[i % 3], at=(r.uniform(-24, 40), r.choice([r.uniform(-9.6, -8.6), r.uniform(-4.6, -3.2), r.uniform(-12, -9)]), 0), rot=(0, 0, r.random() * 6), scale=r.uniform(.5, 1.2), idx=0)
    for i in range(260): put("p", st[i % 5], at=(r.uniform(-18, 40), r.uniform(-9, -3.2), .01), rot=(r.random() * 6, 0, 0), scale=(r.uniform(.6, 1.5), r.uniform(.6, 1.3), .6), idx=7100 + i)
    return land


def sky(w, h, horizon, t=0, day=0, sun=.70):
    """Sunset: violet at the top, orange at the hills, a big low sun, first stars and long thin clouds (BGR float). day: 1 = noon, -1 = night with a moon."""
    import cv2
    if day:
        a = sky(w, h, horizon, t, 0, sun); k = w / 1080; y = np.clip(np.arange(h, dtype=np.float32) / max(1, horizon), 0, 1); cs = np.array([(64, 142, 206), (124, 194, 226), (232, 240, 222)] if day > 0 else [(13, 14, 40), (30, 30, 74), (66, 58, 118)], np.float32)[:, ::-1]
        f = np.stack([np.interp(y, [0, .6, 1], cs[:, i]) for i in range(3)], -1).astype(np.float32)[:, None].repeat(w, 1); r = np.random.default_rng(9)
        if day > 0: c = (int(w * sun), int(horizon - 300 * k - day * 30 * k)); cv2.circle(f, c, int(150 * k), (150, 236, 250), -1, cv2.LINE_AA); cv2.circle(f, c, int(105 * k), (120, 226, 255), -1, cv2.LINE_AA)
        else:
            for i in range(120): cv2.circle(f, (int(r.random() * w), int(r.random() * horizon * .9)), max(1, int(r.uniform(1, 3.4) * k)), (235, 225, 220), -1, cv2.LINE_AA)
            c = (int(w * .24), int(horizon - 430 * k + (1 + day) * 330 * k)); cv2.circle(f, c, int(80 * k), (214, 240, 250), -1, cv2.LINE_AA); [cv2.circle(f, (c[0] + int(x * k), c[1] + int(q * k)), int(s * k), (188, 214, 228), -1, cv2.LINE_AA) for x, q, s in ((-24, -18, 17), (22, 10, 22), (-12, 32, 11))]
        return a * (1 - abs(day)) + f * abs(day)
    y = np.clip(np.arange(h, dtype=np.float32) / max(1, horizon), 0, 1); st = np.array([0, .38, .68, .88, 1]); cs = np.array([(48, 34, 88), (112, 58, 138), (222, 100, 122), (255, 156, 104), (255, 208, 138)], np.float32)[:, ::-1]
    f = np.stack([np.interp(y, st, cs[:, i]) for i in range(3)], -1).astype(np.float32)[:, None].repeat(w, 1); r = np.random.default_rng(4); k = w / 1080
    for i in range(70): x0, y0 = r.random() * w, r.random() ** 1.6 * horizon * .55; a = .5 + .5 * math.sin(t * 2 + i); cv2.circle(f, (int(x0), int(y0)), max(1, int(r.uniform(1, 3) * k)), tuple(float(q) for q in np.array([235, 225, 255]) * (.65 + .35 * a)), -1, cv2.LINE_AA)
    cx, cy, R = int(w * sun), int(horizon - 300 * k), int(120 * k); m = np.zeros((h, w), np.float32); cv2.circle(m, (cx, cy), R, 1, -1, cv2.LINE_AA); gl = cv2.GaussianBlur(cv2.resize(m, (w // 8, h // 8), interpolation=cv2.INTER_AREA), (0, 0), 16 * k); gl = cv2.resize(gl, (w, h))[..., None]; f = f + gl * np.array([60, 120, 150], np.float32); f = f * (1 - m[..., None]) + np.array([150, 226, 255], np.float32) * m[..., None]
    m = np.zeros((h, w), np.float32)
    for i in range(9): x0, y0, L = r.random() * w * 1.3 - .15 * w + t * 5 * k, horizon * r.uniform(.25, .9), r.uniform(120, 330) * k; [cv2.ellipse(m, (int(x0 + d * L * .5), int(y0 + d * 9 * k)), (int(L * (1 - .3 * abs(d))), int(r.uniform(7, 15) * k)), 0, 0, 360, 1, -1, cv2.LINE_AA) for d in (-1, 0, 1)]
    m = cv2.GaussianBlur(m, (0, 0), max(.5, 1.2 * k))[..., None] * .60; return f * (1 - m) + np.array([168, 170, 255], np.float32) * m
