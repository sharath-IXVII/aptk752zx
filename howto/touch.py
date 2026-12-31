"""The glass that feels: two metal strips seen from the side with glass between them, a battery, a finger, a counter with a chip; then the glass from the front with strips down and across, a finger that taps and swipes, a glove, a phone.
Blue dots = electrons. The pale lines between the strips show the pull across the glass; near the finger they end at the finger."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .06
XB, XG = -1.02, 1.02                       # battery, counter
ZU, ZL_ = 2.02, 1.72                       # upper and lower strip
GX, GZ = [-.60 + .24 * i for i in range(6)], [1.50 + .23 * i for i in range(6)]   # the grid
POOLS["cool"] = lambda: pool(150, ball(.040, sub=2), mat("#59c8ff", glow=1.15))
POOLS["dot"] = lambda: pool(90, ball(.040, sub=2), mat("#ffe14a", glow=1.25))
POOLS["line"] = lambda: pool(40, ball(.5, sq=(.022, .022, 1), sub=2), mat("#e6fbff", glow=1.05))
POOLS["ring"] = lambda: pool(6, ringm(1, .93, .012, "y", 48), mat("#ffe14a", glow=1.2), False)


class Movie(Film):
    USE = ("puff", "cool", "dot", "line", "ring", "spark"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, copper = (c[k] for k in "dark light brass white orange copper".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); skin = mat("#f2b98c")
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("bat", (XB, Y - .10, 1.90)); q.add(cyl(.17, .50, "z", 32, at=(0, 0, -.06)), dark); q.add(cyl(.172, .18, "z", 32, at=(0, 0, .26)), orange); q.add(cyl(.06, .06, "z", 20, at=(0, 0, .38)), light); q.add(cyl(.10, .05, "z", 20, at=(0, 0, -.33)), light); [q.add(box(*s, 0), white, at=(0, -.178, .26)) for s in ((.12, .012, .03), (.03, .012, .12))]; q.add(box(.12, .012, .03, 0), white, at=(0, -.176, -.20))
        q = P_("wire"); W(q, red, (XB, 2.28), (XB, 2.42), (-.74, 2.42), (-.74, ZU), (-.60, ZU)); W(q, blue, (XB, 1.55), (XB, 1.36), (-.74, 1.36), (-.74, ZL_), (-.60, ZL_))
        for k, z, m in (("su", ZU, copper), ("sl", ZL_, mat("#c9d2dc", "metal"))): q = P_(k, (0, Y - .22, z)); q.add(box(1.24, .34, .12, .015), m)
        q = P_("glass", (0, Y - .20, (ZU + ZL_) / 2)); q.add(box(1.40, .30, .16, .01), mat("#8fd8e6"))
        # counter: a column of ten fields on a chip
        q = P_("cnt", (XG, Y - .20, 1.30)); q.add(box(.46, .16, .30, .02), mat("#2a2f3a")); [q.add(box(.05, .06, .035, 0, at=(s * .25, 0, z)), light) for s in (-1, 1) for z in (-.09, 0, .09)]; q.add(box(.26, .12, 1.06, .02, at=(0, 0, .72)), dark); S["lv"] = [q.add(box(.18, .02, .075, .01, at=(0, -.07, .27 + .10 * i)), mat("#59c8ff", glow=1.2)) for i in range(10)]; S["led1"], S["led0"] = q.add(ball(.05, (0, -.09, 0), sub=2), mat("#ffe14a", glow=1.5)), q.add(ball(.05, (0, -.09, 0), sub=2), mat("#59606c"))
        # fingers: from above (side view) and from the front; origin = the tip
        def finger(k, d, r, m, slv, nail=True):
            q = P_(k); d = Vector(d).normalized(); a = d * r; b = d * .62; q.add(rod(tuple(a), tuple(b), r, 20), m, smooth=True); q.add(ball(r, tuple(a), sub=3), m); q.add(rod(tuple(d * .58), tuple(d * 1.05), r * 1.55, 20), slv, smooth=True)
        finger("f1", (.30, -.15, 1), .105, skin, blue); finger("f2", (.50, -.75, -.62), .085, skin, blue); finger("f3", (.50, -.75, -.62), .135, mat("#c0453a"), white)
        # the glass from the front with its strips
        q = P_("pane", (0, Y - .02, 2.075)); q.add(box(1.72, .04, 1.62, .02), mat("#17394a")); [q.add(box(1.80, .08, .05, .01, at=(0, 0, s * .82)), light) for s in (-1, 1)]; [q.add(box(.05, .08, 1.68, .01, at=(s * .88, 0, 0)), light) for s in (-1, 1)]
        S["col"], S["row"] = [], []
        for x in GX: q = Part(None, (x, Y - .055, 2.075)); q.add(box(.085, .015, 1.50, 0), mat("#c9d2dc", "metal")); S["col"].append(q)
        for z in GZ: q = Part(None, (0, Y - .085, z)); q.add(box(1.60, .015, .085, 0), copper); S["row"].append(q)
        # the phone: frame, picture (sky, sun, hills, a little boat), glass
        q = P_("phone", (0, Y - .10, 2.075)); q.add(box(1.50, .12, 1.78, .07), dark); q.add(box(1.34, .02, 1.56, .03, at=(0, -.06, 0)), mat("#8ad0ee", glow=.8)); q.add(box(.30, .02, .03, 0, at=(0, -.065, .83)), light); q.add(cyl(.16, .012, "y", 36, at=(.38, -.072, .46)), mat("#ffd84a", glow=1.1)); q.add(box(1.34, .012, .50, .02, at=(0, -.074, -.52)), mat("#2f7fb0", glow=.8))
        b = bmesh.new(); [rod((x, -.070, -.30), (x + .001, -.070, -.30 + h), .20, 3, bm=b) for x, h in ()]; b.free(); [q.add(cyl(r, .010, "y", 36, at=(x, -.070, -.34)), mat(k, glow=.7)) for x, r, k in ((-.36, .28, "#4fa36a"), (.10, .20, "#5fb87a"))]; q.add(box(1.34, .013, .30, 0, at=(0, -.0745, -.45)), mat("#2f7fb0", glow=.8))
        S["boat"] = o = Part(q.e, (0, -.085, -.34)); o.add(box(.26, .012, .07, .02), mat("#c0453a", glow=.7)); o.add(box(.02, .012, .24, 0, at=(0, 0, .14)), white); o.add(cyl(.10, .012, "y", 3, at=(.055, 0, .13)), mat("#fff6e0", glow=.9))
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, fill, fing, chip, grid, scan, swipe, glove, phone, end, fin = (w(k) - .12 for k in "start fill fing chip grid scan swipe glove phone end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin; side = s0 <= t < grid; front = grid <= t < end or tease
        for k in "bat wire su sl glass cnt f1 f2 f3 pane phone".split(): S[k].show(0)
        [q.show(0) for q in S["col"] + S["row"]]; S["boat"].show(1); S["bench"].show(1); S["board"].show(1 if side or last else 0); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, grid, end, fin)]; lv = -1; led = 0
        # --- two strips from the side
        if last: S["su"].show(1); S["sl"].show(1); S["glass"].show(1)
        if side:
            a, gl, ba, el = w("start", "metal") - .3, w("start", "glass") - .25, w("fill", "battery") - .3, w("fill", "electrons") - .15; f0, pu = w("fing", "finger") - .35, w("fing", "pulls") - .2; cc, mi = w("chip", "chip") - .3, w("chip", "missing") - .15
            S["su"].pop(t, a); S["sl"].pop(t, a + .15); S["glass"].pop(t, gl); d = .22 * (1 - ramp(t, gl - .1, gl + .3)); S["su"].e.location.z = ZU + d; S["sl"].e.location.z = ZL_ - d
            S["bat"].pop(t, ba); S["wire"].pop(t, ba + .15); q = ramp(t, el, el + 1.1); fx = .18; near = ramp(t, f0, f0 + .7); tip = ZU + .16 + .9 * (1 - near); pull = ramp(t, pu, pu + .6)
            if t > f0: S["f1"].pop(t, f0); S["f1"].e.location = (fx, Y - .24, tip + .015 * math.sin(t * 3))
            if el - .1 < t < el + 1.3: F["cool"] += along([(XB, FY, 1.55), (XB, FY, 1.36), (-.74, FY, 1.36), (-.74, FY, ZL_), (-.60, FY, ZL_)], 13, t, 1.3, 1)
            for i in range(16):   # electrons on the lower strip
                x = -.55 + .073 * i; gone = pull if i in (8, 9, 10, 11, 12) and i % 2 == 0 or i == 11 else 0; m = max(0, min(1, q * 16 - i)) * (1 - gone); F["cool"].append(((x + .008 * math.sin(t * 6 + i), Y - .42, ZL_ + .015 * math.sin(t * 7 + i * 1.9)), m, (0, 0, 0)))
            for i in range(13):   # the pull across the glass
                x = -.54 + .09 * i; k = math.exp(-((x - fx) / .17) ** 2) * pull; m = ramp(t, el + .5, el + 1.2) * (1 - k); F["line"].append(((x, Y - .37, (ZU + ZL_) / 2), (1, 1, .17 * m), (0, 0, 0)))
            if pull > .1: F["dot"] += [((fx + .13 * s * (1 - v * .6), Y - .42, lerp(ZL_ + .05, tip + .04, v)), .8 * pull * math.sin(P * v), (0, 0, 0)) for i in range(5) for s in (-1, 0, 1) for v in [(t * .8 + i / 5 + .1 * s) % 1]]
            S["cnt"].pop(t, cc); lv = 10 - 4 * ramp(t, mi - .1, mi + .4); lv = lv if t > cc + .1 else -1; led = t > w("chip", "here") - .15
        # --- the grid from the front
        if front:
            ph = phone if not tease else -9; tn = w("phone", "thin") - .2; pic = w("phone", "picture") - .3; ac, dn, cr = w("grid", "across") - .35, w("grid", "down") - .35, w("grid", "crossing") - .2; as_, wk, he = w("scan", "asks") - .1, w("scan", "weak") - .25, w("scan", "here") - .2; mv, sw = w("swipe", "move") - .1, w("swipe", "swipe") + .5; gv, no = w("glove", "glove") - .35, w("glove", "nothing") - .15
            full = tease or t > pic; P0 = (GX[1], GZ[4]); x, z = P0
            if swipe <= t < glove: u = .5 - .5 * math.cos(P * min(2, max(0, (t - mv) / max(.8, (sw - mv) / 2)))); x, z = lerp(GX[1], GX[4], u), GZ[4] - (GZ[4] - GZ[2]) * u + .10 * math.sin(P * u)
            if full: tt = t if t < s0 else t - (pic if t < end else end); u = .5 - .5 * math.cos(tt * 2.2); x, z = lerp(-.42, .36, u), 1.62
            fade = 1 - ramp(t, tn, tn + .5) if t >= phone else 1
            if not full:
                S["pane"].pop(t, grid); [q.pop(t, dn + .07 * i) for i, q in enumerate(S["col"])]; [q.pop(t, ac + .07 * i) for i, q in enumerate(S["row"])]
                if fade < 1: 
                    for q in S["col"]: q.e.scale = (max(.06, fade), 1, 1)
                    for q in S["row"]: q.e.scale = (1, 1, max(.06, fade))
                touch = swipe - 9 < t and t > as_ + .1; bare = t < gv
                k_on = ramp(t, cr, cr + .4) * fade; fin_in = 1 - ramp(t, as_, as_ + .5); away = 0 if bare else 1
                n = int((t - as_) / .055) if t > as_ else -1
                for j, zz in enumerate(GZ):
                    for i, xx in enumerate(GX):
                        d2 = (xx - x) ** 2 + (zz - z) ** 2; weak = math.exp(-d2 / .022) * (1 - fin_in) * (1 - away) if t > as_ else 0; m = 1.15 * k_on * (1 - .85 * weak); pl = "dot" if weak > .45 and t > wk else "cool"; hot = n >= 0 and n % 36 == (5 - j) * 6 + i and t < phone; F["dot" if hot else pl].append(((xx, Y - .13, zz), (1.7 if hot else max(m, .9 * k_on) if pl == "dot" else m), (0, 0, 0)))
                if t > he and bare and fade > .5:   # the row and the column of the finger light up: that is how the chip knows the place
                    nx, nz = min(GX, key=lambda q: abs(q - x)), min(GZ, key=lambda q: abs(q - z)); F["dot"] += [((-.78 + .062 * i, Y - .12, nz), 1.0, (0, 0, 0)) for i in range(26)] + [((nx, Y - .12, 1.34 + .062 * i), 1.0, (0, 0, 0)) for i in range(24)]
                if t > he and bare and fade > .5: r = (t * 1.3) % 1; F["ring"].append(((x, Y - .15, z), .12 + .16 * r, (0, 0, 0)))
                if bare and t > as_: S["f2"].show(1); S["f2"].e.location = (x + .02, Y - .16 - .6 * fin_in, z - .02 - .5 * fin_in)
                elif not bare and t < phone + .1: S["f3"].pop(t, gv, phone); tap = .05 * abs(math.sin((t - no) * 6)) if t > no else 0; S["f3"].e.location = (x + .02, Y - .24 - tap, z - .02)
            else:
                S["phone"].show(1) if tease else S["phone"].pop(t, pic); S["boat"].e.location = (x, -.085, -.34); S["f2"].show(1 if tease or t > w("phone", "phone") - .4 else 0); S["f2"].e.location = (x + .02, Y - .20, z + .05); r = (t * 1.4) % 1; vis = tease or t > w("phone", "phone") - .4
                if vis: F["ring"].append(((x, Y - .21, z + .05), .10 + .16 * r, (0, 0, 0)))
                else: S["boat"].e.location = (-.2, -.085, -.34)
        for i, o in enumerate(S["lv"]): o.hide_render = not (S["cnt"].e.scale.x > .01 and lv >= i + .5)
        on = S["cnt"].e.scale.x > .01; S["led1"].hide_render, S["led0"].hide_render = not (on and led), not on or bool(led)
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("fing", "conducts"), w("chip", "here"), w("scan", "here"), w("swipe", "swipe"), w("phone", "phone")), (w("glove", "nothing") - .1,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, fill, fing, chip, grid, scan, swipe, glove, phone, end, fin = (w(k) - .12 for k in "start fill fing chip grid scan swipe glove phone end end2".split()); wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.10, 0, 2.14), 45); mid = lambda x=0, d=-8.0, z=2.06: (g(x, d, 2.45), g(-.04, 0, z), 46)
        return [(-1, *mid(.4, -8.6)), (s0, *mid(.1, -8.3)), (s0 + .04, *wide(-.3)), (fill, *mid(.2, -7.8, 1.98)), (w("fill", "electrons"), g(-.2, -7.4, 2.35), g(-.12, 0, 1.94), 46), (fing, g(.1, -7.6, 2.4), g(-.06, 0, 2.04), 46), (w("fing", "pulls"), g(.2, -6.8, 2.35), g(.05, 0, 2.02), 46), (chip, *mid(.2, -7.8, 2.02)), (w("chip", "missing"), g(.5, -7.6, 2.4), g(.16, 0, 2.02), 46), (grid, *mid(.4, -8.2)),
                (grid + .04, *mid(-.3, -8.4, 2.12)), (scan, *mid(.1, -8.0, 2.12)), (w("scan", "weak"), g(.1, -7.2, 2.4), g(-.04, 0, 2.12), 46), (swipe, *mid(.2, -7.7, 2.12)), (glove, *mid(-.2, -8.0, 2.12)), (phone, *mid(.2, -8.0, 2.12)), (w("phone", "phone"), *mid(.3, -7.7, 2.12)), (end, *mid(-.1, -7.9, 2.12)), (end + .04, *mid(.4, -8.5)), (fin, *mid(.1, -8.3)), (fin + .04, *wide(.2)), (self.end + 2, g(.4, -8.0, 2.4), g(-.02, 0, 2.02), 46)]
