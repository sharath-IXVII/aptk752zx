"""The radio that finds its station: a capacitor and a coil on a board, electrons swinging between them, a real swing with a hand, a wire that catches three stations, a knob with three marks, the trace of the wave with the voice on it, the radio.
Blue dots = electrons. Red, green and yellow dots = the waves of three stations; when one of them wins, the electrons take its colour."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .06
XC, XL, ZT, ZB = -.66, .66, 2.44, 1.38     # capacitor, coil, upper and lower wire
ZU, ZD = 2.03, 1.79                        # the two plates
CZ = (1.62, 2.20)                          # coil from, to
AX, AZ = 1.12, 3.28                        # the wire outside: its place and its top
ST = (("wr", "#ff5b3a", -1.05, .62, 2.6), ("wg", "#5be07a", -.62, 1.0, 4.2), ("wy", "#ffe14a", -.19, 1.55, 6.8))   # station: colour, place, rhythm, waves on the way
HZ = 2.86; LEN = 1.16                      # the real swing: its bar, its length
for k, m, *_ in ST: POOLS[k] = (lambda m: lambda: pool(150, ball(.034, sub=2), mat(m, glow=1.2)))(m)
POOLS["cool"] = lambda: pool(150, ball(.038, sub=2), mat("#59c8ff", glow=1.15))
POOLS["ring"] = lambda: pool(12, ringm(1, .955, .012, "y", 56), mat("#fff6c0", glow=1.1), False)
PATH = [(XC, ZU + .05), (XC, ZT), (XL, ZT)] + [(XL, CZ[1]), (XL, CZ[0])] + [(XL, ZB), (XC, ZB), (XC, ZD - .05)]
SEG = np.cumsum([0] + [math.dist(a, b) for a, b in zip(PATH, PATH[1:])])
def on_path(s): i = min(len(PATH) - 2, max(0, int(np.searchsorted(SEG, s)) - 1)); k = (s - SEG[i]) / max(1e-6, SEG[i + 1] - SEG[i]); return lerp(PATH[i][0], PATH[i + 1][0], k), lerp(PATH[i][1], PATH[i + 1][1], k)


class Movie(Film):
    USE = ("puff", "cool", "wr", "wg", "wy", "ring"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, copper = (c[k] for k in "dark light brass white orange copper".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); skin = mat("#f2b98c")
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        for k, z, m in (("pu", ZU, copper), ("pd", ZD, mat("#c9d2dc", "metal"))): q = P_(k, (XC, Y - .20, z)); q.add(box(.70, .32, .055, .01), m)
        q = P_("stub"); W(q, red, (XC, ZU + .02), (XC, ZT)); W(q, blue, (XC, ZD - .02), (XC, ZB))
        q = P_("wire"); W(q, red, (XC, ZT), (XL, ZT), (XL, CZ[1] + .02)); W(q, blue, (XL, CZ[0] - .02), (XL, ZB), (XC, ZB))
        q = P_("coil", (XL, Y - .16, (CZ[0] + CZ[1]) / 2)); h = CZ[1] - CZ[0]; q.add(cyl(.115, h + .10, "z", 28), mat("#59606c")); [q.add(ringm(.175, .115, .052, "z", 32, at=(0, 0, -h / 2 + .035 + (h - .07) * i / 8)), copper) for i in range(9)]
        # the wire outside, on a pole
        q = P_("ant"); W(q, red, (XL, ZT), (AX, ZT), (AX, AZ)); q.add(ball(.05, (AX, Y - .05, AZ), sub=2), brass); q.add(cyl(.07, .12, "z", 20, at=(AX, Y - .05, 2.66)), white)
        # three stations: little towers on the board
        for k, m, x, *_ in ST:
            q = P_("t" + k, (x, Y - .02, 2.665)); [q.add(rod((s * .11, 0, 0), (0, 0, .46), .016, 8), light) for s in (-1, 1)]; [q.add(rod((-.11 * (1 - z / .46), 0, z), (.11 * (1 - (z + .1) / .46), 0, z + .1), .010, 6), light) for z in (.06, .18, .29)]; q.add(ball(.055, (0, 0, .49), sub=2), mat(m, glow=1.4))
        # the knob with its three marks
        q = P_("dial", (0, Y - .10, 1.92)); q.add(cyl(.30, .04, "y", 48), mat("#f3ead6")); q.add(ringm(.315, .285, .06, "y", 48), brass); [q.add(cyl(.036, .02, "y", 20, at=(.225 * math.sin(a), -.03, .225 * math.cos(a))), mat(m, glow=1.2)) for (k, m, *_), a in zip(ST, (-1.0, 0, 1.0))]; S["kn"] = o = Part(q.e, (0, -.06, 0)); o.add(cyl(.14, .10, "y", 32, bev=.015), dark); o.add(box(.035, .02, .15, 0, at=(0, -.056, .07)), white)
        # a real swing: frame, ropes, seat, somebody on it; a hand that pushes
        q = P_("frame", (0, Y - .20, 0)); [q.add(rod((s * .72, y, 1.18), (0, y * .6, HZ), .040, 12), c["wood3"]) for s in (-1, 1) for y in (-.05, .55)]; q.add(rod((0, -.20, HZ), (0, .55, HZ), .045, 14), c["wood2"])
        q = P_("sw", (0, Y - .32, HZ)); [q.add(rod((0, y, 0), (0, y, -LEN), .014, 8), light) for y in (-.12, .16)]; q.add(box(.34, .34, .05, .01, at=(0, .02, -LEN)), orange); b = mat("#e4574a"); q.add(rod((-.01, .02, -LEN + .10), (0, .02, -LEN + .36), .095, 18), b, smooth=True); q.add(ball(.125, (.01, .02, -LEN + .55), sub=3), skin); q.add(ball(.130, (-.015, .03, -LEN + .59), (1, 1, .85), sub=3), mat("#5a3a2c")); [q.add(rod((0, .02 + s * .06, -LEN + .07), (.26, .02 + s * .06, -LEN + .07), .042, 12), mat("#28406e"), smooth=True) for s in (-1, 1)]; [q.add(rod((.26, .02 + s * .06, -LEN + .07), (.30, .02 + s * .06, -LEN - .15), .038, 12), mat("#28406e"), smooth=True) for s in (-1, 1)]; [q.add(rod((.02, .02 + s * .08, -LEN + .33), (.01, .02 + s * .15, -LEN + .46), .030, 10), b, smooth=True) for s in (-1, 1)]
        q = P_("hand"); q.add(box(.07, .26, .24, .03), skin, smooth=True); q.add(rod((-.04, 0, -.02), (-.34, 0, -.08), .06, 16), skin, smooth=True); q.add(rod((-.26, 0, -.07), (-.62, 0, -.14), .092, 18), blue, smooth=True)
        # diode, amplifier, speaker under the trace
        zl = 1.56; q = P_("dio", (-.86, Y - .16, zl)); q.add(cyl(.085, .30, "x", 28, bev=.015), dark); q.add(cyl(.088, .045, "x", 28, at=(.095, 0, 0)), white); [q.add(rod((s * .14, 0, 0), (s * .30, 0, 0), .022, 8), light) for s in (-1, 1)]
        q = P_("amp", (-.08, Y - .14, zl)); q.add(cyl(.24, .12, "y", 3), mat("#59608a")); q.e.rotation_euler = (0, 0, 0)
        q = P_("spk", (.80, Y - .12, zl)); q.add(box(.56, .14, .56, .04), mat("#7a3f63")); q.add(ringm(.25, .20, .05, "y", 48, at=(0, -.08, 0)), light); q.add(cyl(.21, .02, "y", 40, at=(0, -.072, 0)), dark); S["cone"] = o = Part(q.e, (0, -.10, 0)); o.add(ringm(.195, .07, .03, "y", 40), mat("#c9d2dc")); o.add(ball(.085, sub=3), orange)
        q = P_("wv"); W(q, red, (-1.26, zl), (-1.14, zl)); W(q, red, (-.58, zl), (-.24, zl)); W(q, red, (.10, zl), (.54, zl))
        # the radio
        q = P_("radio", (0, Y - .35, 1.175)); q.add(box(1.90, .44, 1.14, .09, at=(0, 0, .62)), mat("#e4574a")); q.add(cyl(.38, .03, "y", 48, at=(-.44, -.225, .62)), dark); [q.add(ringm(r, r - .025, .02, "y", 48, at=(-.44, -.245, .62)), light) for r in (.38, .28, .18, .08)]; q.add(box(.76, .02, .32, .01, at=(.46, -.22, .84)), mat("#ffe9b0", glow=.9)); [q.add(box(.03, .02, .12, 0, at=(.46 + x, -.235, .92)), mat(m)) for x, m in ((-.24, "#d8432e"), (0, "#2f9b52"), (.24, "#d99a12"))]; [q.add(cyl(.10, .08, "y", 28, at=(x, -.25, .34)), brass) for x in (.26, .66)]; [q.add(box(.20, .20, .06, .01, at=(s * .7, 0, .03)), dark) for s in (-1, 1)]; q.add(rod((.82, .08, 1.16), (1.10, .08, 2.0), .018, 8), light); q.add(ball(.035, (1.10, .08, 2.0), sub=2), brass)
        S["ndl"] = o = Part(q.e, (.46, -.245, .84)); o.add(box(.022, .02, .30, 0), mat("#c0453a"))
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self):
        """the electric swing: v = +1 all on the upper plate, -1 all on the lower one"""
        w = self.w; T, q = self.T, self.q; self.day = 1; j = w("slosh", "rush") - .15; d0, d1 = w("die") - .1, w("die", "stops"); g0, g1 = w("match", "same") + .1, w("match", "grows") + .9; k0, k1 = w("knob", "slide") - .1, w("knob", "faster") + .2; nx = w("knob", "next") - .5
        amp = np.where(T < j, 1, .86) ; amp = amp - (.86) * q(d0, d1) * (T >= j); weak = .10 * q(w("ant", "waves") + .5, w("ant", "waves") + 1.1); grow = .84 * q(g0, g1) * (1 - .72 * q(k0 + .1, k0 + .9)) + .62 * q(nx, nx + .8) * 1; self.A = np.clip(np.where(T < d1 + .2, amp, weak + grow), 0, 1)
        f = np.where(T < j, 0, .95) + .75 * q(k0, k1); self.PH = self.turned(f)
        self.SA = .10 + .62 * q(w("push", "pushes"), w("push", "higher") + 1.6); self.SL = q(k0, k1)

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, slosh, die, push, ant, mix, match, knob, voice, bx, end, fin = (w(k) - .12 for k in "start slosh die push ant mix match knob voice box end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin; one = s0 <= t < push; two = ant <= t < voice; bw = w("box", "box") - .3
        for k in "pu pd stub wire coil ant twr twg twy dial frame sw hand dio amp spk wv radio".split(): S[k].show(0)
        S["kn"].show(1); S["ndl"].show(1); S["cone"].show(1); S["bench"].show(1); S["board"].show(1 if one or two or last or voice <= t < bw else 0); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, push, ant, voice, bw, end, fin)]
        sing = lambda x, y, z, k=1.0: [F["ring"].append(((x, y - .1 - .5 * v, z), k * (.30 + .75 * v) * min(1, 5 * (1 - v)), (0, 0, 0))) for i in range(4) for v in [(t * 1.1 + i / 4) % 1]]
        # --- the radio
        if tease or bw <= t < end:
            S["radio"].show(1) if tease else S["radio"].pop(t, bw); tt = t if t < s0 else t - bw; u = .5 - .5 * math.cos(min(P, max(0, tt - .3) * 2.2)); S["ndl"].e.location = (.46 + lerp(-.30, .24, u), -.245, .84)
            if tt > .9: sing(-.44, Y - .55, 1.795, .85)
        # --- capacitor and coil
        if one or two or last:
            c0, e0, l0 = w("start", "capacitor") - .3, w("start", "electrons") - .5, w("start", "coil") - .3; still = last or not one; k = "cool"; full = 1
            if still: [S[x].show(1) for x in "pu pd stub wire coil".split()]
            else: S["pu"].pop(t, c0); S["pd"].pop(t, c0 + .12); S["stub"].pop(t, c0 + .2); S["coil"].pop(t, l0); S["wire"].pop(t, l0 + .15); full = ramp(t, e0, e0 + .9)
            sl = self.at(self.SL, t) if two else 0; S["pu"].e.location.x = XC - .27 * sl; S["pd"].e.location.x = XC
            A, ph = self.at(self.A, t), self.at(self.PH, t); v = A * math.cos(TAU * ph); alive = 1
            if last: v = .86 * math.cos(TAU * .95 * (t - fin)); A = .86
            if two:
                g0, nx = w("match", "same") + .3, w("knob", "next") - .4
                if match <= t and t > g0: k = "wg" if t < w("knob", "slide") else "cool" if t < nx else "wy"
            N = 9
            for s, z, x0 in ((1, ZU, -.27 * sl), (-1, ZD, 0)):
                m_ = (1 + s * v) / 2 if not (one and t < e0 + .95 and s > 0) else full * (1 + v) / 2; m_ = 0 if one and t < e0 else m_
                for i in range(N): F[k].append(((XC + x0 - .30 + .075 * i, Y - .385, z + .012 * math.sin(t * 7 + i * 1.9)), 1.15 * max(0, min(1, m_ * N - (i * 4) % 9)), (0, 0, 0)))
            if (one and t > w("slosh", "rush") - .2) or two or last:
                d = .118; sh = -.42 * v; n = int(SEG[-1] / d); mv = min(1, A * 4) if not two else min(1, .35 + A * 3)
                for i in range(n + 1):
                    s = (i * d + sh) % (n * d); x, z = on_path(s); F[k].append(((x, FY - (.24 if abs(x - XL) < .18 and CZ[0] - .02 < z < CZ[1] + .02 else 0), z), 1.0 * max(.45, mv), (0, 0, 0)))
        if two:
            a0, wv, kn = w("ant", "wire") - .3, w("ant", "waves") - .3, w("match", "same") - .2; S["ant"].pop(t, a0); S["dial"].pop(t, match + .1); [S["t" + q[0]].pop(t, wv - .2 + .25 * i) for i, q in enumerate(ST)]; turn = self.at(self.SL, t); S["kn"].e.rotation_euler = (0, 1.0 * turn, 0)
            won = None if t < kn else 1 if t < w("knob", "slide") else 2 if t > w("knob", "next") - .5 else -1
            for i, (k, m, x, f, n) in enumerate(ST):
                if t < wv + .25 * i: continue
                dim = 1.0 if won is None or won == i else .5; a, b = Vector((x, 0, 3.155)), Vector((AX, 0, 2.86 + .20 * (2 - i))); L = b - a
                for j in range(46): u = j / 45; go = (t - wv - .25 * i) * 1.6; F[k].append(((a.x + L.x * u, Y - .10 - .07 * i, a.z + L.z * u + .075 * math.sin(TAU * (n * u * L.length / 2.2 - f * 1.4 * t)) * min(1, 8 * u)), .72 * dim * (1 if u < go else 0), (0, 0, 0)))
            if t > w("ant", "electrons") - .3:   # electrons in the wire outside shake
                for i in range(9): F["cool"].append(((AX, FY, 2.50 + .085 * i + .035 * sum(math.sin(TAU * f * 1.4 * t) for *_, f, _ in ST) / 1.5), .9, (0, 0, 0)))
        # --- a real swing
        if push <= t < ant:
            S["frame"].show(1); S["sw"].show(1); a = self.at(self.SA, t); T_ = 1.25; p0 = w("push", "pushes") - .15; ph = (t - p0) / T_; th = a * math.cos(TAU * ph); S["sw"].e.rotation_euler = (0, th, 0)   # +: seat to the left, where the hand waits
            q = ph % 1; bz = HZ - (LEN - .30) * math.cos(a); bx = -(LEN - .30) * math.sin(a) - .17
            if t > p0 - .3: S["hand"].pop(t, p0 - .3); go = math.sin(P * min(1, q / .30)) if q < .30 and t > p0 else 0; S["hand"].e.location = (bx - .06 + .16 * go, Y - .30, bz + .02); go > .5 and F["ring"].append(((bx + .10, Y - .55, bz), .10 + .25 * q, (0, 0, 0)))
        # --- the voice on the wave
        if voice <= t < bw:
            di, am, sp = w("voice", "diode") - .2, w("voice", "loud") - .2, w("voice", "speaker") - .3; S["dio"].pop(t, di); S["amp"].pop(t, w("voice", "amplifier") - .3); S["spk"].pop(t, sp); S["wv"].pop(t, di + .1); en = lambda s: .58 + .42 * math.sin(TAU * .55 * s) * (.7 + .3 * math.sin(TAU * .23 * s)); cut = ramp(t, di, di + .5); big = ramp(t, w("voice", "bigger") - .3, w("voice", "bigger") + .3)
            for i in range(148): s = t - (147 - i) * .016; e_ = lerp(.55, en(s), big); v = e_ * math.sin(TAU * 4.1 * s); z = v if v > 0 else v * (1 - cut); F["wy"].append(((-1.20 + 2.4 * i / 147, Y - .08, 2.20 - .10 * cut + .26 * z), .72, (0, 0, 0)))
            if t > di + .5: k = ramp(t, di + .5, di + .9); F["cool"] += [((-1.20 + 2.4 * i / 59, Y - .13, 2.10 + .29 * en(t - (59 - i) * .0399)), k, (0, 0, 0)) for i in range(60)]
            if t > sp + .3: S["cone"].e.location.y = -.10 - .06 * math.sin(TAU * 1.6 * t); sing(.80, Y - .3, 1.56, .62)
        if not voice <= t < bw: S["cone"].e.location.y = -.10
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("slosh", "swing"), w("push", "higher"), w("match", "grows"), w("knob", "next"), w("box", "radio")), (w("die", "stops") - .1, w("mix", "wins") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, slosh, die, push, ant, mix, match, knob, voice, end, fin = (w(k) - .12 for k in "start slosh die push ant mix match knob voice end end2".split()); bw = w("box", "box") - .3; mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46); hi = lambda x=0, d=-9.4, z=2.32: (g(x, d, 2.6), g(-.05, 0, z), 45)
        return [(-1, *mid(.4, -8.8, 2.1)), (s0, *mid(.1, -8.4, 2.1)), (s0 + .04, *mid(-.3, -8.6)), (slosh, *mid(.1, -8.0)), (w("slosh", "swing"), *mid(.3, -7.6)), (die, *mid(.1, -7.8)), (push, *mid(-.2, -8.2)), (push + .04, *mid(.3, -8.8, 2.10)), (ant, *mid(-.2, -8.3, 2.10)), (ant + .04, *mid(-.2, -8.6, 2.08)), (w("ant", "waves"), *hi(.2)), (mix, *hi(-.1)), (match, *hi(.2, -9.2)),
                (w("match", "grows"), *hi(.3, -8.8, 2.26)), (knob, *hi(0, -9.0, 2.28)), (w("knob", "slide"), *hi(-.3, -8.6, 2.24)), (voice, *hi(.2, -9.1, 2.28)), (voice + .04, *mid(-.2, -8.4)), (w("voice", "speaker"), *mid(.3, -8.0)), (bw, *mid(.2, -8.2)), (bw + .04, *mid(-.2, -8.8, 2.1)), (end, *mid(.2, -8.4, 2.1)), (end + .04, *mid(.4, -8.8, 2.1)), (fin, *mid(.1, -8.5, 2.1)), (fin + .04, *mid(-.2, -8.5)), (self.end + 2, *mid(.3, -7.9))]
