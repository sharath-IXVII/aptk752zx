"""Electricity from a magnet and a copper wire: coil and bulb, handle, water wheel, the long line with two transformers, the home, wind and steam."""
from kit import *

Y = -7.5
MG, CO, BU = Vector((-.62, Y, 1.84)), Vector((.26, Y, 1.84)), Vector((1.18, Y - .05, 1.18))   # magnet, coil, bulb on the bench
HUB = Vector((-3.0, Y + .42, 1.62)); RB, RS = .42, .15                                        # the big wheel and the two belt wheels
T1, T2, HX, TOP = 2.75, 13.2, 16.4, 3.72; TW = (5.0, 8.4, 11.6); ARM = 3.85                   # transformers, home, beam, towers
N = 9                                                                                         # turns of the coil
POOLS["fall"] = lambda: pool(70, ball(.5, sq=(.16, .16, .42), sub=2), mat("#59c8ff", glow=1)); POOLS["fire"] = lambda: pool(24, ball(.5, sq=(.5, .5, 1), sub=2), mat("#ff9a2e", glow=1.2)); POOLS["flux"] = lambda: pool(40, ball(.045, sub=2), mat("#59c8ff", glow=1.2)); POOLS["sweat"] = lambda: pool(10, ball(.03, sq=(1, 1, 1.5), sub=2), mat("#59c8ff", glow=1.05))


def sag(a, b, d, n=9): a, b = Vector(a), Vector(b); return [a.lerp(b, i / n) - Vector((0, 0, 4 * d * (i / n) * (1 - i / n))) for i in range(n + 1)]


