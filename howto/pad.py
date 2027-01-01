"""Charging without a wire: a coil that becomes a magnet, a second coil above it with a lamp, the magnet that flips, four diodes and a battery, the coil lifted and slid away, a key that gets hot, the phone that sends its message, the pad and the phone with their coils.
Yellow dots = the current. Red and blue dots = the magnet, one way round and the other way round. Green dots = the message of the phone."""
from kit import *

Y = -7.5; FY = Y - .22
CX, Z1, Z2, R = -.28, 1.56, 1.96, .36
POOLS["dot"] = lambda: pool(110, ball(.034, sub=2), mat("#ffe14a", glow=1.25))
POOLS["cool"] = lambda: pool(120, ball(.030, sub=2), mat("#59c8ff", glow=1.2))
POOLS["warm"] = lambda: pool(120, ball(.030, sub=2), mat("#ff6a5a", glow=1.2))
POOLS["green"] = lambda: pool(30, ball(.045, sub=2), mat("#5be07a", glow=1.25))
POOLS["glow"] = lambda: pool(2, ringm(.24, .20, .012, "y", 40), mat("#fff6c0", glow=1.1), False)
def turn(a, n=5, h=.17): return Vector((R * math.sin(a), -R * math.cos(a), h * (a / (TAU * n) - .5)))
LOOPS = [(.05, .22, .24), (.10, .34, .36), (.16, .46, .46)]


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "green", "glow"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, copper, steel = (c[k] for k in "dark light brass white orange copper steel".split()); blue, green = mat("#4f9be8"), mat("#4fd06a", glow=.8); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu = mat("#e08a45")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        def coil(q): q.add(tube([turn(TAU * 5 * i / 160) for i in range(161)], .021, 8), cu, smooth=True)
        q = P_("c1", (CX, Y - .48, Z1)); coil(q)
        q = P_("src", (-1.08, Y - .36, Z1)); q.add(box(.34, .20, .36, .03), mat("#59608a")); S["mk"] = [(lambda o, k: ([o.add(box(.12, .02, .03, 0, at=(0, -.105, z)), white) for z in (.09, -.09)], o.add(box(.03, .02, .12, 0, at=(0, -.106, k * .09)), white), o)[-1])(Part(q.e), k) for k in (1, -1)]; [q.add(rod((.17, -.06, z), (-CX * 0 + .48, -.12, z), .018, 8), cu) for z in (-.08, .08)]
        q = P_("c2", (CX, Y - .48, Z2)); coil(q); [q.add(rod((.34, 0, z), (.66, .02, z), .018, 8), cu) for z in (-.08, .08)]
        q = P_("lamp", (CX + .80, Y - .46, Z2)); q.add(box(.16, .14, .24, .02, at=(-.06, 0, 0)), dark); S["loff"], S["lon"] = q.add(ball(.135, (.12, 0, 0), sub=3), mat("#8c99a6")), q.add(ball(.135, (.12, 0, 0), sub=3), mat("#ffe680", glow=1.6))
        q = P_("br", (CX + .88, Y - .44, Z2)); q.add(box(.40, .10, .40, .02), mat("#2f6fa8"))
        for i, (x, z) in enumerate(((-.095, .095), (.095, .095), (-.095, -.095), (.095, -.095))): q.add(cyl(.062, .05, "y", 3, at=(x - .02, -.07, z)), dark); q.add(box(.022, .05, .12, 0, at=(x + .055, -.07, z)), white)
        q = P_("bat", (1.08, Y - .44, Z2)); q.add(box(.24, .16, .44, .03), mat("#3a4048")); q.add(box(.10, .10, .05, .01, at=(0, 0, .24)), light); S["fill"] = Part(q.e, (0, -.085, -.19)); S["fill"].add(box(.17, .02, .38, .01, at=(0, 0, .19)), green); [q.add(rod((-.13, 0, z), (-.03, 0, z), .018, 8), cu) for z in (-.08, .08)]
        # a key, seen from above its broad side
        def key(q, m): q.add(ringm(.13, .065, .05, "y", 28, at=(-.24, 0, 0)), m); q.add(box(.42, .05, .06, .008, at=(.07, 0, 0)), m); [q.add(box(.05, .05, .10, .006, at=(x, 0, -.07)), m) for x in (.15, .25)]
        q = P_("key", (CX, Y - .50, 1.86)); k0, k1 = Part(q.e), Part(q.e); key(k0, steel); key(k1, mat("#ff5a30", glow=1.2)); S["k0"], S["k1"] = k0, k1
        # the phone lying down, seen from the side, and a closed lid over the coil
        q = P_("flat", (CX, Y - .48, 1.95)); q.add(box(.98, .50, .085, .03), light); q.add(box(.90, .44, .012, 0, at=(0, 0, .046)), mat("#59c8ff", glow=.8))
        # the stand with the phone, seen from the front
        q = P_("pad", (-.05, Y - .20, 1.95)); q.add(cyl(.56, .12, "y", 56, bev=.03), mat("#e9e4d8")); q.add(box(.80, .34, .08, .03, at=(0, -.10, -.66)), mat("#c9c2b2")); q.add(box(.16, .12, .22, .02, at=(0, 0, -.55)), mat("#c9c2b2"))
        def rings(q, y): [q.add(ringm(r, r - .022, .02, "y", 44, at=(0, y, 0)), cu) for r in (.12, .165, .21, .255, .30)]
        o = S["pr"] = Part(q.e); rings(o, -.075)
        q = P_("ph", (-.05, Y - .38, 2.00)); q.add(box(.62, .07, 1.12, .05), dark); q.add(box(.54, .012, 1.00, .02, at=(0, -.037, 0)), mat("#23405e", glow=.5)); o = S["scr"] = Part(q.e); o.add(box(.26, .015, .46, .02, at=(0, -.046, -.02)), white); o.add(box(.10, .015, .05, .01, at=(0, -.046, .24)), white); o.add(box(.22, .016, .42, .01, at=(0, -.050, -.02)), mat("#23405e")); S["pf"] = Part(o.e, (0, -.056, -.22)); S["pf"].add(box(.20, .012, .40, .005, at=(0, 0, .20)), green)
        o = S["phr"] = Part(q.e); rings(o, -.06)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self):
        """rate of the flips -> phase; the dots of the magnet follow the sum of the current"""
        w = self.w; T, q = self.T, self.q; self.day = 1; self.f0 = f0 = w("flip", "around") - .2; ff = w("fast", "flips") - .2; self.PH = self.turned(np.where(T < f0, 0, .55 + 1.9 * q(ff, ff + 1.0) - 1.2 * q(w("diode") - .2, w("diode")))); I = np.cos(TAU * self.PH) * q(w("start", "current") - .2, w("start", "current") + .1); self.I = I; self.SUM = np.cumsum(I) * self.dt

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, two, flip, fast, dio, far, key, pho, end, fin = (w(k) - .12 for k in "start two flip fast diode far key phone end end2".split()); tease = t < s0 or pho <= t < fin; last = t >= fin
        for k in "c1 src c2 lamp br bat key flat pad ph".split(): S[k].show(0)
        [S[k].show(1) for k in ("pr", "scr", "pf", "fill", "k0", "k1", "phr")]; S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, key, pho, end, fin)]
        I = self.at(self.I, t); ph = self.at(self.PH, t); sm = self.at(self.SUM, t); g = 1.0
        if tease:
            S["pad"].show(1); S["ph"].show(1); S["pr"].show(0); S["phr"].show(0); x = 0; lev = .25 + .75 * ((t * .35) % 1)
            if t < s0: a = ramp(t, .1, .9); x = .62 * (1 - a); on = ramp(t, w("come", "charges") - .2, w("come", "charges"))
            elif t < end:
                a = ramp(t, pho + .3, pho + .9); x = .78 * a; on = 1 - a; S["pr"].show(ramp(t, w("phone", "hides") - .3, w("phone", "hides") + .1)); S["phr"].show(ramp(t, w("phone", "back") - .3, w("phone", "back") + .1))
            else: on = 1
            S["pad"].e.location.x = -.05 - .55 * (x / .78 if t >= s0 and t < end else 0); S["ph"].e.location.x = -.05 + x * .8; S["scr"].show(1 if on > .5 else 0); S["pf"].e.scale = (1, 1, max(.02, lev))
            if on > .5: F["glow"] += [((-.05, Y - .30, 1.95), 2.2 + .9 * v, (0, 0, 0)) for v in [(t * .8) % 1]]
        else:
            S["c1"].pop(t, w("start", "coil") - .35) if not last else S["c1"].show(1); up = side = 0; lvl = 0; K = t >= key and not last; cz = Z1
            if not last: S["src"].pop(t, w("start", "current") - .5); S["mk"][0].show(1 if I >= 0 else 0); S["mk"][1].show(0 if I >= 0 else 1)
            if two <= t < key:
                S["c2"].pop(t, w("two", "second") - .35); d0 = w("diode", "battery") - .3; l = dio <= t < far and t > d0
                S["lamp"].pop(t, w("two", "second") - .2) if not l else None
                up = ramp(t, far + .1, far + .8) * (1 - ramp(t, w("far", "slide") - .3, w("far", "slide") + .1)) * .34; side = ramp(t, w("far", "slide") - .1, w("far", "slide") + .7) * .50
                S["c2"].e.location = (CX + side, Y - .48, Z2 + up); S["lamp"].e.location = (CX + .80 + side, Y - .46, Z2 + up)
                coup = (1 - .72 * up / .34) * (1 - side / .50); run = ramp(t, self.f0 + .1, w("flip", "glows")); sw = -math.sin(TAU * ph); steady = ramp(t, fast, fast + .6); lvl = run * coup * (steady + (1 - steady) * abs(sw))
                if run > .05:
                    amp = .55 * sw * coup * run
                    for i in range(16): a = (i / 16 + .05 * amp / .55) * TAU; F["dot"].append(((CX + side + R * math.sin(a) * 1.02, Y - .48 - R * math.cos(a) - .03, Z2 + up + .05 * math.sin(a * 2)), (.5 + .7 * coup) * run * (1 if math.cos(a) > -.2 else 0), (0, 0, 0)))
                if l:
                    b0 = w("diode", "diodes") - .3; S["br"].pop(t, b0); S["bat"].pop(t, d0); ok = ramp(t, w("diode", "turn") - .1, w("diode", "turn") + .2); S["fill"].e.scale = (1, 1, .12 + .80 * ramp(t, w("diode", "turn"), far))
                    for s, z in ((1, .08), (-1, -.08)):
                        for i in range(4): F["dot"].append(((CX + .40 + .075 * i + .07 * sw * s, Y - .54, Z2 + z), 1, (0, 0, 0)))
                        for i in range(3): v = (i / 3 + t * 1.2) % 1; F["dot"].append(((lerp(.80, .96, v) if s > 0 else lerp(.96, .80, v), Y - .54, Z2 + z), ok * 1.3, (0, 0, 0)))
            if K:   # a key gets hot; the phone sends its message; without it the pad goes off
                k0, p0, m0, n0 = w("key", "key") - .3, w("key", "phone") - .3, w("key", "sending") - .3, w("key", "message") - .25; hot = ramp(t, w("key", "hot") - .5, w("key", "hot")); S["key"].pop(t, k0, p0 - .05); S["k1"].show(1 if hot > .5 else 0); S["k0"].show(0 if hot > .5 else 1)
                if t < p0: F["warm"] += [((CX + .28 * math.sin(i * 2.4), FY - .40, 1.98 + .45 * v), 1.3 * hot * math.sin(P * v), (0, 0, 0)) for i in range(14) for v in [(t * .7 + i / 14) % 1]]
                S["flat"].pop(t, p0, n0); g = ramp(t, k0 - .2, k0 + .2) * (1 - ramp(t, p0 - .35, p0 - .1)) + ramp(t, m0 + .3, m0 + .6) * (1 - ramp(t, n0 + .2, n0 + .5))
                if m0 < t < n0: F["green"] += [((CX + .10 * (j - 1), FY - .42, 1.90 - .30 * v), 1.5 * math.sin(P * v), (0, 0, 0)) for j in range(3) for v in [(t * 1.6 + .12 * j) % 1]]
            if last: g = ramp(t, fin + .4, fin + .8)
            # the current in the lower coil and its magnet
            if abs(I) > .02 and g > .02:
                for i in range(18): a = (i / 18 + .9 * sm / 3) * TAU; F["dot"].append(((CX + R * math.sin(a) * 1.02, Y - .48 - R * math.cos(a) - .03, Z1 + .05 * math.sin(a * 2)), g * (.5 + .6 * abs(I)) * (1 if math.cos(a) > -.2 else 0), (0, 0, 0)))
                if not last: [F["dot"].append(((lerp(-.88, -.62, (i / 3 + s * sm * .9) % 1), Y - .52, Z1 + s * .08), g, (0, 0, 0))) for s in (1, -1) for i in range(3)]
                pl = "warm" if I > 0 else "cool"; z0 = Z1 + .10; m_ = ramp(t, w("start", "magnet") - .3, w("start", "magnet") + .3) if t < two else 1
                for o, A, B in LOOPS:
                    n = int(10 + 30 * A)
                    for s in (-1, 1):
                        for i in range(n):
                            a = TAU * (i / n + .30 * sm)
                            if z0 + B * math.sin(a) > 1.27: F[pl].append(((CX + s * (o + A * (1 - math.cos(a))), FY - .05, z0 + B * math.sin(a)), m_ * g * (.35 + .9 * abs(I)), (0, 0, 0)))
            vis = S["lamp"].e.scale.x > .01; S["lon"].hide_render, S["loff"].hide_render = not (vis and lvl > .12), not vis or lvl > .12
            if vis and lvl > .12: F["glow"].append(((CX + .92 + side, Y - .60, Z2 + up), .5 + .8 * lvl, (0, 0, 0)))
        if tease: S["lon"].hide_render = S["loff"].hide_render = True
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "magnet"), w("flip", "glows"), w("diode", "right"), w("phone", "back")), (w("two", "dark") - .1, w("key", "hot") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, two, flip, fast, dio, far, key, pho, end, fin = (w(k) - .12 for k in "start two flip fast diode far key phone end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.75), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.1)), (s0 + .04, *mid(-.3, -8.4)), (w("start", "magnet"), *mid(.1, -7.6)), (two, *mid(.2, -8.0)), (w("two", "dark"), *mid(-.1, -7.6)), (flip, *mid(.2, -8.0)), (w("flip", "flips"), *mid(0, -7.5)), (fast, *mid(-.2, -7.8)), (dio, *mid(.2, -8.0)), (w("diode", "diodes"), *mid(.1, -7.5)), (far, *mid(-.1, -8.0)), (key, *mid(.1, -7.8)),
                (key + .04, *mid(.3, -8.2)), (w("key", "sending"), *mid(0, -7.6)), (pho, *mid(-.1, -7.9)), (pho + .04, *mid(-.2, -8.3)), (end, *mid(.2, -7.8)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.4)), (self.end + 2, *mid(.2, -7.7))]
