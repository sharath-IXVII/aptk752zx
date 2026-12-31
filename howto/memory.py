"""A circuit that remembers: battery, forget button (normally closed), press button, lamp, and next to the lamp a coil that pulls an iron switch lying across the press button (self-holding relay). Then two inverters in a ring, eight bits for the letter A, a phone.
One real circuit all the time: + > red button > (green button or iron switch) > lamp and coil side by side > minus."""
from kit import *
from add import Digit

Y = -7.5; FY = Y - .16
XB, ZT, ZB = -1.12, 2.44, 1.32             # battery, plus rail, minus rail
R0, R1, N1, G0, G1 = -.86, -.60, -.44, -.30, -.02   # red button, node, green button
XV, XL = .78, 1.04                         # wire down to the coil, lamp
PX, PZ, CX, KX = -.10, 1.98, .36, .62      # iron switch: turning point; coil; contact
ZC = 1.56                                  # middle of the coil
CELL = "01000001"


class Movie(Film):
    USE = ("puff", "dot", "cool"); SUN = .45
    def build(self):
        S, c = self.S, self.c; iron, dark, light, brass, orange, white = (c[k] for k in "iron dark light brass orange white".split()); red, blue, hot = mat("#ff6a4d"), mat("#4f9be8"), mat("#ff9d3a"); S["bench"] = self.bench((0, Y), 1.35); self.on, self.off = mat("#ffe98c", glow=1.4), mat("#c3cedb"); num = mat("#ffd24a", glow=1.25); y = Y - .05
        P_ = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at)); W = lambda q, m, *p: q.add(tube([Vector((x, y, z)) for x, z in p], .024, 10), m, smooth=True); dots = lambda q, *p: [q.add(ball(.042, (x, y, z), sub=2), white) for x, z in p]
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#2b3a72")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("bat", (XB, Y - .10, 1.86)); q.add(cyl(.13, .44, "z", 28), dark); q.add(cyl(.132, .14, "z", 28, at=(0, 0, .16)), orange); q.add(cyl(.05, .05, "z", 18, at=(0, 0, .25)), light); [q.add(box(*s, 0), white, at=(0, -.135, .16)) for s in ((.08, .012, .022), (.022, .012, .08))]; q.add(box(.08, .012, .022, 0), white, at=(0, -.135, -.14))
        # wires: the simple circuit, the piece where the red button comes in, coil, the two feeding wires of the trick
        q = P_("w0"); W(q, red, (XB, 2.08), (XB, ZT), (R0, ZT)); W(q, red, (R1, ZT), (G0, ZT)); W(q, red, (G1, ZT), (XL - .05, ZT), (XL - .05, 2.60)); W(q, blue, (XL + .05, 2.60), (XL + .05, ZB), (XB, ZB), (XB, 1.64)); dots(q, (G0, ZT), (G1, ZT))
        q = P_("wj"); W(q, red, (R0, ZT), (R1, ZT))
        q = P_("wc"); W(q, red, (XV, ZT), (XV, 1.78), (CX + .15, 1.78)); W(q, blue, (CX + .15, 1.38), (CX + .30, 1.38), (CX + .30, ZB)); dots(q, (XV, ZT), (CX + .30, ZB))
        q = P_("wh"); W(q, hot, (N1, ZT), (N1, PZ), (PX, PZ)); W(q, hot, (KX, 1.90), (XV, 1.90)); dots(q, (N1, ZT), (XV, 1.90))
        q = P_("coil", (CX, Y - .12, ZC)); q.add(cyl(.075, .54, "z", 24), iron); [q.add(cyl(.17, .04, "z", 28, at=(0, 0, s * .23)), dark) for s in (-1, 1)]; [q.add(cyl(.148 if i % 2 else .138, .036, "z", 28, at=(0, 0, -.19 + .036 * i)), mat("#e08a45")) for i in range(11)]
        q = P_("post", (KX, Y - .12, 1.90)); q.add(cyl(.05, .05, "z", 18), brass); q.add(cyl(.024, .16, "z", 12, at=(0, .03, -.09)), light); q = P_("piv", (PX, Y - .12, PZ)); q.add(cyl(.055, .20, "y", 20), brass)
        q = P_("lev", (PX, Y - .14, PZ)); q.add(box(.78, .10, .055, .01, at=(.37, 0, 0)), mat("#aebccb")); q.add(ball(.045, (KX - PX, 0, -.03), sub=2), brass)
        q = P_("pull", (CX, Y - .34, 1.86)); [q.add(ringm(.115 + .10 * i, .075 + .10 * i, .03, "y", 32), mat("#d8f3ff", glow=1.7)) for i in range(3)]
        q = P_("lamp", (XL, Y - .10, 2.60)); q.add(cyl(.13, .14, "z", 24, at=(0, 0, .02)), brass); g = [(.10, .08), (.13, .14), (.22, .30), (.24, .42), (.20, .55), (.10, .64), (0, .66)]; S["on"], S["off"] = q.add(lathe(g, "z", 32), self.on, smooth=True), q.add(lathe(g, "z", 32), self.off, smooth=True)
        q = P_("rays", (XL, Y - .12, 2.98)); [q.add(box(.10, .02, .03, 0), mat("#ffd93a", glow=1.25), at=(.36 * math.cos(a), 0, .36 * math.sin(a)), rot=(0, -a, 0)) for i in range(10) for a in [TAU * i / 10 + .31]]
        # buttons: frame on the board, moving bar with cap; green makes contact when pressed, red breaks it
        for k, x, m, dz in (("G", (G0 + G1) / 2, mat("#3ccf74"), .12), ("R", (R0 + R1) / 2, mat("#ff4b3e"), -.012)):
            q = P_("f" + k, (x, Y - .02, 2.72)); q.add(box(.30, .22, .10, .02), dark); b = P_("b" + k, (x, Y - .10, ZT)); b.add(box(.32, .07, .035, .005, at=(0, 0, dz)), brass); b.add(cyl(.024, .40, "z", 12, at=(0, .03, dz + .22)), light); b.add(cyl(.14, .13, "z", 28, bev=.02, at=(0, .06, .50)), m)
        # a finger from above
        q = P_("fing"); skin = mat("#f0b48a"); q.add(rod((0, 0, .07), (.0, 0, .46), .062, 16), skin, smooth=True); q.add(ball(.063, (0, 0, .07), sub=3), skin, smooth=True); q.add(ball(.17, (.05, .02, .58), (1.1, 1, .9), sub=3), skin, smooth=True); [q.add(ball(.075, (.13 + .02 * i, -.10 + .08 * i, .47), sub=2), skin, smooth=True) for i in range(3)]; q.add(rod((.08, .02, .64), (.24, .04, 1.05), .13, 18), c["navy"], smooth=True)
        q = P_("plate", (.46, Y - .30, 3.14)); q.add(box(.50, .06, .66, .04), dark); S["val"] = Digit((.46, Y - .36, 3.14), .44, num)
        # two inverters that hold each other
        for k, x, m in (("i0", -.62, mat("#3f9c98")), ("i1", .62, mat("#c8663f"))): q = P_(k, (x, Y - .40, 2.36)); q.add(box(.74, .30, .90, .05), m); q.add(box(.52, .04, .62, .03, at=(0, -.15, 0)), dark); [q.add(box(.08, .06, .16, .005, at=(a, 0, s * .52)), light) for a in (-.22, 0, .22) for s in (-1, 1)]; S[k + "d"] = Digit((x, Y - .60, 2.36), .40, num)
        q = P_("ring")
        for s, m in ((1, hot), (-1, mat("#59c8ff"))): p = [Vector((-s * .62 * math.cos(P * i / 24), Y - .42, 2.36 + s * (.62 + .30 * math.sin(P * i / 24)))) for i in range(25)]; q.add(tube(p, .035, 10), m, smooth=True); e = p[-1]; q.add(lathe([(0, -.17 * s), (.11, 0), (0, .001 * s)], "z", 18), m, at=(e.x, e.y, e.z - .02 * s))
        S["cells"] = []
        for i, b in enumerate(CELL): q = Part(None, (-.88 + .29 * i, Y - .36, 1.86)); q.add(box(.265, .20, .50, .03), mat("#3f9c98") if i % 2 else mat("#4fb0a8")); q.add(box(.20, .03, .38, .02, at=(0, -.10, 0)), dark); S["cells"].append((q, Digit((-.88 + .29 * i, Y - .50, 1.86), .24, num if b == "1" else mat("#7fb2ff", glow=.8))))
        q = P_("let", (.13, Y - .36, 2.92)); q.add(box(1.12, .10, 1.20, .06), white); ink = mat("#28406e"); [q.add(rod((s * .36, -.08, -.40), (0, -.08, .42), .065, 12), ink, smooth=True) for s in (-1, 1)]; q.add(rod((-.20, -.08, -.10), (.20, -.08, -.10), .055, 12), ink, smooth=True)
        a, b = mat("#ffe14a", glow=1.2), mat("#2f5f8a", glow=.8); q = P_("phone", (0, Y - .5, 2.30)); q.add(box(1.24, .10, 2.10, .06), dark); q.add(box(1.12, .02, 1.94, .02, at=(0, -.05, 0)), mat("#141833")); S["bits"] = [[q.add(box(.10, .012, .10, .004), m, at=(-.46 + .131 * i, -.066, -.86 + .131 * j)) for m in (a, b)] for j in range(14) for i in range(8)]
        self.mechanic((-1.75, Y + 1.0, 1.0))

    def motion(self): pass

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1; s0, mag, hold, off, bit, chip, ph, end, fin = (w(k) - .12 for k in "start mag hold off bit chip phone end end2".split())
        tease = t < s0; full = tease or end <= t < fin; last = t >= fin; brd = t < chip or t >= end; S["bench"].show(1)
        for k in "board bat w0 wj wc wh coil post piv lev pull lamp rays fG bG fR bR fing plate i0 i1 ring let phone".split(): S[k].show(0)
        for k in ("val", "i0d", "i1d"): S[k].show(None)
        for q, d in S["cells"]: q.show(0); d.show(None)
        for a in (s0, chip, fin): self.puff((0, Y - .7, 2.1), a, 1.9, 18)
        self.puff((0, Y - .7, 2.1), ph, 1.6, 16)
        # who presses when: (button, down, up)
        R = w("come", "remember"); G = [(R - .95, R - .45), (w("start", "press") - .05, w("start", "go") - .05), (w("mag", "flows") - .3, hold - .05), (w("hold", "press") - .05, w("hold", "go") - .05), (w("bit", "one") - .35, w("bit", "one") - .02), (w("end2", "button") - .05, 1e9)]; K = [(w("off", "cuts") - .05, w("off", "lets") + .55), (w("bit", "zero") - .35, w("bit", "zero") + .1)]
        hasR = full or t > w("off", "second") - .3 and not last; trick = full or w("hold", "feeds") - .3 < t < chip; coil = full or w("mag", "coil") - .35 < t < chip
        dn = lambda sp: max([0] + [ramp(t, a - .07, a) * (1 - ramp(t, b, b + .07)) for a, b in sp]); g, r = dn(G), dn(K); g1, r1 = g > .8, r > .8
        # the state follows from the presses (memory only with the trick)
        ev = sorted([(a, 1) for a, b in G if a >= w("hold", "feeds") or b < s0] + [(s0, 0), (end, 1)] + [(a, 0) for a, b in K]); mem = trick and next((v for a, v in reversed(ev) if a <= t), 0); lit = bool((g1 or mem) and not r1)
        if brd:
            S["board"].show(1); self_ = S["bat"]; self_.show(1) if full or last else self_.pop(t, s0 + .1); vis = lambda k, a: S[k].show(1) if full else S[k].pop(t, a)
            if last: [S[k].show(1) for k in ("lamp", "w0", "wj", "fG", "bG")]
            else:
                vis("lamp", w("start", "lamp") - .3); vis("w0", w("start", "button") - .45)
                if full or t > w("start", "button") - .3: S["fG"].show(1); S["bG"].show(1)
                S["wj"].show(1 if not hasR and t > w("start", "button") - .3 else 0); vis("fR", w("off", "second") - .3)
                if hasR: S["bR"].show(1)
                for k, d in (("coil", 0), ("wc", .15), ("piv", .3), ("lev", .3), ("post", .3)): vis(k, w("mag", "coil") - .3 + d + (.45 if d == .3 and not full else 0))
                vis("wh", w("hold", "feeds") - .3)
            S["bG"].e.location.z = ZT - .115 * g; S["bR"].e.location.z = ZT - .115 * r
            # iron switch: pulled down by the coil
            pulled = 0
            if coil and not last:
                if full or mem: pulled = 1 if not r1 else 0
                if t < hold + .4 and not full: pulled = ramp(t, w("mag", "pulls") - .1, w("mag", "pulls") + .08) * (1 - ramp(t, hold - .05, hold + .1))
                elif not full: pulled = max(1 if lit else 0, 0)
                S["lev"].e.rotation_euler.y = lerp(-.17, .055, pulled)
                if lit and (full or t > w("mag", "magnet") - .15): S["pull"].show(.80 + .20 * math.sin(t * 8))
            # current
            pt = lambda *q: [(x, FY, z) for x, z in q]
            if lit:
                n = lambda *q: along(pt(*q), max(1, round(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(q, q[1:])) / .15)), t, 1.4, 1.1); red_ = coil and trick and not last
                F["dot"] += n((XB, 2.08), (XB, ZT), (N1, ZT)) + n((XV, ZT), (XL - .05, ZT), (XL - .05, 2.58)) + n((XL + .05, 2.58), (XL + .05, ZB), (XB, ZB), (XB, 1.64))
                if g1: F["dot"] += n((N1, ZT), (XV, ZT))
                if coil and not last: F["dot"] += n((XV, ZT if not (red_ and not g1) else 1.90), (XV, 1.78), (CX + .15, 1.78)) + n((CX + .15, 1.38), (CX + .30, 1.38), (CX + .30, ZB))
                if red_ and pulled > .5: F["dot"] += n((N1, ZT), (N1, PZ), (PX, PZ), (KX, 1.93), (KX, 1.90), (XV, 1.90)) + ([] if g1 else n((XV, 1.90), (XV, ZT)))
                S["rays"].show(.93 + .07 * math.sin(t * 9))
            # the finger
            for sp, x, z0 in ((G, (G0 + G1) / 2, ZT + .565), (K, (R0 + R1) / 2, ZT + .565)):
                for a, b in sp:
                    if a - .4 < t < b + .35: u = ramp(t, a - .4, a - .07); o = ramp(t, b + .02, b + .35); S["fing"].show(1); S["fing"].e.location = (x + .02, Y - .06, z0 - .115 * (g if sp is G else r) + .75 * (1 - u) + .75 * o)
            if bit < t < chip: S["plate"].pop(t, bit + .05); S["val"].show(int(lit) if t > bit + .25 else None)
        v = S["lamp"].e.scale.x > .01; S["on"].hide_render, S["off"].hide_render = not (v and lit and brd), not v or lit or not brd
        if chip <= t < ph:
            ei = w("chip", "eight") - .35; two = w("chip", "two") - .3; hd = w("chip", "hold") - .1; self.puff((0, Y - .7, 2.3), ei, 1.6, 16)
            if t < ei + .05:
                for i, k in enumerate(("i0", "i1")): S[k].pop(t, two + .15 * i); S[k + "d"].show((1, 0)[i] if t > two + .3 + .15 * i else None)
                S["ring"].show(1 if t > hd else 0)
                if t > hd:
                    for s, pl in ((1, "dot"), (-1, "cool")):
                        for i in range(6): u = (t * .7 + i / 6) % 1; F[pl].append(((-s * .62 * math.cos(P * u), Y - .50, 2.36 + s * (.62 + .30 * math.sin(P * u))), 1.7, (0, 0, 0)))
            else:
                for i, (q, d) in enumerate(S["cells"]): a = ei + .1 + .08 * i; q.pop(t, a); d.show(int(CELL[i]) if t > a + .15 else None)
                S["let"].pop(t, w("chip", "letter") - .2)
        if ph <= t < end:
            S["phone"].pop(t, ph + .05)
        for i, (a_, b_) in enumerate(S["bits"]): k = (math.sin(i * 12.9898 + int(t * 5 + i * .37) * 78.233) * 43758.5453) % 1 > .5; v = ph + .2 < t < end; a_.hide_render = not (v and k); b_.hide_render = not (v and not k)
        self.moods(t, (R, w("hold", "remembers"), w("bit", "bit"), w("chip", "letter")), (w("start", "forgets") - .1,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, mag, hold, off, bit, chip, ph, end, fin = (w(k) - .12 for k in "start mag hold off bit chip phone end end2".split()); wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.08, 0, 2.26), 45); mid = lambda x=.3, d=-7.6: (g(x, d, 2.5), g(.02, 0, 2.26), 45); rel = lambda x=.3, d=-6.2: (g(x, d, 2.3), g(.24, 0, 2.12), 45)
        return [(-1, *wide(.8)), (s0, *wide(.4)), (s0 + .04, *wide(-.2)), (w("start", "press"), *mid(.2, -8.2)), (w("start", "forgets") + .4, *mid(.4, -8.0)), (mag, *mid(.4, -8.0)), (w("mag", "coil"), *rel(.3, -7.0)), (w("mag", "pulls"), *rel(.4, -5.9)), (hold, *rel(.3, -6.4)), (w("hold", "feeds"), *rel(.2, -6.6)), (w("hold", "press"), *mid(.2, -7.6)), (w("hold", "remembers") + .3, *mid(.4, -7.4)),
                (off, *mid(.2, -7.6)), (w("off", "cuts"), g(-.1, -7.4, 2.5), g(-.08, 0, 2.26), 45), (w("off", "stays"), *mid(.3, -7.6)), (bit, g(.2, -8.4, 2.7), g(0, 0, 2.52), 45), (chip, g(.3, -8.0, 2.7), g(0, 0, 2.52), 45), (chip + .04, g(-.3, -8.2, 2.5), g(0, 0, 2.30), 45), (w("chip", "eight") - .35, g(.2, -7.6, 2.5), g(0, 0, 2.30), 45), (w("chip", "letter") + .4, g(.3, -8.0, 2.6), g(0, 0, 2.40), 45), (ph, g(.4, -8.0, 2.6), g(0, 0, 2.40), 45), (ph + .04, g(.6, -7.8, 2.5), g(-.05, 0, 2.28), 45),
                (end, g(.2, -6.8, 2.4), g(0, 0, 2.30), 45), (end + .04, *wide(.7)), (fin, *wide(.4)), (fin + .04, *wide(.2)), (self.end + 2, g(.4, -8.2, 2.5), g(.05, 0, 2.30), 45)]
