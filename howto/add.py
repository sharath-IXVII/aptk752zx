"""The adding machine: two buttons, two lamps, and behind the cover the two real circuits: switches in a row (both = carry) and the staircase circuit (only one = sum). Then four boxes add 5 + 3."""
from kit import *

Y = -7.5; XA, XB_ = -.50, .16; X2, X1 = .42, 1.0; ZS, ZR, ZN = 2.12, 1.64, 2.50   # buttons, lamps (two, one), the row circuit, the staircase circuit, the minus wire
SEG = {0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc", 5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg", 9: "abcdfg"}


class Digit:
    """A seven-segment digit that can show any number."""
    def __init__(self, at, h, m, par=None):
        w = h * .5; t = h * .13; self.p = Part(par, at); P_ = dict(a=(0, h / 2, 0), g=(0, 0, 0), d=(0, -h / 2, 0), b=(w / 2, h / 4, 1), c=(w / 2, -h / 4, 1), f=(-w / 2, h / 4, 1), e=(-w / 2, -h / 4, 1)); self.s = {k: self.p.add(box(*((t, .02, h * .42) if v else (w * .86, .02, t)), 0), m, at=(x, 0, z)) for k, (x, z, v) in P_.items()}
    def show(self, n): [setattr(o, "hide_render", n is None or k not in SEG[n]) for k, o in self.s.items()]


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm"); SUN = .40
    def build(self):
        S, c = self.S, self.c; iron, dark, light, brass, orange, white = (c[k] for k in "iron dark light brass orange white".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); self.on, self.off = mat("#ffe98c", glow=1.4), mat("#c3cedb"); ca, cb = mat("#ff9d3a"), mat("#3fc6b4"); num = mat("#ffd24a", glow=1.25); P_ = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at)); y = Y - .05
        W = lambda q, m, *p: q.add(tube([Vector((x, y, z)) for x, z in p], .024, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#34306a")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("cover", (0, Y - .22, 1.92)); q.add(box(2.50, .06, 1.24, .02), mat(["#3f9c98", "#4fb0a8"], "metal")); [q.add(cyl(.045, .03, "y", 16, at=(a * 1.13, -.04, b * .52)), brass) for a in (-1, 1) for b in (-1, 1)]; [q.add(rod((-.95 + .16 * i, -.035, -.30), (-.80 + .16 * i, -.035, -.02), .014, 6), mat("#2f7d7c")) for i in range(5)]
        S["q"] = Digit((0, 0, 0), .1, num); S["q"].show(None); q = P_("plate", (-.62, Y - .27, 2.17)); q.add(box(.70, .05, .62, .03), dark); S["sum"] = Digit((-.62, Y - .32, 2.17), .40, num); S["ten"] = Digit((-.80, Y - .32, 2.17), .40, num), Digit((-.47, Y - .32, 2.17), .40, num)
        # two lamps with their worth, 2 and 1
        def lamp(k, x): q = P_(k, (x, Y - .10, 2.60)); q.add(cyl(.13, .14, "z", 24, at=(0, 0, .02)), brass); g = [(.10, .08), (.13, .14), (.22, .30), (.24, .42), (.20, .55), (.10, .64), (0, .66)]; S[k + "on"] = q.add(lathe(g, "z", 32), self.on, smooth=True); S[k + "off"] = q.add(lathe(g, "z", 32), self.off, smooth=True)
        lamp("l2", X2); lamp("l1", X1)
        for k, x, n in (("t2", X2, 2), ("t1", X1, 1)): q = P_(k, (x, Y - .16, 3.52)); q.add(box(.30, .05, .34, .03), white); d = Digit((x, Y - .20, 3.52), .20, mat("#28406e")); d.show(n); S[k + "d"] = d
        for k, x in (("r2", X2), ("r1", X1)): q = P_(k, (x, Y - .12, 2.98)); [q.add(box(.10, .02, .03, 0), mat("#ffd93a", glow=1.25), at=(.36 * math.cos(a), 0, .36 * math.sin(a)), rot=(0, -a, 0)) for i in range(10) for a in [TAU * i / 10 + .31]]
        # buttons with 0 / 1
        for k, x, m in (("A", XA, ca), ("B", XB_, cb)): q = P_("bt" + k, (x, Y - .92, .70)); q.add(box(.58, .40, .05, .01, at=(0, 0, -.02)), c["wood3"]); q.add(box(.50, .34, .34, .03, at=(0, 0, .17)), dark); S["cap" + k] = q.add(cyl(.17, .14, "z", 28, bev=.02), m, at=(0, 0, .40)); S["dg" + k] = Digit((x, Y - 1.11, .875), .20, num); S["dg" + k].show(None)
        # the circuits: battery, bus, row of two contacts, staircase, minus
        q = P_("w0"); q.add(cyl(.13, .44, "z", 28, at=(-1.12, Y - .10, 1.98)), dark); q.add(cyl(.132, .14, "z", 28, at=(-1.12, Y - .10, 1.72)), orange); q.add(cyl(.05, .05, "z", 18, at=(-1.12, Y - .10, 1.63)), light); [q.add(box(*s, 0), white, at=(-1.12, Y - .235, 1.72)) for s in ((.08, .012, .022), (.022, .012, .08))]; q.add(box(.08, .012, .022, 0), white, at=(-1.12, Y - .235, 2.10))
        W(q, blue, (-1.12, 2.20), (-1.12, ZN), (X1 - .10, ZN), (X1 - .10, 2.60)); W(q, blue, (X2 - .10, ZN), (X2 - .10, 2.60)); W(q, red, (-1.12, 1.62), (-1.12, 1.44), (-.86, 1.44), (-.86, 1.60))
        q = P_("wrow"); W(q, red, (-.86, 1.60), (-.86, ZS), (-.66, ZS)); W(q, red, (-.36, ZS), (0, ZS)); W(q, red, (.30, ZS), (X2 + .06, ZS), (X2 + .06, 2.56)); [q.add(ball(.04, (x, y, ZS), sub=2), white) for x in (-.66, -.36, 0, .30)]
        q = P_("wst"); W(q, red, (-.86, ZR), (-.66, ZR)); [W(q, red, (-.36, ZR + s), (0, ZR + s)) for s in (-.13, .13)]; W(q, red, (.30, ZR), (X1 + .06, ZR), (X1 + .06, 2.56)); [q.add(ball(.04, (x, y, z), sub=2), white) for x, z in ((-.66, ZR), (-.36, ZR + .13), (-.36, ZR - .13), (0, ZR + .13), (0, ZR - .13), (.30, ZR))]
        S["lv"] = {k: self.stick(.034, m) for k, m in (("ra", ca), ("rb", cb), ("sa", ca), ("sb", cb))}
        # four boxes side by side: 8 4 2 1
        S["col"] = []
        for i, x in enumerate((-1.02, -.34, .34, 1.02)):
            q = Part(None, (x, Y - .25, 1.175)); q.add(box(.58, .40, .62, .03, at=(0, 0, .80)), mat(["#3f9c98", "#4fb0a8"], "metal")); q.add(box(.44, .05, .10, .01, at=(0, -.21, .80)), dark); [q.add(rod((0, 0, a), (0, 0, b), .03, 10), iron) for a, b in ((.40, .52), (1.10, 1.26))]; L_ = {}
            for k, z in (("a", 1.98), ("b", 1.42), ("s", .24)): L_[k] = tuple(q.add(ball(.17, (0, -.05, z), sub=3), m, smooth=True) for m in (self.on, self.off)); q.add(cyl(.10, .08, "z", 18, at=(0, -.05, z - .19)), brass)
            S["col"].append((q, L_))
        q = P_("disp", (0, Y - .20, 3.60)); q.add(box(2.10, .08, .56, .04), dark); S["d5"], S["d3"], S["d8"] = (Digit((x, Y - .26, 3.60), .34, num) for x in (-.78, -.12, .72)); q = P_("sg1", (-.45, Y - .26, 3.60)); q.add(box(.18, .02, .04, 0), white); q.add(box(.04, .02, .18, 0), white); q = P_("sg2", (.30, Y - .26, 3.60)); [q.add(box(.18, .02, .04, 0), white, at=(0, 0, z)) for z in (-.05, .05)]
        # phone full of little switches
        a, b = mat("#ffe14a", glow=1.2), mat("#2f5f8a", glow=.8); q = P_("phone", (0, Y - .5, 2.30)); q.add(box(1.24, .10, 2.10, .06), dark); q.add(box(1.12, .02, 1.94, .02, at=(0, -.05, 0)), mat("#141833")); S["cell"] = [[q.add(box(.10, .012, .10, .004), m, at=(-.46 + .131 * i, -.066, -.86 + .131 * j)) for m in (a, b)] for j in range(14) for i in range(8)]
        self.mechanic((-1.75, Y + 1.0, 1.0))

    def motion(self): pass

    def bulb(self, k, lit, vis, t):
        S = self.S; S[k + "on"].hide_render, S[k + "off"].hide_render = not (vis and lit), not vis or bool(lit); S["r" + k[1]].show((.92 + .08 * math.sin(t * 9)) if vis and lit else 0)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; lp, two, car, who, st, tr, big, chip, end, fin = w("lamp") - .12, w("two"), w("carry"), w("who"), w("stair"), w("try"), w("big") - .1, w("chip") - .1, w("end") - .12, w("end2") - .12; tease = t < lp; full = tease or end <= t < fin; box_ = big <= t < chip; ph = chip <= t < end; far = box_ or ph; last = t >= fin
        S["bench"].show(1); S["board"].show(0 if far else 1); self.puff((0, Y - .7, 2.1), lp, 1.9, 18); self.puff((0, Y - .7, 2.1), big, 1.9, 18); self.puff((0, Y - .7, 2.1), chip, 1.6, 16); self.puff((0, Y - .7, 2.1), fin, 1.9, 18)
        vis = lambda k, a, b=1e9: S[k].show(1) if full else S[k].show(0) if far else S[k].pop(t, a, b)
        op = w("who", "decides") - .1; u = ramp(t, op, op + .6); S["cover"].show(1 if last or not far and not full and t < op + .7 else 0); u = 0 if last else u; S["cover"].e.location.z = 1.92 - 1.5 * u; S["cover"].e.location.y = Y - .22 - .9 * math.sin(P * min(1, u))
        # who is pressed when: (time, A, B, left lamp, right lamp); from the circuits on, the lamps follow the switches
        pl = [w("try", "plus", n) for n in range(3)]; K = [(-1, 0, 0), (.9, 1, 0), (w("come", "adds") - .1, 1, 1), (lp, 0, 0), (w("lamp", "on") - .1, 1, 0), (two, 0, 0), (w("who", "both") - .3, 1, 0), (w("who", "both") - .05, 1, 1), (st - .1, 0, 0), (w("stair", "on") - .1, 1, 0), (w("stair", "other") - .05, 1, 1), (tr - .1, 0, 0), (pl[0] - .3, 1, 0), (pl[1] - .3, 0, 1), (pl[2] - .3, 1, 1), (fin, 0, 0), (w("end2", "switch") - .1, 1, 0)]
        a, b = next(k[1:] for k in reversed(K) if k[0] <= t); l2, l1 = a and b, a != b
        if two <= t < who: l2, l1 = (0, t < w("two", "second") - .3) if t < w("two", "counts") - .1 else (1, 0) if t < car else (0, 1) if t < w("carry", "off") - .1 else (0, 0) if t < w("carry", "left") - .1 else (1, 0)
        if who <= t < w("who", "row"): l2, l1 = 1, 0
        if who <= t < st - .1: l1 = 0
        if w("who", "row") <= t < w("who", "both") - .3: l2 = 0
        v1 = not far and (full or t > w("lamp", "lamp") - .3); v2 = not far and not last and (full or t > w("two", "second") - .3); vis("l1", w("lamp", "lamp") - .3); vis("t1", w("two", "second")) if not last else S["t1"].show(0); vis("l2", w("two", "second") - .3, fin); vis("t2", w("two", "second")) if not last else S["t2"].show(0); self.bulb("l2", l2, v2, t); self.bulb("l1", l1, v1, t)
        for k in ("t1", "t2"): S[k + "d"].show(int(k[1]) if S[k].e.scale.x > .5 and not far and not last and (full or t > w("two", "second") + .1) else None)
        vis("btA", w("lamp", "switch") - .3); vis("btB", w("who", "both") - .9, fin) if not last else S["btB"].show(0)
        for k, v in (("A", a), ("B", b)): S["cap" + k].location.z = .40 - .07 * v; ok = not far and (full or t > (w("lamp", "switch") if k == "A" else w("who", "both") - .6)) and not (last and k == "B"); S["dg" + k].show(int(v) if ok else None)
        dv = not far and not full and w("lamp", "means") - .3 < t < op; S["plate"].show(1 if dv else 0); S["sum"].show(None if not dv else 2 * int(bool(l2)) + int(bool(l1)) if t < w("carry", "nine") - .3 or t > w("carry", "carry") + .9 else 9 if t < w("carry", "nine") + .7 else None); tn = dv and w("carry", "nine") + .7 <= t <= w("carry", "carry") + .9; S["ten"][0].show(1 if tn else None); S["ten"][1].show(0 if tn else None)
        cv = full or op < t < big; S["w0"].show(1 if cv else 0); vis("wrow", w("who", "row") - .35, fin) if not last else S["wrow"].show(0); sh = w("stair", "staircase") - .35; vis("wst", sh) if not last else S["wst"].show(0)
        y = Y - .05
        def lever(k, on, p0, p1): self.span(S["lv"][k], (p0[0], y - .03, p0[1]), (p1[0], y - .03, p1[1])) if on else S["lv"][k].show(0)
        r_ = not far and not last and (full or t > w("who", "row") - .1); s_ = not far and not last and (full or t > sh + .2); lever("ra", r_, (-.66, ZS), (-.37, ZS + .01 if a else ZS + .17)); lever("rb", r_, (0, ZS), (.29, ZS + .01 if b else ZS + .17)); lever("sa", s_, (-.66, ZR), (-.37, ZR + (.13 if a else -.13))); lever("sb", s_, (.30, ZR), (.01, ZR + (-.13 if b else .13)))
        p = lambda *q: [(x, Y - .14, z) for x, z in q]; back = [(-1.12, ZN), (-1.12, 2.2)]; src = [(-1.12, 1.62), (-1.12, 1.44), (-.86, 1.44)]
        if v2 and l2 and r_: F["dot"] += along(p(*src, (-.86, ZS), (X2 + .06, ZS), (X2 + .06, 2.60), (X2 - .10, 2.60), (X2 - .10, ZN), *back), 26, t, 1.4, 1.1)
        if v1 and l1 and s_: z = ZR + (.13 if a else -.13); F["warm" if 0 else "dot"] += along(p(*src, (-.86, ZR), (-.66, ZR), (-.36, z), (0, z), (.30, ZR), (X1 + .06, ZR), (X1 + .06, 2.60), (X1 - .10, 2.60), (X1 - .10, ZN), *back), 32, t, 1.4, 1.1)
        # four boxes: 0101 + 0011 = 1000, the carry hops from box to box
        f5, f3, hd, e8 = w("big", "five") - .1, w("big", "three") - .1, w("big", "hands"), w("big", "eight") - .1; bits = lambda n, i: (n >> (3 - i)) & 1
        for i, (q, L_) in enumerate(S["col"]):
            t0 = max(big + .1, w("big", "boxes") - .5) + .14 * (3 - i); q.pop(t, t0) if box_ else q.show(0); v = box_ and t > t0
            for k, n, u in (("a", 5, f5), ("b", 3, f3), ("s", 8, e8)): lit = bits(n, i) and t > u; L_[k][0].hide_render, L_[k][1].hide_render = not (v and lit), not v or bool(lit)
        X = [-1.02, -.34, .34, 1.02]
        for j in range(3):
            u = (t - hd - .30 * j) / .34
            if box_ and 0 <= u <= 1.0: F["cool"] += [((lerp(X[3 - j], X[2 - j], u), Y - .60, 1.98 + .30 * math.sin(P * u)), 3.6, (0, 0, 0))]
        S["disp"].pop(t, f5 - .3) if box_ else S["disp"].show(0); S["d5"].show(5 if box_ and t > f5 else None); S["d3"].show(3 if box_ and t > f3 else None); S["d8"].show(8 if box_ and t > e8 else None); [S[k].pop(t, u) if box_ else S[k].show(0) for k, u in (("sg1", w("big", "plus") - .1), ("sg2", hd))]
        S["phone"].pop(t, w("chip", "phone") - .5) if ph else S["phone"].show(0); fast = t > w("chip", "billions") - .1
        for i, (a_, b_) in enumerate(S["cell"]): k = (math.sin(i * 12.9898 + int(t * (9 if fast else 2) + i * .37) * 78.233) * 43758.5453) % 1 > .5; v = ph and t > w("chip", "phone") - .35; a_.hide_render = not (v and k); b_.hide_render = not (v and not k)
        self.moods(t, (1.0, w("who", "both"), w("try", "two"), w("big", "eight")), (w("two") + .2, w("who") + .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); lp, who, big, chip, end, fin = w("lamp") - .12, w("who"), w("big") - .1, w("chip") - .1, w("end") - .12, w("end2") - .12; wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.06, 0, 2.30), 45); near = lambda x=.3, d=-7.8: (g(x, d, 2.4), g(.0, 0, 2.28), 45)
        return [(-1, *wide(.8)), (lp, *wide(.3)), (lp + .04, *wide(-.2)), (w("lamp", "on"), g(.4, -7.6, 2.5), g(.20, 0, 2.32), 45), (w("two"), *near(.5)), (w("two", "counts"), g(.6, -7.0, 2.6), g(.28, 0, 2.45), 45), (w("carry", "left"), g(.6, -7.0, 2.6), g(.26, 0, 2.45), 45), (w("carry", "nine"), *near(.2)), (who, *wide(.0)), (w("who", "row"), *near(.2)), (w("who", "both") + .6, *near(.5)), (w("stair", "staircase"), *near(.3)), (w("stair", "other"), g(.1, -7.6, 2.3), g(.02, 0, 2.24), 45), (w("try"), *wide(.4)), (big, *wide(.0)),
                (big + .04, g(.4, -9.4, 2.6), g(-.02, 0, 2.42), 45), (w("big", "hands"), g(.0, -8.6, 2.6), g(0, 0, 2.45), 45), (w("big", "eight") + .3, g(.2, -9.0, 2.6), g(0, 0, 2.42), 45), (chip, g(.4, -9.0, 2.6), g(0, 0, 2.42), 45), (chip + .04, g(.6, -7.8, 2.5), g(-.05, 0, 2.28), 45), (w("chip", "billions") + .4, g(.2, -6.2, 2.4), g(0, 0, 2.30), 45), (end, g(.2, -6.0, 2.4), g(0, 0, 2.30), 45), (end + .04, *wide(.7)), (fin, *wide(.4)), (fin + .04, *wide(.2)), (self.end + 2, g(.4, -8.2, 2.5), g(.05, 0, 2.28), 45)]
