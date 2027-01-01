"""The induction stove: a magnet under an iron pan, the spinning magnet, the iron looked at through a round window (electrons in circles, atoms that shake), a coil instead of the magnet, a clay pot, a copper pan, the glass plate, the chip that switches off.
Yellow dots = electrons. Red and blue dots = the magnet, one way round and the other way round."""
from kit import *

Y = -7.5; FY = Y - .22
CX, Z1, ZP, R = -.42, 1.48, 1.83, .34          # middle of magnet and pan, height of the magnet, bottom of the pan, radius of the coil
IX, IZ, IR = .82, 1.96, .40                    # the round window
POOLS["dot"] = lambda: pool(110, ball(.034, sub=2), mat("#ffe14a", glow=1.25))
POOLS["cool"] = lambda: pool(110, ball(.028, sub=2), mat("#59c8ff", glow=1.2))
POOLS["warm"] = lambda: pool(110, ball(.028, sub=2), mat("#ff6a5a", glow=1.2))
POOLS["bub"] = lambda: pool(40, ball(.030, sub=2), mat("#ffffff", glow=.9), False)
POOLS["ac"] = lambda: pool(24, ball(.050, sub=2), mat("#dfe6ea", glow=.5), False)
POOLS["ah"] = lambda: pool(24, ball(.050, sub=2), mat("#ff8a3c", glow=1.1), False)
def turn(a, n=5, h=.15): return Vector((R * math.sin(a), -R * math.cos(a), h * (a / (TAU * n) - .5)))
LOOPS = [(.05, .15, .22), (.10, .22, .34)]
ATOMS = [(x, z) for z in (-.27, -.09, .09, .27) for x in (-.27, -.09, .09, .27) if abs(x) + abs(z) < .5]


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "bub", "ac", "ah", "steam"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, steel = (c[k] for k in "dark light brass white orange steel".split()); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu = mat("#e08a45")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("mag", (CX, Y - .48, Z1)); q.add(box(.12, .14, .22, .015, at=(0, 0, .11)), mat("#e5484d")); q.add(box(.12, .14, .22, .015, at=(0, 0, -.11)), mat("#4f9be8")); [q.add(box(.05, .02, .05, 0, at=(0, -.075, z)), white) for z in (.16,)]
        q = P_("c1", (CX, Y - .48, Z1)); q.add(tube([turn(TAU * 5 * i / 160) for i in range(161)], .020, 8), cu, smooth=True)
        q = P_("src", (-1.10, Y - .36, Z1)); q.add(box(.30, .20, .34, .03), mat("#59608a")); S["mk"] = [(lambda o, k: ([o.add(box(.12, .02, .03, 0, at=(0, -.105, z)), white) for z in (.09, -.09)], o.add(box(.03, .02, .12, 0, at=(0, -.106, k * .09)), white), o)[-1])(Part(q.e), k) for k in (1, -1)]; [q.add(rod((.15, -.06, z), (.40, -.12, z), .018, 8), cu) for z in (-.07, .07)]
        # the pots are cut open in front, so that the water can be seen
        def pot(k, m, handle=True):
            q = P_(k, (CX, Y - .46, ZP)); q.add(box(.90, .06, .36, .01, at=(0, .20, .19)), m); [q.add(box(.05, .40, .36, .01, at=(x, 0, .19)), m) for x in (-.43, .43)]; handle and q.add(box(.36, .10, .06, .02, at=(-.62, 0, .31)), dark); q.add(box(.80, .30, .22, 0, at=(0, .02, .15)), mat("#4fb4e0", glow=.35)); return q
        q = pot("pan", steel); S["b"] = []
        for m in (mat("#8a949c"), mat("#d9713f", glow=.5), mat("#ff4a26", glow=1.2)): o = Part(q.e); o.add(box(.92, .42, .07, .01), m); S["b"].append(o)
        q = pot("clay", mat("#a85a35"), False); q.add(box(.92, .42, .07, .01), mat("#a85a35")); q = pot("cop", mat("#e0794a")); q.add(box(.92, .42, .07, .01), mat("#e0794a"))
        # the round window: what happens in the bottom of the pan
        for k, m in (("win", mat("#5d6a74")), ("wclay", mat("#8a4a2c")), ("wcop", mat("#b85c34"))): q = P_(k, (IX, Y - .12, IZ)); q.add(cyl(IR, .05, "y", 56), m); q.add(ringm(IR + .05, IR - .01, .07, "y", 56, at=(0, -.02, 0)), white)
        q = P_("link"); [q.add(rod((CX + .47, Y - .40, ZP + a), (IX - .28, Y - .10, IZ + b), .009, 6), white) for a, b in ((.03, .30), (-.03, -.30))]
        q = P_("glass", (CX, Y - .46, 1.735)); q.add(box(1.16, .46, .045, .01), mat("#a9ecf2", glow=.7))
        q = P_("chip", (.62, Y - .36, Z1)); q.add(box(.34, .08, .26, .02), dark); [q.add(box(.03, .05, .07, 0, at=(x, 0, z)), steel) for x in (-.11, 0, .11) for z in (-.16, .16)]; q.add(rod((-.17, 0, 0), (-.66, -.05, 0), .014, 8), white); S["lg"], S["lr"] = q.add(ball(.055, (0, -.06, 0), sub=3), mat("#5be07a", glow=1.5)), q.add(ball(.055, (0, -.06, 0), sub=3), mat("#ff5040", glow=1.4))
        # the finished stove
        q = P_("hob", (0, Y - .30, 1.18)); q.add(box(1.90, .62, .46, .03, at=(0, 0, .25)), mat("#e9e4d8")); q.add(box(1.98, .68, .05, .01, at=(0, 0, .50)), dark); q.add(box(.50, .02, .16, .01, at=(0, -.32, .26)), mat("#23303a")); [q.add(box(.05, .02, .09, 0, at=(x, -.335, .26)), mat("#ff6a4d", glow=1.3)) for x in (-.14, -.05, .05, .14)]; [q.add(cyl(.05, .03, "y", 20, at=(x, -.32, .26)), orange) for x in (-.62, -.42, .42, .62)]
        q = P_("ice", (.62, Y - .46, 1.85)); q.add(box(.26, .24, .26, .04), mat("#c9f3ff", glow=.75)); q.add(box(.16, .02, .05, 0, at=(-.01, -.125, .05)), white)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self):
        """PH = how often the magnet has turned (the spinning magnet and the coil share it)"""
        w, T, q = self.w, self.T, self.q; self.day = 1; self.p0 = w("spin", "spin") - .1; self.p1 = w("coil", "turning") - .2; hi = w("fast", "flip") - .2; fl = w("glass", "hot") + .6
        self.PH = self.turned(.75 * q(self.p0, self.p0 + .8) * (1 - q(w("coil", "fast") + .1, w("coil", "enough") + .2)) + .8 * q(self.p1, self.p1 + .1) + 1.5 * q(hi, hi + 1.2)); self.PH2 = self.PH - self.at(self.PH, self.p1)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, spin, bump, coil, fast, clay, cop, glass, lift, end, fin = (w(k) - .12 for k in "start spin bump coil fast clay copper glass lift end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin
        for k in "mag c1 src pan clay cop win wclay wcop link glass chip hob ice".split(): S[k].show(0)
        [x.show(1) for x in S["mk"]]; S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, end, fin)]; S["lg"].hide_render = S["lr"].hide_render = True
        ph = self.at(self.PH, t); heat = 0; boil = 0; px, pz = CX, ZP; fi = 0; wi = None; mode = "iron"
        def field(ang, pl, g, z=Z1, mir=False):
            """two loops on each side, turned by ang"""
            for o, A, B in LOOPS:
                n = int(8 + 30 * A)
                for s in (-1, 1):
                    for i in range(n):
                        a = TAU * (i / n + .12 * t * (1 if g > 0 else 0)); x, h = s * (o + A * (1 - math.cos(a))), B * 1.25 * math.sin(a); X, H = x * math.cos(ang) + h * math.sin(ang), -x * math.sin(ang) + h * math.cos(ang)
                        if z + H > 1.28 and g > .03: F[pl].append(((CX + X, FY - .52, z + H), g, (0, 0, 0)))
        if tease:
            S["hob"].show(1); S["pan"].show(1); px, pz = -.38, 1.765; boil = ramp(t, w("come", "boils") - .5, w("come", "boils")) if t < s0 else 1; heat = 1; S["ice"].pop(t, w("come", "cool") - .3) if t < s0 else S["ice"].show(1)
        elif last: S["mag"].pop(t, w("end2", "magnet") - .35); S["pan"].pop(t, w("end2", "pan") - .35)
        else:
            mg = w("coil", "coil") - .3
            if t < mg:
                S["mag"].pop(t, w("start", "magnet") - .35) if t < spin else S["mag"].show(1); S["mag"].e.rotation_euler = (0, TAU * ph, 0); up = ramp(t, w("start", "under") - .3, w("start", "under") + .3); S["mag"].e.location.z = Z1 - .10 * (1 - up); field(TAU * ph, "warm", ramp(t, w("start", "pulls") - .3, w("start", "pulls") + .1))
            else:
                S["c1"].pop(t, mg); cu0 = w("coil", "current") - .2; S["src"].pop(t, cu0 - .3); p2 = self.at(self.PH2, t) if t > self.p1 else 0; I = math.cos(TAU * p2) if t > self.p1 else ramp(t, cu0, cu0 + .3); off = w("lift", "off") - .15; I *= 1 - ramp(t, off, off + .2); S["mk"][0].show(I >= 0); S["mk"][1].show(I < 0)
                if abs(I) > .03:
                    sw = math.sin(TAU * p2) / 3 if t > self.p1 else t * .5
                    for i in range(18): a = (i / 18 + .35 * sw) * TAU; F["dot"].append(((CX + R * math.sin(a) * 1.02, Y - .48 - R * math.cos(a) - .03, Z1 + .05 * math.sin(a * 2)), (.5 + .5 * abs(I)) * (1 if math.cos(a) > -.2 else 0), (0, 0, 0)))
                    field(0, "warm" if I > 0 else "cool", ramp(t, cu0 + .2, cu0 + .6) * (.35 + .8 * abs(I)))
            # which pot stands there
            if t < clay: S["pan"].pop(t, w("start", "iron") - .35); k = "win"
            elif t < w("copper", "copper") - .35: S["clay"].pop(t, w("clay", "clay") - .3); mode = "clay"; k = "wclay"
            elif t < glass: S["cop"].pop(t, w("copper", "copper") - .35); mode = "cop"; k = "wcop"
            else: S["pan"].show(1) if t > glass + .4 else S["pan"].pop(t, glass); k = "win"
            lf = w("lift", "lift") - .1; up = ramp(t, lf, lf + .7); pz = ZP + .30 * up
            run = 0 if t < spin else ramp(t, self.p0, self.p0 + .5)
            still = t > mg and t < self.p1
            w0 = w("spin", "pushes") - .4
            if t >= w0 and t < lf: S[k].pop(t, {"iron": w0 if t < clay else glass, "clay": w("clay", "pot") - .1, "cop": w("copper", "copper") - .2}[mode]); wi = S[k].e.scale.x; S["link"].show(1 if wi > .9 else 0)
            shake = ramp(t, w("bump", "bump") - .1, w("bump", "shake")) * (0 if still else 1)
            if t < fast: heat = .5 * ramp(t, w("bump", "heat") - .2, w("bump", "heat") + .1)
            elif t < clay: heat = .5 + .5 * ramp(t, w("fast", "twenty"), w("fast", "thousand") + .3); boil = ramp(t, w("fast", "water") - .1, w("fast", "boils") + .1)
            elif t >= glass: heat = ramp(t, w("glass", "only") - .2, w("glass", "hot")) * (1 - .6 * ramp(t, lf + .4, lf + 2.5)); boil = ramp(t, w("glass", "only"), w("glass", "hot")) * (1 - ramp(t, lf, lf + 1.5)); shake = heat
            if wi and wi > .9:
                sh = {"iron": shake, "clay": 0, "cop": .12}[mode]; hot = mode == "iron" and heat > .3
                for j, (x, z) in enumerate(ATOMS): F["ah" if hot else "ac"].append(((IX + x + .022 * sh * math.sin(t * 31 + j * 2.1), Y - .17, IZ + z + .022 * sh * math.cos(t * 27 + j * 1.7)), 1, (0, 0, 0)))
                if mode != "clay":
                    amp = {"iron": .55, "cop": 1.0}[mode] * run * (0 if still else 1); sw = amp * math.sin(TAU * ph)
                    for r, n in ((.18, 7), (.33, 13)):
                        for i in range(n): a = TAU * i / n + sw * (1.3 if r < .2 else 1); F["dot"].append(((IX + r * math.sin(a), Y - .22, IZ + r * math.cos(a)), .95, (0, 0, 0)))
            if t >= glass: gx = w("glass", "slide") - .2; S["glass"].show(1 if t > gx else 0); S["glass"].e.location.x = CX + 1.2 * (1 - ramp(t, gx, gx + .8)) ** 2
            if t >= lf:
                S["chip"].pop(t, w("lift", "chip") - .35); vis = S["chip"].e.scale.x > .5; on = t < w("lift", "off") - .15; S["lg"].hide_render, S["lr"].hide_render = not (vis and on and math.sin(t * 14) > -.3), not (vis and not on)
        for k in ("pan", "clay", "cop"): S[k].e.location = (px, Y - .46, pz)
        vis = S["pan"].e.scale.x > .01; lv = 0 if heat < .3 else 1 if heat < .8 else 2; [b.show(1 if vis and i == lv else 0) for i, b in enumerate(S["b"])]
        if boil > .05 and vis:
            F["bub"] += [((px + .36 * math.sin(i * 2.4), Y - .62, pz + .06 + .20 * v), boil * (.5 + .8 * v), (0, 0, 0)) for i in range(18) for v in [(t * 1.5 + i / 18 * 5) % 1]]
            F["steam"] += [((px + .26 * math.sin(i * 2.1) + .05 * math.sin(t * 2 + i), Y - .46, pz + .42 + .42 * v), .17 * boil * math.sin(P * v) * (1 + .6 * v), (0, 0, i)) for i in range(9) for v in [(t * .55 + i / 9) % 1]]
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("bump", "heat"), w("fast", "boils"), w("glass", "hot"), w("lift", "off")), (w("start", "cold") - .1, w("coil", "enough") - .1, w("clay", "cold") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, spin, bump, coil, fast, clay, cop, glass, lift, end, fin = (w(k) - .12 for k in "start spin bump coil fast clay copper glass lift end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.55), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.0)), (s0 + .04, *mid(-.3, -8.5)), (w("start", "pulls"), *mid(.1, -7.7)), (spin, *mid(.2, -8.1)), (w("spin", "pushes") + .3, *mid(0, -7.6)), (bump, *mid(.2, -8.0)), (w("bump", "shake"), *mid(.1, -7.5)), (coil, *mid(-.2, -8.2)), (w("coil", "current"), *mid(0, -7.7)), (fast, *mid(.2, -8.1)), (w("fast", "boils"), *mid(0, -7.5)), (clay, *mid(-.2, -8.1)), (cop, *mid(.1, -7.7)), (glass, *mid(.2, -8.1)),
                (w("glass", "hot"), *mid(0, -7.6)), (lift, *mid(.1, -8.0)), (end, *mid(-.1, -7.7)), (end + .04, *mid(.2, -8.4)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.4)), (self.end + 2, *mid(.2, -7.7))]
