"""The road that feels a car: a road cut open, a coil under it, a capacitor, electrons that swing between them, the field of the coil, a car with a metal floor, a screen with the swing, a counter, a traffic light, a person, a bicycle.
Yellow dots = electrons. Red and blue dots = the field of the coil, up and down. The swing is shown very slowly, and its change is shown bigger than it is."""
from kit import *

Y = -7.5; FY = Y - .24
CX, CR, CZ = -.25, .50, 1.44                 # the coil: middle, half its width, height
RZ = 1.68                                    # the top of the road
KX = .92                                     # the capacitor
PX0, PX1, PZ0, PZ1 = -1.24, .02, 2.26, 2.58  # the screen
WIN = 3.0
SEG = {"0": "abcdef", "5": "afgcd", "2": "abged"}
POOLS["dot"] = lambda: pool(70, ball(.032, sub=2), mat("#ffe14a", glow=1.3))
POOLS["fr"] = lambda: pool(80, ball(.027, sub=2), mat("#ff6a5a", glow=1.2))
POOLS["fb"] = lambda: pool(80, ball(.027, sub=2), mat("#58c4ff", glow=1.2))
POOLS["ln"] = lambda: pool(90, box(1, .012, 1, 0), mat("#ffe14a", glow=1.3), False)


class Movie(Film):
    USE = ("puff", "dot", "fr", "fb", "ln"); SUN = .55
    def digit(self, par, ch, k, x0, m):
        for g in SEG[ch]:
            dx, dz, v = dict(a=(0, 1, 0), g=(0, 0, 0), d=(0, -1, 0), b=(.42, .5, 1), c=(.42, -.5, 1), f=(-.42, .5, 1), e=(-.42, -.5, 1))[g]; par.add(box((.27 if v else .84) * k, .02, (1.0 if v else .27) * k, 0, at=(x0 + dx * k, 0, dz * k)), m)
    def wheel(self, q, x, z, r, m, hub):
        q.add(cyl(r, .10, "y", 28, at=(x, -.22, z)), m); q.add(cyl(r * .55, .03, "y", 24, at=(x, -.28, z)), hub)
    def build(self):
        S, c = self.S, self.c; dark, white, steel = c["dark"], c["white"], c["steel"]; S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu, gm = mat("#e08a45"), mat("#59626d"); black = mat("#1a1f26"); green = mat("#8dffb0", glow=1.3)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        # the road: asphalt on top, earth below, cut open in front; two thin cuts where the wire goes down
        q = P_("rd", (0, Y - .10, 0)); q.add(box(2.52, .30, .09, .01, at=(0, -.10, RZ - .045)), mat("#4a5058")); [q.add(box(.22, .02, .012, 0, at=(-1.05 + .42 * i, -.10, RZ + .004)), white) for i in range(6)]
        q = P_("ea", (0, Y - .04, 0)); q.add(box(2.52, .14, .41, .01, at=(0, 0, 1.42)), mat("#7a4b36")); [q.add(ball(.022 + .012 * (i % 3), (-1.16 + 2.3 * ((i * .618) % 1), -.07, 1.26 + .30 * ((i * .7549 + .3) % 1)), sub=2), mat("#9a6648")) for i in range(16)]
        q = P_("cov", (0, Y - .22, 0)); q.add(box(2.52, .05, .41, .01, at=(0, 0, 1.42)), mat("#7a4b36"))
        q = P_("cut"); [q.add(box(.030, .03, .15, 0, at=(x, Y - .355, RZ - .05)), black) for x in (CX - CR, CX + CR)]
        # the coil: three turns, seen a little from above; capacitor, wires
        q = P_("co", (0, 0, 0)); [q.add(tube([Vector((CX + CR * math.cos(a), FY + .02 + .05 * math.sin(a), CZ + .045 * (n - 1) + .075 * math.sin(a))) for a in [TAU * i / 40 for i in range(41)]], .017, 8), cu, smooth=True) for n in range(3)]
        q = P_("wi"); [q.add(rod((a[0], FY, a[1]), (b[0], FY, b[1]), .016, 8), cu) for a, b in (((CX + CR, 1.50), (KX, 1.50)), ((CX + CR, 1.36), (KX, 1.36)))]
        q = P_("ca", (KX + .02, Y - .24, 1.43)); [q.add(box(.24, .16, .030, .005, at=(0, 0, z)), steel) for z in (-.055, .055)]
        q = P_("w2"); [q.add(rod((a[0], FY + .05, a[1]), (b[0], FY + .05, b[1]), .014, 8), cu) for a, b in (((.60, 1.50), (.60, 2.42)), ((.60, 2.42), (.04, 2.42)))]
        q = P_("pa", ((PX0 + PX1) / 2, Y - .10, (PZ0 + PZ1) / 2)); q.add(box(PX1 - PX0 + .08, .06, PZ1 - PZ0 + .06, .02), dark); q.add(box(PX1 - PX0, .02, PZ1 - PZ0 - .03, 0, at=(0, -.035, 0)), mat("#0f2c33", glow=.5))
        # the chip that counts, with its number
        q = P_("ch", (.50, Y - .30, 2.42)); q.add(box(.64, .07, .30, .02), black); [q.add(box(.05, .05, .07, 0, at=(x, .02, z)), steel) for x in (-.24, -.08, .08, .24) for z in (-.17, .17)]; q.add(box(.56, .02, .22, 0, at=(0, -.04, 0)), mat("#123a33", glow=.5))
        for k, n in (("n0", "500"), ("n1", "505"), ("n2", "502")): o = S[k] = Part(q.e, (0, -.06, 0)); [self.digit(o, ch, .078, -.180 + .180 * i, green) for i, ch in enumerate(n)]
        # the traffic light
        q = P_("tl", (1.12, Y - .26, 0)); q.add(cyl(.028, .40, "z", 16, at=(0, 0, RZ + .18)), dark); q.add(box(.23, .14, .58, .03, at=(0, 0, 2.28)), dark)
        for i, (k, on) in enumerate((("r", "#ff4a36"), ("y", "#ffcf33"), ("g", "#4dff7c"))):
            z = 2.46 - .18 * i
            for j, m in ((0, mat(dict(r="#5a2a28", y="#5a4a24", g="#24503a")[k])), (1, mat(on, glow=1.5))): o = S[k + str(j)] = Part(q.e); o.add(cyl(.070, .05, "y", 28, at=(0, -.08, z)), m)
        # the car, with its metal floor
        q = P_("car", (0, Y - .22, RZ)); body = c["orange"]; q.add(box(.98, .34, .17, .04, at=(0, 0, .21)), body); q.add(box(.56, .32, .18, .05, at=(-.04, 0, .37)), body); [q.add(box(.21, .02, .11, .01, at=(x, -.165, .37)), mat("#bfe8f2", glow=.5)) for x in (-.16, .09)]; q.add(box(.05, .28, .05, .01, at=(.49, 0, .23)), mat("#ffe9a0", glow=1)); [self.wheel(q, x, .095, .095, c["tyre"], steel) for x in (-.30, .30)]
        q = P_("fl", (0, 0, 0), q.e); q.add(box(.90, .30, .035, .005, at=(0, -.04, .115)), steel)
        # a person
        q = P_("me", (0, Y - .30, RZ)); skin = mat("#f0b48c"); q.add(cyl(.062, .22, "z", 20, at=(0, 0, .31)), mat("#4f9be8"), smooth=True); q.add(ball(.075, (0, 0, .50), sub=3), skin, smooth=True); q.add(ball(.078, (-.012, .01, .52), (1, 1, .8), sub=3), mat("#4a2f22"), smooth=True); S["leg"] = []
        for s in (-1, 1): o = Part(q.e, (0, .03 * s, .21)); o.add(rod((0, 0, 0), (0, 0, -.19), .026, 10), c["navy"]); o.add(box(.08, .05, .03, .01, at=(.015, 0, -.195)), dark); S["leg"].append(o)
        for s in (-1, 1): o = Part(q.e, (0, .075 * s, .40)); o.add(rod((0, 0, 0), (0, 0, -.17), .020, 10), skin); S["leg"].append(o)
        # a bicycle
        q = P_("bi", (0, Y - .32, RZ)); R = .15; S["bw"] = []
        for x in (-.25, .25): o = Part(q.e, (x, 0, R)); o.add(ringm(R, R - .022, .03, "y", 36), c["tyre"]); o.add(ringm(R - .022, R - .040, .03, "y", 36), steel); [o.add(rod((0, 0, 0), ((R - .03) * math.cos(a), 0, (R - .03) * math.sin(a)), .005, 6), steel) for a in [TAU * i / 8 for i in range(8)]]; S["bw"].append(o)
        red = mat("#ff6a4a", glow=.35); A, B, C_, D, E_ = (-.25, 0, R), (-.02, 0, R - .01), (-.09, 0, .36), (.18, 0, .37), (.25, 0, R); [q.add(rod(a, b, .014, 10), red) for a, b in ((A, B), (A, C_), (B, C_), (C_, D), (B, D), (D, E_))]; q.add(rod(D, (.16, 0, .45), .012, 10), steel); q.add(rod((.16, 0, .45), (.23, 0, .46), .014, 10), dark); q.add(box(.13, .05, .03, .01, at=(-.10, 0, .385)), dark)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def times(self):
        w = self.w; return dict(c0=w("car", "car") - .4, c1=w("car", "car") + .9, c9=w("man") - .3, b0=w("bike", "line") - .25, b1=w("bike", "line") + .45, b9=w("end") - .12)
    def motion(self):
        """ph = how far the swing has gone; the car and the rim make it faster."""
        self.day = 1; m = self.times(); q = self.q; self.near = q(m["c1"] - .5, m["c1"]) * (1 - q(m["c9"] - .2, m["c9"])); self.rim = q(m["b0"] + .3, m["b1"]) * (1 - q(m["b9"], m["b9"] + .2)); f0 = self.w("fast", "faster") - .5
        self.ph = self.turned(.95 + .62 * self.near * q(f0, f0 + .4) + .30 * self.rim)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; W = lambda *a: w(*a) - .12; T = self.times()
        s0, sw, mg, ca, fa, co, me, bk, end, fin = (W(k) for k in "start swing mag car fast count man bike end end2".split()); show = t < s0 or end <= t < fin; last = t >= fin; self.day = 1
        names = "rd ea cov cut co wi ca w2 pa ch tl car fl me bi".split(); [S[k].show(0) for k in names]; [S[k + z].show(0) for k in "ryg" for z in "01"]; [S[k].show(0) for k in ("n0", "n1", "n2")]; [o.show(1) for o in S["leg"] + S["bw"]]
        S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, end, fin)]; roll = lambda x: [setattr(o.e, "rotation_euler", (0, x / .15, 0)) for o in S["bw"]]
        def light(g): S["r0" if g else "r1"].show(1); S["y0"].show(1); S["g1" if g else "g0"].show(1)
        if show:
            [S[k].show(1) for k in ("rd", "ea", "cov", "tl", "car")]; x = CX - .75 * (1 - ramp(t, .1, w("come", "waiting") - .5)) if t < s0 else CX; S["car"].e.location.x = x; S["car"].e.location.z = RZ; light(t > w("come", "waiting") - .1); return
        new = lambda k, a, s: S[k].pop(t, a) if t < s else S[k].show(1)
        if last:
            p = ramp(t, w("end2", "road") - .7, w("end2", "road") - .2); S["co"].pop(t, w("end2", "coil") - .35); S["co"].e.location.z = .38 * (1 - p); S["rd"].pop(t, w("end2", "road") - .75); S["ea"].pop(t, w("end2", "road") - .75); return
        # the coil goes under the road
        dn = w("start", "under") - .3; new("rd", s0 + .1, dn); new("ea", s0 + .1, dn); new("co", w("start", "coil") - .35, dn); S["co"].e.location.z = .62 * (1 - ramp(t, dn, dn + .6)); S["cut"].show(1 if t > dn + .5 else 0)
        cp = w("swing", "capacitor") - .35; new("ca", cp, mg); new("wi", cp + .2, mg); run = w("swing", "swing") - .15; ph = self.at(self.ph, t); A = math.sin(TAU * ph); near = self.at(self.near, t); rim = self.at(self.rim, t); amp_ = ramp(t, run, run + .5)
        if t > run:
            # electrons move to and fro in the two wires and around the coil
            u0 = .16 * (1 - math.cos(TAU * ph)) * amp_
            for z, s in ((1.50, 1), (1.36, -1)):
                for i in range(6): x = CX + CR + .04 + ((i / 6 * (KX - CX - CR - .08) + s * u0) % (KX - CX - CR - .08)); F["dot"].append(((x, FY - .03, z), amp_, (0, 0, 0)))
            for i in range(22): a = TAU * i / 22 + 1.6 * u0; F["dot"].append(((CX + CR * math.cos(a), FY - .03 + .05 * math.sin(a), CZ + .075 * math.sin(a) + .045 * ((i % 3) - 1)), .8 * amp_, (0, 0, 0)))
            q0 = .5 + .5 * math.cos(TAU * ph)
            for i in range(5):       # the plates fill and empty in turn
                for z, k in ((1.505, q0), (1.355, 1 - q0)): F["dot"].append(((KX - .07 + .045 * i, FY - .10, z), .85 * amp_ * max(0, min(1, k * 5 - i)), (0, 0, 0)))
        # the field: closed bows out of the middle and back around the wire
        f0 = w("mag", "magnet") - .2
        if t > f0:
            k = abs(A) * ramp(t, f0, f0 + .4); hi = ramp(t, w("mag", "up") - .2, w("mag", "up") + .4); pl = "fr" if A > 0 else "fb"; flat = 1 - .42 * near
            for s in (-1, 1):
                for n, (rx, rz) in enumerate(((.15, .22), (.24, .48))):
                    N = (14, 20)[n]; rz = rz * (.45 + .55 * hi) * (flat if n else min(1, flat * 1.3))
                    for i in range(N): a = TAU * (i / N) + (1 if A > 0 else -1) * s * t * 1.5; z = CZ + (rz if math.sin(a) > 0 else .13) * math.sin(a); F[pl].append(((CX + s * (CR - .04) + s * rx * math.cos(a) * (.8 if s * math.cos(a) * s > 0 else 1), FY - .12, z), .95 * k, (0, 0, 0)))
        # the car, its floor and the circles in it
        if T["c0"] < t < T["c9"] + .3:
            S["car"].pop(t, T["c0"], T["c9"]); x = CX - .72 * (1 - ramp(t, T["c0"] + .2, T["c1"])); S["car"].e.location = (x, Y - .22, RZ + .004 * math.sin(t * 40)); S["fl"].show(1)
            r0 = w("car", "circles") - .5
            if t > r0 and t < T["c9"]:
                k = ramp(t, r0, r0 + .4)
                for i in range(18): a = TAU * i / 18 - 1.9 * (1 - math.cos(TAU * ph)) * .5; F["dot"].append(((x + .40 * math.cos(a), Y - .50, RZ + .115 + .045 * math.sin(a)), .8 * k * (.55 + .45 * abs(A)), (0, 0, 0)))
        if t >= bk: S["bi"].pop(t, w("bike", "bicycle") - .35, end); x = -.85 + .70 * ramp(t, w("bike", "bicycle") - .2, w("bike", "hard") + .1) + .15 * ramp(t, T["b0"], T["b1"]); S["bi"].e.location.x = x; roll(x)
        mp = w("man", "person") - .35
        if mp < t < bk + .1:
            S["me"].pop(t, mp, bk - .1); g = min(1, max(0, (t - mp - .2) / max(1, bk - mp - .8))); S["me"].e.location.x = -1.05 + 1.35 * g; a = .5 * math.sin(t * 9) * (1 if 0 < g < 1 else 0); [setattr(o.e, "rotation_euler", (0, s * a, 0)) for o, s in zip(S["leg"], (1, -1, -1, 1))]
        # the screen with the swing
        p0 = w("swing", "thousands") - .5; new("pa", p0, mg); new("w2", p0 + .15, mg); new("tl", mg, ca) if t < ca else S["tl"].show(1)
        if t > p0 + .3:
            n = 80; a0 = max(run, p0 + .3); X = [PX0 + .02 + (PX1 - PX0 - .04) * i / n for i in range(n + 1)]; T_ = [t - WIN * (1 - i / n) for i in range(n + 1)]; V = [(PZ0 + PZ1) / 2 + .115 * math.sin(TAU * self.at(self.ph, max(0, s))) for s in T_]
            for i in range(n):
                if T_[i] < a0: continue
                d, h = X[i + 1] - X[i], V[i + 1] - V[i]; F["ln"].append((((X[i] + X[i + 1]) / 2, Y - .155, (V[i] + V[i + 1]) / 2), (math.hypot(d, h) * 1.15, 1, .024), (0, -math.atan2(h, d), 0)))
        # the number
        h0 = w("count", "chip") - .35
        if t >= h0: new("ch", h0, me)
        more = w("count", "more") - .15; go = w("count", "green") - .2; rm = w("bike", "enough") - .5
        if t >= w("count", "counts") - .2: S["n1" if more < t < T["c9"] else "n2" if rm < t < end else "n0"].show(1)
        if t >= mg: light(go < t < T["c9"] + .2 or t > rm + .3)
        m_ = S["man"].e; m_.location = S["mpos"]; m_.rotation_euler.z = -.75
        self.moods(t, (.6, w("swing", "rhythm"), w("car", "push"), w("count", "green"), w("bike", "enough")), (w("man", "nothing") - .1, w("bike", "hard") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, sw, mg, ca, fa, co, me, bk, end, fin = (w(k) - .12 for k in "start swing mag car fast count man bike end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.5)), (s0, *mid(0, -7.8)), (s0 + .04, *mid(-.3, -8.5)), (sw, *mid(.1, -7.9)), (w("swing", "thousands"), *mid(.2, -8.1)), (w("swing", "rhythm"), *mid(0, -7.6)), (mg, *mid(-.2, -8.1)), (w("mag", "up"), *mid(0, -7.6)), (ca, *mid(.2, -8.1)), (w("car", "push"), *mid(0, -7.4)), (fa, *mid(.1, -7.9)), (w("fast", "faster"), *mid(-.1, -7.6)), (co, *mid(-.1, -8.1)), (w("count", "green"), *mid(.1, -7.6)),
                (me, *mid(-.2, -8.1)), (w("man", "sheet"), *mid(0, -7.7)), (bk, *mid(.1, -8.1)), (w("bike", "enough"), *mid(.2, -7.5)), (end, *mid(0, -7.9)), (end + .04, *mid(.2, -8.4)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.4)), (self.end + 2, *mid(.2, -7.7))]