class Movie(Film):
    USE = ("puff", "dot", "cool", "wind", "warm", "steam", "fall", "fire", "flux", "sweat")
    def bulb(self, at, k=1.0, down=False):
        """A bulb with three states: off, weak, bright (with rays)."""
        c = self.c; e = empty("bulb", None, at); e.scale = (k,) * 3; e.rotation_euler.x = P if down else 0; b = dict(e=e, base=Part(e), off=Part(e), weak=Part(e), on=Part(e), rays=Part(e))
        b["base"].add(cyl(.17, .10, "z", 28, bev=.02, at=(0, 0, .05)), c["white"]); b["base"].add(cyl(.085, .16, "z", 24, at=(0, 0, .18)), c["brass"]); g = [(0, .24), (.08, .24), (.10, .32), (.19, .44), (.225, .56), (.19, .70), (.10, .775), (0, .79)]
        for q, m in (("off", mat("#cfdcdd")), ("weak", mat("#d98a45", glow=.75)), ("on", mat("#ffe777", glow=1.25))): b[q].add(lathe(g, "z", 32), m, smooth=True)
        for i in range(12): a = TAU * i / 12; b["rays"].add(box(.17 if i % 2 else .11, .02, .028, 0), mat("#ffd93a", glow=1.2), at=(.42 * math.cos(a), 0, .55 + .42 * math.sin(a)), rot=(0, -a, 0))
        return b
    def glow(self, b, k, show=1.0, t=0):
        b["base"].show(show); s = "on" if k > .55 else "weak" if k > .12 else "off"
        for q in ("off", "weak", "on"): b[q].show(show if q == s else 0)
        b["rays"].show(0 if s != "on" else show * (.90 + .10 * math.sin(t * 9))); b["rays"].e.location.z = .55 * (1 - b["rays"].e.scale.x)
    def wire(self, pts, m, r=.024):
        q = Part(None)
        for a, b in zip(pts, pts[1:]): q.add(rod(tuple(a), tuple(b), r, 10), m, smooth=True); q.add(ball(r, tuple(b), sub=2), m, smooth=True)
        return q
    def trafo(self, x, left, right):
        """Two coils on one iron ring; left / right = turns."""
        c = self.c; q = Part(None, (x, Y, .0)); q.add(box(1.7, .9, .55, .03), mat("#a08872", "metal"), at=(0, 0, .275)); q.add(box(1.5, .5, .08, .01), c["wood3"], at=(0, 0, .59)); z = 1.40
        for s in (-1, 1): q.add(box(.24, .30, 1.44, .012), c["iron"], at=(s * .50, 0, z)); q.add(box(.76, .30, .24, .012), c["iron"], at=(0, 0, z + s * .60))
        for s, n in ((-1, left), (1, right)):
            h = .84 / n
            for i in range(n): q.add(ringm(.31 if n < 8 else .29, .19, h * .80, "z", 32, at=(s * .50, 0, z - .42 + h * (i + .5))), c["copper"] if n < 8 or i % 2 else mat("#e09a3a", "metal"), smooth=False)
        return q
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, copper, wood, wood2, wood3, white = (c[k] for k in "iron dark steel light brass copper wood wood2 wood3 white".split()); red, blue = mat("#d8432f"), mat("#3a78c9"); S["bench"] = self.bench((0, Y), 1.25)
        # the coil on its cradle, the reel of wire, the bulb and its two wires
        S["turn"] = []
        for i in range(N): q = Part(None, CO + Vector((-.27 + .0675 * i, 0, 0))); q.add(ringm(.42, .325, .056, "x", 44), copper if i % 2 else mat("#a94f25", "metal")); S["turn"].append(q)
        q = S["cradle"] = Part(None, (CO.x, Y, 1.18)); q.add(box(.66, .50, .10, .01), wood3, at=(0, 0, .05)); [q.add(box(.05, .44, .28, .01), wood2, at=(s * .335, 0, .20)) for s in (-1, 1)]
        def reel(at, k): q = Part(None, at); q.e.rotation_euler.z = -.95; [q.add(cyl(.44 * k, .06 * k, "y", 44, at=(0, y * k, 0)), wood3) for y in (-.26, .26)]; [q.add(cyl(.09 * k, .07 * k, "y", 24, at=(0, y * k, 0)), dark) for y in (-.27, .27)]; [q.add(ringm(.35 * k, .08 * k, .046 * k, "y", 44, at=(0, (-.207 + .046 * i) * k, 0)), copper if i % 2 else mat("#a94f25", "metal")) for i in range(10)]; return q
        S["reel"], S["again"] = reel((1.12, Y + .05, 1.46), .62), reel((.50, Y - .1, 1.63), 1.0); S["loose"] = self.stick(.016, copper, 8)
        S["b1"], S["b2"] = self.bulb(BU, 1.0), self.bulb((HX + .1, Y - .1, TOP - .12), 1.15, True); a = CO + Vector((.27, -.30, -.32)); b = CO + Vector((-.27, .30, -.32)); m = mat("#c43d2f"); m2 = mat("#2f3a55")
        S["p1"] = [a, a + Vector((.18, -.05, -.32)), BU + Vector((-.16, -.02, .05))]; S["p2"] = [b, Vector((.1, Y + .50, 1.205)), Vector((.95, Y + .45, 1.205)), BU + Vector((-.02, .17, .05))]; S["w1"], S["w2"] = self.wire(S["p1"], m), self.wire(S["p2"], m2)
        # the magnet: a straight one that slides, and it can turn on a shaft with a handle
        S["mag"] = empty("mag", None, MG); S["bar"] = Part(S["mag"]); S["bar"].add(box(.41, .22, .26, .02, at=(.205, 0, 0)), red); S["bar"].add(box(.41, .22, .26, .02, at=(-.205, 0, 0)), blue); [S["bar"].add(box(.05, .224, .264, .02, at=(s * .39, 0, 0)), light) for s in (-1, 1)]
        q = S["shaft"] = Part(S["mag"]); q.add(cyl(.045, 1.16, "y", 20, at=(0, .10, 0)), light); q.add(cyl(.10, .05, "y", 24, at=(0, -.135, 0)), brass)
        q = S["crank"] = Part(S["mag"]); q.add(box(.07, .05, .42, .01, at=(0, -.46, .17)), dark); q.add(cyl(.045, .24, "y", 18, at=(0, -.60, .34)), wood3)
        q = S["post"] = Part(None, (MG.x, Y, 0)); q.add(box(.12, .10, .78, .01), wood2, at=(0, .46, 1.56)); q.add(cyl(.09, .13, "y", 24, at=(0, .46, MG.z)), dark); q = S["pulley"] = Part(S["mag"]); q.add(ringm(RS + .02, .03, .09, "y", 30, at=(0, .62, 0)), wood3)
        # belt from the big wheel
        d = Vector((MG.x - HUB.x, 0, MG.z - HUB.z)); L = d.length; g = math.atan2(d.z, d.x); h = math.acos((RB - RS) / L); q = S["belt"] = Part(None); yb = Y + .62
        for s in (-1, 1): u = Vector((math.cos(g + s * h), 0, math.sin(g + s * h))); a, b = Vector((HUB.x, yb, HUB.z)) + u * (RB + .02), Vector((MG.x, yb, MG.z)) + u * (RS + .03); q.add(rod(tuple(a), tuple(b), .022, 10), dark)
        S["hub"] = empty("hub", None, HUB); q = S["hubp"] = Part(S["hub"]); q.add(ringm(RB, .05, .10, "y", 40, at=(0, .20, 0)), wood3); q.add(cyl(.07, .95, "y", 20), dark)
        q = S["stand"] = Part(None, (HUB.x, HUB.y, 0)); [q.add(rod((s * .55, .34, 0), (0, .34, HUB.z), .06, 10), wood2) for s in (-1, 1)]; [q.add(rod((s * .55, -.40, 0), (0, -.40, HUB.z), .06, 10), wood2) for s in (-1, 1)]
        # three things that can turn it: water wheel, wind rotor, steam turbine
        q = S["mill"] = Part(S["hub"]); [q.add(ringm(1.32, 1.20, .06, "y", 56, at=(0, y, 0)), wood) for y in (-.25, .13)]
        for i in range(8): a = TAU * i / 8; [q.add(box(1.24, .05, .09, .006), wood3, at=(.62 * math.cos(a), y, .62 * math.sin(a)), rot=(0, -a, 0)) for y in (-.25, .13)]
        for i in range(16): a = TAU * i / 16; q.add(box(.30, .38, .035, .004), wood2, at=(1.26 * math.cos(a), -.06, 1.26 * math.sin(a)), rot=(0, -a, 0))
        q = S["trough"] = Part(None, (-5.7, HUB.y - .06, 3.12)); q.add(box(2.9, .46, .06, .01), wood3); [q.add(box(2.9, .05, .20, .01), wood2, at=(0, s * .23, .07)) for s in (-1, 1)]; q.add(box(2.92, .40, .05, 0), mat("#4fb4e6"), at=(0, 0, .09)); [q.add(box(.12, .12, 3.0, .01), wood2, at=(x, .12, -1.55)) for x in (-1.0, .9)]
        q = S["pond"] = Part(None, (-4.2, HUB.y - .2, .03)); q.add(cyl(1.0, .05, "z", 40), mat("#4fb4e6")); [q.add(ball(.16, (1.03 * math.cos(a), 1.03 * math.sin(a), .02), (1.2, 1, .6), sub=2), mat("#a08872", "metal")) for a in [TAU * i / 14 for i in range(14)]]
        q = S["rotor"] = Part(S["hub"]); q.add(ball(.20, (0, -.52, 0), (1, 1.3, 1)), white, smooth=True)
        for i in range(3): a = TAU * i / 3 + .5; h = empty("bl", q.e, (0, -.48, 0)); h.rotation_euler = (0, -a, 0); q.add(box(1.55, .05, .24, .02), white, at=(.90, 0, .03), rot=(.35, 0, 0), parent=h); q.add(box(.12, .055, .245, .01), mat("#d8432f"), at=(1.56, 0, .03), rot=(.35, 0, 0), parent=h)
        q = S["turbine"] = Part(S["hub"]); q.add(cyl(.34, .20, "y", 36, at=(0, -.10, 0)), iron)
        for i in range(18): a = TAU * i / 18; q.add(box(.42, .24, .03, .003), light, at=(.52 * math.cos(a), -.10, .52 * math.sin(a)), rot=(.5, -a, 0))
        q.add(ringm(.78, .73, .05, "y", 48, at=(0, -.10, 0)), steel)
        q = S["boiler"] = Part(None, (-4.55, HUB.y - .12, 0)); q.add(lathe([(0, .75), (.46, .75), (.54, .85), (.54, 1.65), (.42, 1.92), (0, 2.02)], "z", 40), mat("#b0533a", "metal"), smooth=False); [q.add(ringm(.56, .53, .05, "z", 40, at=(0, 0, z)), brass) for z in (.92, 1.58)]; q.add(rod((0, 0, 1.95), (0, 0, 2.42), .075, 16), brass, smooth=True); q.add(rod((0, 0, 2.38), (.98, 0, 2.38), .075, 16), brass, smooth=True); q.add(ball(.10, (0, 0, 2.40), sub=2), brass, smooth=True)
        [q.add(box(.32, .30, .24, .03), mat("#8f7a6c", "metal"), at=(.52 * math.cos(a), .52 * math.sin(a), .12)) for a in [TAU * i / 9 for i in range(9)]]; r = random.Random(3); [q.add(ball(.11, (r.gauss(0, .16), r.gauss(-.1, .14), .10 + .10 * r.random()), (1.2, 1, .8), sub=1), dark) for i in range(12)]
        # transformers, towers, long wires (cold and hot), the home
        S["t1"], S["t2"] = self.trafo(T1, 4, 14), self.trafo(T2, 14, 4); q = S["towers"] = Part(None, (0, Y, 0))
        for x in TW:
            f = lambda z: .50 * (1 - z / 4.9)
            for sx in (-1, 1):
                for sy in (-1, 1): q.add(rod((x + sx * f(0), sy * f(0), 0), (x + sx * f(4.3), sy * f(4.3), 4.3), .035, 8), steel)
            for i in range(5):
                z0, z1 = .86 * i, .86 * (i + 1); s = 1 if i % 2 else -1
                for y in (-1, 1): q.add(rod((x - s * f(z0), y * f(z0), z0), (x + s * f(z1), y * f(z1), z1), .022, 6), steel); q.add(rod((x - f(z1), y * f(z1), z1), (x + f(z1), y * f(z1), z1), .022, 6), steel)
            q.add(box(.10, 1.7, .09, .01), steel, at=(x, 0, ARM + .22)); [q.add(cyl(.055, .20, "z", 14, at=(x, s * .74, ARM + .09)), mat("#a8452f")) for s in (-1, 1)]
        F, B = -.74, .74; hm = [Vector((TW[0], Y + F, ARM)), Vector((TW[-1], Y + F, ARM))]; S["span"] = {}
        def line(y, first, last): p = [Vector(first), *sag(first, (TW[0], Y + y, ARM), .12)[1:]]; [p.extend(sag((a, Y + y, ARM), (b, Y + y, ARM), .30)[1:]) for a, b in zip(TW, TW[1:])]; return p + sag((TW[-1], Y + y, ARM), last, .12)[1:]
        beam = [Vector((HX - 1.8, Y - .20, TOP + .02)), Vector((HX + .02, Y - .20, TOP + .02)), Vector((HX + .1, Y - .1, TOP - .12))]
        S["gen"] = [a := CO + Vector((.27, -.30, -.32)), a + Vector((.20, -.08, -.32)), Vector((1.6, Y - .42, 1.21))]
        self.P = dict(direct=S["gen"] + line(F, (1.6, Y - .42, 1.21), beam[0]) + beam[1:], g1=S["gen"] + [Vector((T1 - .50, Y - .33, 1.05))], high=line(F, (T1 + .50, Y - .31, 1.80), (T2 - .50, Y - .31, 1.80)), low=sag((T2 + .50, Y - .33, 1.05), beam[0], .12) + beam[1:])
        back = [CO + Vector((-.27, .30, -.32)), Vector((.1, Y + .50, 1.205)), Vector((1.6, Y + .46, 1.21))]; self.Q = dict(direct=back + line(B, back[-1], (HX - 1.8, Y + .2, TOP + .02)), g1=back + [Vector((T1 - .50, Y + .33, 1.05))], high=line(B, (T1 + .50, Y + .31, 1.80), (T2 - .50, Y + .31, 1.80)), low=sag((T2 + .50, Y + .33, 1.05), (HX - 1.8, Y + .2, TOP + .02), .12))
        cold, hot = mat("#3a3f47"), mat("#ff5a34", glow=1.15); S["cold"] = {k: self.wire(v, cold, .028) for k, v in self.P.items()}; S["ret"] = {k: self.wire(v, cold, .024) for k, v in self.Q.items()}; S["hot"] = self.wire(self.P["direct"][4:-3], hot, .040)
        H = S["house"] = Part(None, (HX, Y, 0)); tile = [mat("#7a5aa6"), mat("#69498f"), mat("#8d6cb8")]
        for s in (-1, 1): H.add(box(.17, .17, TOP, .015), wood2, at=(s * 1.78, -.1, TOP / 2)); H.add(box(.34, .34, .16, .02), mat("#a08872", "metal"), at=(s * 1.78, -.1, .06)); H.add(box(.12, 1.7, .12, .01), wood3, at=(s * 1.5, .1, TOP + .24))
        H.add(box(4.1, .2, .2, .015), wood, at=(0, -.1, TOP + .1)); H.add(box(3.7, .12, TOP, .01), mat("#e6a98a"), at=(0, .95, TOP / 2)); H.add(box(3.74, .16, .45, .01), mat("#a8658f"), at=(0, .93, .22)); H.add(box(.86, .06, 1.75, .01), wood2, at=(.98, .87, .88)); H.add(box(.72, .05, 1.60, .01), wood3, at=(.98, .84, .86)); H.add(ball(.04, (.72, .80, .85), sub=2), brass, smooth=True); H.add(box(.86, .06, .80, .01), wood2, at=(-.95, .87, 1.95)); H.add(box(.72, .05, .66, 0), mat("#4a4f8c"), at=(-.95, .84, 1.95)); [H.add(box(*q, 0), wood2, at=(-.95, .81, 1.95)) for q in ((.05, .04, .66), (.72, .04, .05))]
        for s in (-1, 1):
            for r in range(5):
                for i in range(15): H.add(cyl(.145, .26, "y", 12, r2=.125), tile[(i * 5 + r * 3) % 3], at=(-1.96 + .28 * i, .1 + s * (.12 + .21 * r), TOP + .66 - .095 * r), rot=(-s * .42, 0, 0))
        H.add(box(4.3, .2, .1, .04), tile[1], at=(0, .1, TOP + .80)); H.add(box(1.0, .6, .07, .01), wood, at=(.35, -.25, 1.02)); [H.add(box(.08, .08, 1.0, .01), wood2, at=(.35 + x, -.25 + y, .5)) for x in (-.42, .42) for y in (-.22, .22)]; [H.add(box(.34, .24, .05, .01), mat(m), at=(.30 + .02 * i, -.28, 1.08 + .055 * i), rot=(0, 0, .2 * i)) for i, m in enumerate(("#c04a35", "#3f7fa8", "#e2b24a"))]
        S["man"], S["head"], S["arms"] = driver(None, (-1.58, Y + 1.15, 1.0)); S["man"].e.rotation_euler.z = -.70; S["man"].add(box(.6, .6, 1.0, .02), wood3, at=(0, 0, -.5)); S["man2"], S["head2"], S["arms2"] = driver(None, (HX - .72, Y - .30, .62)); S["man2"].e.rotation_euler.z = -.55; S["man2"].add(box(.56, .56, .62, .02), wood3, at=(0, 0, -.31))
    def motion(self):
        w, q, h = self.w, self.q, self.hold; a = w("hand", "spin"); b = w("hand", "arm") - .1; c = w("water", "wheel") + .15; fin = w("end2") - .05; gap = lambda x: h(x - .15, x + .35, .2)
        self.V = 8 * h(-1, w("wire") - .3, .25) + 7.5 * h(a, b, .5) + 2.2 * h(b, w("water") - .2, .4) + 8 * q(c, c + .9) * (1 - q(fin - .3, fin)) * (1 - .8 * gap(w("wind"))) * (1 - .8 * gap(w("wind", "steam"))); self.TH = self.turned(self.V)
    def slide(self, t):
        """Where the magnet is while we move it by hand, and how fast (-1..1)."""
        w = self.w; m = w("mag", "move") - .05; e = w("hand") - .15; far = -.10; f = 1.15 * TAU
        if t < m: return far, 0
        k = ramp(t, m, m + .3) * (1 - ramp(t, e - .25, e)); s = f * (t - m); return far + .50 * (1 - math.cos(s)) / 2 * k, k * math.sin(s)
    def act(self, t):
        S, w, F = self.S, self.w, self.F; th, v = self.at(self.TH, t), self.at(self.V, t); s0 = w("wire") - .2; ww, tb, tm, th0 = w("wire", "wind") - .1, w("wire", "connect") - .15, w("mag", "bring") - .1, w("hand") - .1; tw, tf, tt, tl, td, tn, ts, fin = w("water") - .1, w("far") - .1, w("trafo") - .1, w("line") - .1, w("down", "second") - .2, w("wind") - .1, w("wind", "steam") - .25, w("end2") - .15
        intro = t < s0; body = t < fin; spin = intro or t > th0 + .1
        def on(q, a, b=1e9): q.show(1) if intro else q.pop(t, a, min(b, fin)) if t < fin + .25 else q.show(0)
        S["bench"].show(1); self.puff((0, Y - .4, 1.7), s0, 1.5, 16)
        # winding
        done = max(ww + 1.3, w("wire", "coil") + .1); k = (t - ww) / (done - ww) * N; S["cradle"].show(1 if intro else 0) if t < s0 + .1 else on(S["cradle"], s0 + .1)
        for i, q in enumerate(S["turn"]): q.show(1 if intro else 0 if k < i or not body else min(1, .5 + .5 * (k - i)))
        S["reel"].pop(t, s0 + .1, done + .25); S["reel"].e.rotation_euler.y = 0
        if -.5 < k < N and not intro: i = min(N - .01, max(0, k)); a = i * TAU * 1.5; p = CO + Vector((-.27 + .0675 * i, -.36 * math.cos(a), .36 * math.sin(a))); self.span(S["loose"], p, (1.02, Y - .05, 1.67))
        else: S["loose"].show(0)
        # bulb on the bench
        x, sp = self.slide(t); bench = intro or t < tf + .9; lit = min(1, v / 5) * (0 if intro and t < .1 else 1) if spin else abs(sp) * 1.25 * (t > tm)
        if w("hand", "tired") - .1 < t < tw: lit = min(lit, .4)
        sb = 1 if intro else 0
        if not intro: b = S["b1"]; b["base"].pop(t, tb + .25, tf + .9); sb = b["base"].e.scale.x if t > tb + .25 else 0
        self.glow(S["b1"], lit if sb > .9 else 0, sb if sb > .01 else 0, t); on(S["w1"], tb, tf + .8); on(S["w2"], tb + .1, tf + .8); self.puff(BU + Vector((0, -.1, .4)), tb + .35, .5)
        # magnet
        B = S["bar"]; on(B, tm); M = S["mag"]; M.location = MG if spin else (CO.x - .29 - .41 + x + .0, Y, MG.z); M.rotation_euler.y = -th if spin else 0
        if t > fin: M.location = (-.55, Y - .25, 1.32); M.rotation_euler = (0, 0, .35); B.pop(t, fin + .02); B.e.scale = [1.25 * q for q in B.e.scale]
        else: M.rotation_euler.x = M.rotation_euler.z = 0
        self.puff(MG, th0, .7)
        for q in ("shaft", "post"): on(S[q], th0 + .1)
        S["crank"].show(1) if intro else S["crank"].pop(t, th0 + .25, tw + .1)
        # electrons: they swing with the magnet
        ph = .16 * (math.sin(th) if spin else x * 3.2); show = (tm + .2 < t < tf + .8) or intro
        if show:
            if w("why") - .2 < t < th0:
                for i in range(N):
                    for j in range(5): a = TAU * j / 5 + 1.6 * i + ph * 9; F["dot"].append((CO + Vector((-.27 + .0675 * i, -.435 * math.cos(a), .435 * math.sin(a))), 1.05, (0, 0, 0)))
            if lit > .1 or t > w("why") - .2: F["dot"] += along(S["p1"], 5, ph + 50, 1, 1.0) + along(S["p2"], 9, 50 - ph, 1, 1.0)
        # tired arm
        if w("hand", "arm") < t < tw + .1:
            H = Vector((-1.58, Y + 1.15, 1.94)); F["sweat"] += [(H + Vector((.30 * math.cos(a), -.27 * abs(math.sin(a)) - .02, .10 - .32 * z)), min(1, 5 * (1 - z)), (0, 0, 0)) for i in range(6) for a in [-.2 + .35 * i] for z in [(t * .6 + i * .37) % 1]]
        # what turns it: water, wind, steam
        turn = -th * RS / RB; S["hub"].rotation_euler.y = turn; no = lambda q, a, b=1e9: q.pop(t, a, min(b, fin)); drive = tw + .15; no(S["hubp"], drive); no(S["stand"], drive); no(S["belt"], drive + .35); no(S["pulley"], drive + .3); no(S["mill"], w("water", "falling") - .1, tn); no(S["trough"], w("water", "falling") - .3, tn); no(S["pond"], w("water", "falling") - .2, tn); no(S["rotor"], tn + .15, ts); no(S["turbine"], ts + .15); no(S["boiler"], ts + .05)
        for a in (tw + .2, tn + .1, ts + .1): self.puff(HUB + Vector((0, -.6, 0)), a, 1.3, 14)
        r = random.Random(5); wf = w("water", "water") - .15
        if wf < t < tn:
            for i in range(60):
                a = r.random(); x0, y0 = r.gauss(0, .05), r.uniform(-.15, .15); z = (t * 1.25 + a) % 1; age = (t - wf) - z / 1.25
                if age > -.02 or t - wf > 1: F["fall"].append((Vector((-4.27 + x0 - .02 * z, HUB.y - .06 + y0, 3.16 - 3.0 * z * z ** .35)), .55 * min(1, 8 * (1 - z)), (0, 0, 0)))
        if tn + .3 < t < ts: F["wind"] += [((HUB.x - 1.7 + 3.4 * r.random(), Y - 2.6 + 4.2 * z, .5 + 2.6 * r.random()), (.7 * math.sin(P * z), 1, 1), (0, 0, P / 2)) for i in range(26) for z in [(t * .9 + r.random()) % 1]]
        if ts + .3 < t < fin:
            F["steam"] += [(Vector((-3.55 + .55 * z, HUB.y - .14, 2.38 - .12 * z * z)) + Vector((.0, 0, .10 * math.sin(i * 2) * z)), .55 + .9 * z * (1 - z), (0, 0, i)) for i in range(9) for z in [(t * 2.2 + i / 9) % 1]] + [(Vector((-2.2 + .7 * z, HUB.y - .1, 2.0 + 1.3 * z)), 1.1 * math.sin(P * z) ** .7, (0, 0, i)) for i in range(7) for z in [(t * .7 + i / 7) % 1]]
            F["fire"] += [(Vector((-4.55 + .34 * math.sin(i * 2.4), HUB.y - .45 + .1 * math.cos(i * 1.7), .28 + .42 * z)), .42 * (1 - z) ** .7, (0, 0, 0)) for i in range(16) for z in [(t * 1.6 + i * .37) % 1]]
        # the long way home
        far, mid = tf + .7, w("trafo", "coils") - .15; no(S["towers"], tf); no(S["house"], tf); S["man2"].pop(t, tf, fin); no(S["b2"]["base"], tf); sh = S["b2"]["base"].e.scale.x if tf < t < fin else 0; P_, Q_ = S["cold"], S["ret"]
        P_["direct"].pop(t, far, mid) if t < fin else P_["direct"].show(0); Q_["direct"].pop(t, far, mid) if t < fin else Q_["direct"].show(0)
        for k in ("g1", "high"): no(P_[k], mid + .15); no(Q_[k], mid + .15)
        no(S["t1"], mid); no(S["t2"], td); no(P_["low"], td + .15); no(Q_["low"], td + .15); self.puff((T1, Y - .4, 1.3), mid + .1, 1.2, 14); self.puff((T2, Y - .4, 1.3), td + .1, 1.2, 14)
        hot = w("far", "heat") - .7; S["hot"].show(1 if hot < t < mid else 0); warm = self.P["direct"][4:-3]
        if hot < t < mid: F["warm"] += [(p + Vector((.06 * math.sin(i + t * 3), 0, .12 + .75 * z)), 1.5 * math.sin(P * z) ** .6, (0, 0, 0)) for i in range(60) for z in [(t * .8 + i * .37) % 1] for p in [warm[(i * 7) % len(warm)].lerp(warm[min(len(warm) - 1, (i * 7) % len(warm) + 1)], (i * .61) % 1)]]
        run = .18 * math.sin(th); lights = t > w("home", "light") - .05
        if far + .3 < t < mid: F["dot"] += along(self.P["direct"], 56, run + 60, 1, 1.35)
        if mid + .5 < t < fin:
            F["dot"] += along(self.P["g1"], 8, run + 60, 1, 1.45); F["cool"] += along(self.P["high"], 26, run * .6 + 60, 1, 1.0)
            for x in [T1] + ([T2] if t > td + .4 else []):
                loop = [Vector((x + a * .50, Y - .17, 1.40 + b * .60)) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1), (-1, -1))]; F["flux"] += along(loop, 14, run * 2 + 60, 1, 1.0)
            if t > w("down", "voltage"): F["dot"] += along(self.P["low"], 14, run + 60, 1, 1.35)
        self.glow(S["b2"], (.3 if far + .5 < t < mid else 1 if lights and body else 0) if sh > .9 else 0, sh if sh > .01 else 0, t); lights and self.puff((HX + .1, Y - .4, 3.0), w("home", "light"), .5)
        # back to the start
        self.puff((0, Y - .4, 1.6), fin, 1.8, 22); S["again"].pop(t, fin + .25)
        S["man"].show(1); self.moods(t, (.3, w("mag", "lights"), w("why", "electricity"), w("water", "spins"), w("wind", "almost")), (w("mag", "nothing"), w("hand", "arm"), w("far") - .1)); up = lights and body
        up2 = ramp(t, w("home", "light"), w("home", "light") + .25) * (1 - ramp(t, w("wind") - .1, w("wind") + .2)); sad = ramp(t, w("far", "bulb") - .3, w("far", "bulb")) * (1 - ramp(t, mid - .3, mid)); [setattr(o, "rotation_euler", (0, -1.7 * up2 - .7 * sad + .15 * up2 * math.sin(t * 16 + i), (.5 if i else -.5) * sad)) for i, o in enumerate(S["arms2"])]; S["head2"].rotation_euler = (.2 * sad * math.sin(t * 5), -.28 * (sad + up2) + .05 * math.sin(t * 3), .1 * math.sin(t))
    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); ts = w("wind", "steam"); tl = w("line", "travel"); td = w("down", "second"); fin = w("end2") - .15
        return [(-1, g(.6, -8.6, 2.7), g(-.12, 0, 1.82), 47), (w("wire") - .1, g(.9, -6.8, 2.6), g(.15, 0, 1.75), 47), (w("wire", "wind"), g(1.2, -5.6, 2.5), g(.36, 0, 1.74), 48), (w("wire", "bulb"), g(.9, -6.0, 2.4), g(.45, 0, 1.72), 48), (w("mag") + .1, g(.3, -6.6, 2.3), g(.02, 0, 1.78), 47), (w("mag", "move") - .2, g(-.1, -5.8, 2.3), g(.10, 0, 1.80), 48), (w("mag", "lights") + .4, g(.5, -6.0, 2.3), g(.22, 0, 1.80), 48),
                (w("why", "magnet") + .2, g(-.5, -3.9, 2.35), g(.06, 0, 1.82), 50), (w("why", "electricity") - .5, g(.3, -4.1, 2.3), g(.20, 0, 1.80), 50), (w("hand") - .1, g(.4, -5.6, 2.3), g(.12, 0, 1.80), 48), (w("hand", "handle"), g(-.6, -6.0, 2.5), g(-.12, 0, 1.80), 47), (w("hand", "arm") - .1, g(-.5, -5.6, 2.3), g(-.60, .2, 1.80), 48), (w("water") - .1, g(-.5, -5.8, 2.3), g(-.60, .2, 1.80), 48),
                (w("water", "water") + .2, g(-1.4, -10.4, 2.6), g(-2.35, 0, 1.95), 45), (w("water", "magnet"), g(-.8, -9.6, 2.3), g(-1.75, 0, 1.85), 45), (w("far") - .1, g(-.4, -9.8, 2.3), g(-1.6, 0, 1.85), 45), (w("far", "away") + .1, g(8.4, -12.6, 2.6), g(8.4, 0, 2.75), 44), (w("far", "wire") + .5, g(9.4, -12.0, 2.4), g(9.4, 0, 2.95), 44), (w("far", "heat") + .3, g(10.4, -10.6, 2.6), g(10.2, 0, 3.15), 45), (w("far", "weak") - .1, g(HX + .3, -9.4, 1.9), g(HX, 0, 2.15), 45), (w("trafo") - .12, g(HX + .2, -9.0, 1.9), g(HX, 0, 2.2), 45), (w("trafo") - .07, g(T1 + 1.0, -8.2, 2.3), g(T1 - .1, 0, 1.55), 45), (w("trafo", "ring"), g(T1 + .5, -5.7, 2.1), g(T1, 0, 1.45), 47), (w("trafo", "few"), g(T1 - .5, -4.8, 2.0), g(T1 - .22, 0, 1.42), 48), (w("trafo", "many") + .2, g(T1 + .7, -4.8, 2.0), g(T1 + .22, 0, 1.42), 48), (w("trafo", "current"), g(T1 + .7, -6.2, 2.2), g(T1 + .15, 0, 1.65), 47),
                (w("line") + .1, g(T1 + 1.3, -8.6, 2.2), g(T1 + 1.0, 0, 2.35), 46), (tl, g(6.4, -10.6, 2.2), g(6.6, 0, 2.95), 45), (w("down") - .05, g(11.4, -10.6, 2.2), g(11.5, 0, 2.7), 45), (td + .2, g(T2 + .4, -7.4, 2.1), g(T2 + .1, 0, 1.70), 46), (w("down", "small"), g(T2 + .6, -7.0, 2.1), g(T2 + .2, 0, 1.75), 46), (w("home", "light") - .1, g(HX + .4, -9.2, 1.9), g(HX, 0, 2.15), 45), (w("wind") - .14, g(HX + .2, -8.0, 1.9), g(HX, 0, 2.2), 45), (w("wind") - .09, g(-1.2, -10.4, 2.0), g(-2.25, 0, 1.80), 45), (ts - .3, g(-1.5, -10.0, 2.0), g(-2.35, 0, 1.75), 45), (ts + .3, g(-2.2, -9.8, 2.1), g(-2.75, 0, 1.65), 45), (w("wind", "almost") - .1, g(-1.9, -9.6, 2.1), g(-2.5, 0, 1.65), 45), (w("wind", "magnet"), g(-.9, -5.4, 2.4), g(-.35, 0, 1.80), 47), (w("end") + .2, g(-.5, -5.9, 2.4), g(-.2, 0, 1.78), 47), (fin, g(.2, -6.0, 2.4), g(-.05, 0, 1.65), 47), (fin + .8, g(.2, -5.9, 2.4), g(-.18, -.1, 1.60), 46), (self.end + 2, g(.1, -5.6, 2.35), g(-.18, -.1, 1.60), 46)]
