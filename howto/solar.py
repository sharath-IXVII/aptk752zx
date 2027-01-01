"""The solar cell: a slice of silicon cut open on a board, sunlight that kicks electrons loose, guest atoms above and below, the push between them, wire and fan, a metal plate and thin lines, the blue coat; then the whole panel of sixty cells, a leaf and its shadow.
Yellow dots = light. Blue dots = electrons. Red rings = the holes they leave."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .07
SX, SW, Z0, Z1 = -.42, 1.40, 1.40, 2.02      # the slice
ZN, ZP = 1.86, 1.56                         # lower edge of the top layer, upper edge of the bottom layer
FX, FZ = .88, 1.80
POOLS["dot"] = lambda: pool(90, ball(.036, sub=2), mat("#ffe14a", glow=1.3))
POOLS["cool"] = lambda: pool(90, ball(.040, sub=2), mat("#59c8ff", glow=1.2))
POOLS["hole"] = lambda: pool(24, ringm(.050, .032, .012, "y", 20), mat("#ff6a5a", glow=1.2), False)
rnd = lambda i, k: (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1


class Movie(Film):
    USE = ("puff", "dot", "cool", "hole"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, steel = (c[k] for k in "dark light brass white orange steel".split()); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu = mat("#e08a45"); cell = mat("#3b82f0", glow=.25); silver = mat("#dfe6ee", glow=.25)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        H = Z1 - Z0; zc = (Z0 + Z1) / 2
        q = P_("slab", (SX, Y - .10, zc)); q.add(box(SW, .20, H, .015), mat("#6d7686")); [q.add(ball(.026, (-SW / 2 + .10 + .15 * i, -.10, -H / 2 + .09 + .145 * j), sub=2), mat("#aab4c2")) for i in range(9) for j in range(4)]
        for k, m, g, z, h in (("top", mat("#3f7f9c"), mat("#9fe3ff", glow=.5), (ZN + Z1) / 2, Z1 - ZN), ("bot", mat("#8a5068"), mat("#ffb0a0", glow=.5), (Z0 + ZP) / 2, ZP - Z0)): q = P_(k, (SX, Y - .11, z)); q.add(box(SW + .01, .21, h, .012), m); [q.add(ball(.034, (-SW / 2 + .17 + .30 * i, -.105, .0), sub=2), g) for i in range(5)]
        q = P_("arr", (SX, Y - .24, (ZN + ZP) / 2)); [(q.add(box(.030, .012, .12, 0, at=(x, 0, -.03)), white), q.add(cyl(.055, .012, "y", 3), white, at=(x, 0, .05), rot=(0, -P / 2, 0))) for x in (-.50, -.17, .17, .50)]
        q = P_("bm", (SX, Y - .10, Z0 - .02)); q.add(box(SW, .20, .04, .005), steel); q = P_("plate", (SX, Y - .10, Z1 + .035)); q.add(box(SW, .22, .07, .005), silver); q = P_("lines", (SX, Y - .10, Z1 + .03)); [q.add(box(.05, .22, .06, .005, at=(x, 0, 0)), silver) for x in (-.60, -.30, 0, .30, .65)]
        q = P_("coat", (SX, Y - .10, Z1 + .012)); q.add(box(SW + .01, .215, .03, .005), mat("#2f7bff", glow=.7)); q = P_("cont", (SX + .65, Y - .10, Z1 + .03)); q.add(box(.08, .20, .06, .005), silver)
        q = P_("wire"); W = lambda *p: q.add(tube([Vector((x, Y - .06, z)) for x, z in p], .024, 10), cu, smooth=True); W((SX + .65, Z1 + .05), (SX + .65, 2.32), (FX, 2.32), (FX, FZ)); W((FX, FZ), (FX, Z0 - .03), (SX + .6, Z0 - .03))
        def blades(q, r, w_, m):
            for i in range(3): a = TAU * i / 3; q.add(box(r - .06, .022, w_, .03), m, at=((r + .08) / 2 * math.cos(a), 0, (r + .08) / 2 * math.sin(a)), rot=(.22, -a, 0))
        q = P_("fan", (FX, Y - .18, FZ)); q.add(cyl(.05, .16, "y", 16, at=(0, .09, 0)), dark); o = S["rot"] = Part(q.e); blades(o, .34, .13, mat("#e8b04a")); o.add(cyl(.085, .10, "y", 32, bev=.02), mat("#7a4a2c")); o.add(cyl(.04, .12, "y", 20), brass)
        q = P_("sun", (-1.10, Y - .20, 2.46)); q.add(ball(.125, sub=3), mat("#ffd23f", glow=1.5)); [q.add(box(.07, .02, .025, 0), mat("#ffd23f", glow=1.4), at=(.19 * math.cos(a), 0, .19 * math.sin(a)), rot=(0, -a, 0)) for a in [TAU * i / 10 for i in range(10)]]
        # the panel from the front: 6 rows of 10 cells
        q = P_("frame", (-.38, Y - .05, 1.84)); q.add(box(1.52, .06, .98, .01), light); q.add(box(1.46, .07, .92, 0), mat("#16305e"))
        for r in range(6): q = P_(f"r{r}", (-.38, Y - .10, 1.84 + .145 * (2.5 - r))); [(q.add(box(.130, .02, .130, .018, at=(.143 * (i - 4.5), 0, 0)), cell), q.add(box(.008, .024, .13, 0, at=(.143 * (i - 4.5), 0, 0)), silver)) for i in range(10)]
        q = P_("one", (-.38, Y - .10, 1.84)); q.add(box(.74, .05, .74, .06), cell); [q.add(box(.022, .055, .74, 0, at=(x, 0, 0)), silver) for x in (-.18, .18)]; [q.add(box(.74, .054, .008, 0, at=(0, 0, -.28 + .14 * i)), silver) for i in range(5)]
        q = P_("wl2"); W2 = lambda *p: q.add(tube([Vector((x, Y - .04, z)) for x, z in p], .022, 10), cu, smooth=True); W2((-.38, 2.20), (-.38, 2.42), (FX, 2.42), (FX, FZ)); W2((FX, FZ), (FX, 1.28), (-.38, 1.28), (-.38, 1.5))
        q = P_("leaf", (-.38 + .143 * 1.5, Y - .22, 1.84 + .0725)); q.add(ball(.13, (0, 0, 0), (1.25, .16, .62), sub=3), mat("#5bb04a"), rot=(0, .5, 0), smooth=True); q.add(rod((-.16, 0, .09), (-.25, 0, .15), .012, 8), mat("#7a4a2c"))
        q = P_("dim", (-.38 + .143 * 1.5, Y - .125, 1.84 + .0725)); q.add(box(.135, .012, .135, .01), dark)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self):
        w = self.w; T, q = self.T, self.q; self.day = 1
        K = [(-1, 1.9), (w("start") - .1, 0), (w("run", "turns") - .3, 1.3), (w("metal", "plate") - .1, .05), (w("metal", "thin"), 1.4), (w("coat", "coat"), 1.8), (w("row") - .1, .18), (w("row", "thirty") - .2, 1.9), (w("leaf", "slows") - .3, .25), (w("end") - .1, 1.9), (w("end2") - .1, 0)]
        V = np.zeros_like(T); last = 0
        for t, v in K: V = V + (v - last) * q(t, t + .7); last = v
        self.V = V; self.G = self.turned(V)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, li, pu, run, met, coat, row, leaf, end, fin = (w(k) - .12 for k in "start light push run metal coat row leaf end end2".split()); pan = t < s0 or row <= t < fin; last = t >= fin
        for k in "slab top bot arr bm plate lines coat cont wire fan sun frame r0 r1 r2 r3 r4 r5 one wl2 leaf dim".split(): S[k].show(0)
        S["rot"].show(1); S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, row, end, fin)]; S["rot"].e.rotation_euler = (0, TAU * self.at(self.G, t), 0); V = self.at(self.V, t)
        def rays(n, hit, x0, x1, z1, bounce=0):
            """sunlight, slanting down; hit(i, k) = depth where it ends"""
            for i in range(n):
                u = t * 1.1 + i / n; k = int(u); v = u - k; x = lerp(x0, x1, (i + .5 * rnd(i, k)) / n); z = hit(i, k); b = rnd(i, k + 9) < bounce
                if v < .5: a = v / .5; F["dot"] += [((x - .50 * (1 - a) - .035 * j, FY - .06, lerp(2.56, z if not b else z1, a) + .035 * j), 1 - .2 * j, (0, 0, 0)) for j in range(3)]
                elif b and v < .8: a = (v - .5) / .3; F["dot"] += [((x + .30 * a - .035 * j, FY - .06, lerp(z1, z1 + .50, a) - .035 * j), (1 - .2 * j) * (1 - a * .5), (0, 0, 0)) for j in range(3)]
        if pan:
            S["sun"].show(1); S["fan"].show(1); S["wl2"].show(1); many = t < s0 or t >= w("row", "sixty") - .25
            if many:
                S["frame"].pop(t, w("row", "sixty") - .3) if row <= t < leaf else S["frame"].show(1)
                for r in range(6): S[f"r{r}"].pop(t, w("row", "sixty") - .2 + .1 * r) if row <= t < leaf else S[f"r{r}"].show(1)
            else: S["one"].pop(t, row + .1)
            for i in range(9): u = t * .9 + i / 9; k = int(u); v = u - k; x, z = -1.0 + 1.25 * rnd(i, k), 1.50 + .68 * rnd(i, k + 5); F["dot"] += [((lerp(-1.10, x, v) - .04 * j, Y - .34, lerp(2.46, z, v) + .03 * j), (1 - .2 * j) * min(1, 6 * (1 - v)), (0, 0, 0)) for j in range(3)] if many else []
            if V > .1:
                n = 15; g = self.at(self.G, t) * .25
                for i in range(n):   # electrons in the wires
                    a = ((i / n + g) % 1) * (.22 + 1.26 + .62); x, z = (-.38, 2.20 + a) if a < .22 else (-.38 + a - .22, 2.42) if a < 1.48 else (FX, 2.42 - (a - 1.48)); F["cool"].append(((x, Y - .10, z), 1, (0, 0, 0)))
                    a = ((i / n + g) % 1) * (.52 + 1.26 + .22); x, z = (FX, FZ - a) if a < .52 else (FX - (a - .52), 1.28) if a < 1.78 else (-.38, 1.28 + a - 1.78); F["cool"].append(((x, Y - .10, z), 1, (0, 0, 0)))
            if leaf <= t < end: a = ramp(t, w("leaf", "shadow") - .5, w("leaf", "shadow") + .1); S["leaf"].show(1 if a > 0 else 0); S["leaf"].e.location = (-.38 + .143 * 1.5 - .5 * (1 - a), Y - .22, 1.9125 + .7 * (1 - a)); S["leaf"].e.rotation_euler = (0, 1.6 * (1 - a), 0); S["dim"].show(1 if a >= 1 else 0)
        else:
            if t < li or last: S["slab"].pop(t, w("start", "slice") - .35) if not last else S["slab"].show(1)
            else: S["slab"].show(1)
            if not last:
                [S[k].pop(t, w("start", "wires") - .3) for k in ("wire", "bm")]; S["cont"].pop(t, w("start", "wires") - .3, w("metal", "metal") - .3); S["fan"].pop(t, w("start", "fan") - .35)
                if t >= li: S["sun"].pop(t, w("light", "sun") - .35)
                S["top"].pop(t, w("push", "guest") - .3); S["bot"].pop(t, w("push", "bottom") - .3); S["arr"].pop(t, w("push", "appears") - .3, w("metal") - .2); S["plate"].pop(t, w("metal", "metal") - .3, w("metal", "thin") - .3); S["lines"].pop(t, w("metal", "thin") - .2); S["coat"].pop(t, w("coat", "coat") - .3)
                lit = t > w("light", "light") - .3; blocked = w("metal", "metal") - .1 < t < w("metal", "thin") - .2; coated = t > w("coat", "coat")
                if lit: rays(8, lambda i, k: Z0 + .12 + .36 * rnd(i, k + 3) if not blocked else Z1 + .08, SX - .60, SX + .60, Z1 + .03, 1 if blocked else 0 if coated or t < coat else .45)
                sl = w("push", "appears") - .1
                if t > w("light", "kicks") - .2 and not blocked:   # electrons that were kicked loose
                    for i in range(9):
                        u = t * .42 + i / 9; k = int(u); v = u - k; x = SX - .58 + .135 * i + .05 * rnd(i, k); z = Z0 + .14 + .28 * rnd(i, k + 3); born = t - v / .42
                        if born < w("light", "kicks") - .3: continue
                        if born < sl: a = math.sin(P * min(1, v / .85)); ex, ez, hz, sc = x + .10 * a * math.sin(9 * v + i), z + .15 * a * (1 if z < 1.72 else -1) + .03 * math.sin(14 * v), z, 1 if v < .85 else 0
                        else: a = ramp(v, .10, .45); ex, ez, hz, sc = lerp(x, SX + .65, ramp(v, .45, .9)) if t > run else x, lerp(z, Z1 - .05, a), lerp(z, Z0 + .03, a), 1 - ramp(v, .85, .95)
                        F["cool"].append(((ex, FY - .09, ez), 1.15 * sc, (0, 0, 0))); F["hole"].append(((x, FY - .08, hz), sc, (0, 0, 0)))
                wr = ramp(t, w("run", "wire") - .3, w("run", "wire"))
                if wr > 0 and V > .1 or run < t < met and wr > 0:
                    n = 18; g = (t - w("run", "wire")) * .35; La = (.27, FX - SX - .65, 2.32 - FZ); Lb = (FZ - Z0 + .03, FX - SX - .6)
                    for i in range(n):
                        a = ((i / n + g) % 1) * sum(La); x, z = (SX + .65, Z1 + .05 + a) if a < La[0] else (SX + .65 + a - La[0], 2.32) if a < La[0] + La[1] else (FX, 2.32 - (a - La[0] - La[1])); F["cool"].append(((x, Y - .12, z), wr, (0, 0, 0)))
                        a = ((i / n + g) % 1) * sum(Lb); x, z = (FX, FZ - a) if a < Lb[0] else (FX - (a - Lb[0]), Z0 - .03); F["cool"].append(((x, Y - .12, z), wr, (0, 0, 0)))
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("light", "kicks"), w("run", "turns"), w("coat", "blue"), w("row", "thirty")), (w("start", "nothing") - .1, w("light", "fall") - .1, w("leaf", "slows") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, li, pu, run, met, coat, row, leaf, end, fin = (w(k) - .12 for k in "start light push run metal coat row leaf end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46); near = lambda x=0, d=-6.8: (g(x, d, 2.4), g(-.22, 0, 1.98), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.1)), (s0 + .04, *mid(-.3, -8.6)), (w("start", "fan"), *mid(.1, -8.0)), (li, *mid(.2, -8.1)), (w("light", "loose"), *near(-.1)), (pu, *near(.1, -7.1)), (w("push", "bottom"), *near(0)), (run, *near(.1, -7.0)), (w("run", "wire"), *mid(.1, -7.9)), (met, *mid(-.1, -7.7)), (w("metal", "blocks"), *near(.1, -7.1)), (coat, *near(-.1, -7.2)), (w("coat", "coat"), *near(.1)), (row, *mid(.1, -7.8)),
                (row + .04, *mid(.3, -8.5)), (w("row", "thirty"), *mid(0, -7.9)), (leaf, *mid(.1, -8.1)), (w("leaf", "one"), *mid(-.1, -7.3)), (end, *mid(0, -7.8)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.5)), (self.end + 2, *mid(.2, -7.8))]
