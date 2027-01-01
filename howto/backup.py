"""The router in a power cut: an adapter, a router and a lamp of the house, a battery that is connected by hand, both at once, two diodes, two glass tubes for the voltage, the charger chip, the laptop.
Yellow dots = the current. Green dots = the small current that fills the battery. The lamp at the top shows if the house has power."""
from kit import *

Y = -7.5; FY = Y - .22
AZ_, BZ, MZ, JX, RX_ = 2.28, 1.50, 1.89, .22, .88      # height of the adapter way, of the battery way, of the router; the junction; the router
POOLS["dot"] = lambda: pool(110, ball(.034, sub=2), mat("#ffe14a", glow=1.25))
POOLS["green"] = lambda: pool(40, ball(.032, sub=2), mat("#5be07a", glow=1.25))
POOLS["warm"] = lambda: pool(40, ball(.032, sub=2), mat("#ff6a5a", glow=1.2))
def way(*p):
    """a wire through points (x, z): -> function s (0..1) -> place, and its length"""
    L = [math.dist(a, b) for a, b in zip(p, p[1:])]; T = sum(L)
    def at(s):
        d = s * T
        for a, b, l in zip(p, p[1:], L):
            if d <= l or b is p[-1]: k = min(1, d / l); return (lerp(a[0], b[0], k), FY - .12, lerp(a[1], b[1], k))
            d -= l
    return at, T
WA, WB = way((-.82, AZ_), (JX, AZ_), (JX, MZ), (.60, MZ)), way((-.86, BZ), (JX, BZ), (JX, MZ), (.60, MZ))
WX = way((-.82, AZ_), (JX, AZ_), (JX, BZ), (-.86, BZ)); WC = way((-.60, AZ_), (-.60, BZ), (-.86, BZ))


class Movie(Film):
    USE = ("puff", "dot", "green", "warm"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, steel = (c[k] for k in "dark light brass white orange steel".split()); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu = mat("#e08a45"); green, gm = mat("#4fd06a", glow=.8), mat("#8c99a6")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        wire = lambda q, *p: [q.add(rod((a[0], FY - .05, a[1]), (b[0], FY - .05, b[1]), .020, 8), cu) for a, b in zip(p, p[1:])]
        def two(par, k, *on, off): S[k + "0"], S[k + "1"] = Part(par), Part(par); S[k + "0"].add(off[0], off[1]); S[k + "1"].add(on[0], on[1])
        # the adapter in its socket, with a small lamp that shows if there is power
        q = P_("ad", (-1.04, Y - .24, AZ_)); q.add(box(.36, .05, .44, .03, at=(-.02, .10, 0)), white); q.add(box(.30, .22, .30, .04), dark); two(q.e, "al", ball(.042, (0, -.12, .05), sub=3), mat("#5be07a", glow=1.5), off=(ball(.042, (0, -.12, .05), sub=3), gm))
        q = P_("lamp", (.95, Y - .22, 2.43)); q.add(cyl(.05, .09, "z", 20, at=(0, 0, .13)), brass); two(q.e, "ll", ball(.095, sub=3), mat("#ffe680", glow=1.6), off=(ball(.095, sub=3), gm))
        # the router: box, two antennas, lights, and its waves
        q = P_("ro", (RX_, Y - .26, MZ)); q.add(box(.56, .26, .17, .03), mat("#e9e4d8")); [q.add(box(.035, .035, .34, .01), dark, at=(x, .06, .22), rot=(0, r, 0)) for x, r in ((-.22, -.12), (.22, .12))]
        for k, m in (("r0", gm), ("r1", mat("#5be07a", glow=1.5)), ("r2", mat("#ffb13c", glow=1.5))): o = S[k] = Part(q.e); [o.add(box(.05, .02, .035, 0, at=(x, -.14, -.01)), m) for x in (-.15, -.05, .05, .15)]
        S["wv"] = []
        for r in (.10, .17, .24): o = Part(q.e, (0, -.02, .16)); o.add(tube([Vector((r * math.sin(a), 0, r * math.cos(a))) for a in [-.8 + 1.6 * i / 14 for i in range(15)]], .016, 8), mat("#7fe0ff", glow=1.3), smooth=True); S["wv"].append(o)
        # the battery
        def batt(q, m): q.add(box(.40, .20, .30, .03), m); q.add(box(.05, .12, .12, .01, at=(.22, 0, 0)), steel)
        q = P_("ba", (-1.04, Y - .26, BZ)); S["bc"], S["bh"] = Part(q.e), Part(q.e); batt(S["bc"], mat("#3a4048")); batt(S["bh"], mat("#ff5a30", glow=1.1)); o = S["bf"] = Part(q.e, (-.16, -.105, 0)); o.add(box(.32, .02, .18, .01, at=(.16, 0, 0)), green)
        # wires
        q = P_("wa"); wire(q, (-.90, AZ_), (JX, AZ_), (JX, MZ), (.62, MZ)); q = P_("wb"); wire(q, (-.84, BZ), (JX, BZ), (JX, MZ), (.62, MZ)); q = P_("wd"); q.add(ball(.038, (JX, FY - .05, MZ), sub=3), cu)
        # a diode: a dark body with a white ring at its end
        for k, z in (("d1", AZ_), ("d2", BZ)): q = P_(k, (-.20, FY - .07, z)); q.add(cyl(.075, .26, "x", 28), dark); q.add(cyl(.079, .05, "x", 28, at=(.085, 0, 0)), white)
        # glass tubes: how high the voltage of each side is
        for k, x, z, h in (("t1", -.56, AZ_ - .32, .24), ("t2", -.56, BZ + .07, .15)):
            q = P_(k, (x, FY - .10, z)); q.add(box(.13, .03, .29, .01, at=(0, .02, .145)), mat("#dff4f7")); q.add(box(.085, .03, h, 0, at=(0, -.01, h / 2 + .01)), mat("#4f9be8", glow=.9))
        q = P_("ch", (-.60, FY - .09, 1.90)); q.add(box(.24, .07, .22, .02), dark); [q.add(box(.05, .04, .025, 0, at=(x, 0, z)), steel) for x in (-.14, .14) for z in (-.06, .0, .06)]; two(q.e, "cl", ball(.035, (0, -.045, 0), sub=3), mat("#ffb13c", glow=1.5), off=(ball(.035, (0, -.045, 0), sub=3), mat("#5be07a", glow=1.5)))
        q = P_("wc"); wire(q, (-.60, AZ_), (-.60, BZ))
        # the finished box, and the laptop with its plug
        q = P_("bx", (-.28, Y - .28, MZ)); q.add(box(.62, .26, .46, .04), mat("#3f7fa8")); q.add(box(.50, .02, .15, .01, at=(0, -.135, -.08)), dark); [q.add(box(.085, .02, .09, 0, at=(-.18 + .12 * i, -.15, -.08)), green) for i in range(4)]; q.add(ball(.035, (.20, -.13, .13), sub=3), mat("#5be07a", glow=1.5)); q.add(box(.24, .02, .04, 0, at=(-.10, -.135, .13)), white)
        q = P_("wx"); wire(q, (-.90, AZ_), (-.28, AZ_), (-.28, 2.1)); wire(q, (.02, MZ), (.62, MZ))
        q = P_("lp", (.28, Y - .30, 1.72)); q.add(box(1.06, .05, .68, .03, at=(0, .10, .36)), dark); S["lps"] = Part(q.e); S["lps"].add(box(.96, .02, .58, 0, at=(0, .065, .36)), mat("#8fd3ff", glow=.9)); S["lps"].add(ball(.26, (.18, .06, .10), (1, .05, .55), sub=3), mat("#5bb04a", glow=.6)); q.add(box(1.14, .46, .06, .02, at=(0, -.12, 0)), light); q.add(box(.86, .24, .02, 0, at=(0, -.10, .035)), dark); S["lpb"] = [Part(q.e, (.30 + .05 * i, .05, .58)) for i in range(4)]; [o.add(box(.036, .02, .06, 0), green) for o in S["lpb"]]
        q = P_("pl", (-.60, Y - .42, 1.72)); q.add(box(.20, .09, .08, .02), dark); q.add(box(.08, .05, .04, 0, at=(.13, 0, 0)), steel); q.add(tube([Vector((-.10 - .50 * v, 0, .56 * v * v)) for v in [i / 12 for i in range(13)]], .018, 8), dark, smooth=True)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, ha, bo, di, wi, cut, ch, lap, end, fin = (w(k) - .12 for k in "start hand both diode win cut chip lap end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin
        for k in "ad lamp ro ba wa wb wd d1 d2 t1 t2 ch wc bx wx lp pl".split(): S[k].show(0)
        for k in "al ll r wv cl".split():
            for o in ([S[k + "0"], S[k + "1"]] if k in ("al", "ll", "cl") else S["wv"] if k == "wv" else [S["r0"], S["r1"], S["r2"]]): o.show(0)
        [S[k].show(0) for k in ("bc", "bh")]; S["bf"].show(1); S["lps"].show(1); [o.show(1) for o in S["lpb"]]; S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, lap, end, fin)]
        power = 1; net = 1; boot = 0; fill = .9; hot = 0; house = 1
        def run(W, a, g=1, pl="dot", sp=.9, back=False, t1=1e9):
            """dots that start to run along a wire at the moment a, and run out after t1"""
            at, L = W; n = max(2, int(L / .13))
            for i in range(n):
                s = (i / n + t * sp / L) % 1; u = s * L / sp
                if t - u > a and t - u < t1: F[pl].append((at(1 - s if back else s), g, (0, 0, 0)))
        if tease:
            o = w("come", "cut") - .15 if t < s0 else end - 9; power = t < o; [S[k].show(1) for k in ("ad", "lamp", "bx", "wx", "ro")]
            if t < s0: S["bx"].pop(t, w("come", "box") - .3)
            A, B = way((-.82, AZ_), (-.28, AZ_), (-.28, 2.12)), way((.04, MZ), (.60, MZ)); run(A, -9, t1=o); run(B, -9)
        elif last: S["ro"].pop(t, w("end2", "router") - .35); S["ad"].pop(t, w("end2", "adapter") - .35); house = 0; net = t > w("end2", "adapter") + .5; net and S["wa"].show(1); net and run(WA, w("end2", "adapter") + .1); power = 1
        elif lap <= t < end:
            house = 0; S["lp"].show(1); p = w("lap", "pull") - .1; S["pl"].show(1); k = ramp(t, p, p + .35); S["pl"].e.location = (-.46 - .30 * k, Y - .42, 1.72 + .10 * math.sin(P * k)); v = ramp(t, p, p + .3)
            n = 4 if t < p + .2 else 3; [o.show(1 if i < n else 0) for i, o in enumerate(S["lpb"])]
            if k < .1: [F["dot"].append(((-.56 - .46 * u, Y - .50, 1.72 + .50 * u * u), 1, (0, 0, 0))) for u in [1 - ((t * 1.3 + i / 5) % 1) for i in range(5)]]
        else:
            x0, x1, x2 = w("start", "out") - .1, bo + .1, w("cut", "out") - .1; x3 = ch + .1; power = not (x0 <= t < x1 or x2 <= t < x3); bt = w("hand", "battery") - .35; hd = w("hand", "hand") - .2
            S["ro"].pop(t, w("start", "router") - .35) if t < ha else S["ro"].show(1); S["ad"].pop(t, w("start", "adapter") - .35) if t < ha else S["ad"].show(1); S["lamp"].pop(t, w("start", "adapter") - .1) if t < ha else S["lamp"].show(1)
            on0 = w("start", "adapter") + .1; S["wa"].show(1 if on0 - .1 < t < hd - .15 or t >= bo else 0); S["wb"].show(1 if t >= hd else 0); S["wd"].show(1 if t >= bo else 0)
            if t >= bt: S["ba"].pop(t, bt) if t < bo else S["ba"].show(1)
            net = on0 + .3 < t < x0 + .05 or t >= x1 + .1
            if hd <= t < x1 + .1: net, boot = 0, 1
            if t < hd: run(WA, on0, t1=x0)
            if hd <= t < bo: run(WB, hd)
            p0, d0 = w("both", "pushes") - .2, w("diode", "diode") - .35; d9 = w("diode", "forward") - .2
            if bo <= t < d0 + .5: run(WA, x1); run(WX, p0, 1.15 * (1 - ramp(t, d0, d0 + .4)), "warm", 1.3); hot = ramp(t, w("both", "hot") - .5, w("both", "hot")) * (1 - ramp(t, d0 + .2, d0 + .6))
            if t >= d0: S["d1"].pop(t, d0); S["d2"].pop(t, d0 + .25)
            b1, b2 = w("cut", "battery") - .45, x3 + .15
            if t >= d0 + .5: run(WA, x1, t1=x2); run(WB, x2 - .15, t1=b2); run(WA, x3)
            n0 = w("diode", "flow") - .2
            if n0 < t < wi: F["warm"] += [((lerp(JX, -.03, min(1, 1.6 * v)), FY - .12, BZ), 1.2 * math.sin(P * v), (0, 0, 0)) for i in range(3) for v in [((t - n0) * .9 + i / 3) % 1]]     # it comes back and ends at the closed door
            tu = w("win", "higher") - .4
            if tu < t < ch: S["t1"].pop(t, tu); S["t2"].pop(t, tu + .15)
            fill = .9 - .55 * ramp(t, x2, x2 + 4.5) if t < ch else .35 + .55 * ramp(t, w("chip", "fills") - .1, w("chip", "stops") - .1)
            if t >= ch: c0 = w("chip", "chip") - .35; S["ch"].pop(t, c0); S["wc"].show(1 if t > c0 else 0); full = t > w("chip", "stops") - .1; S["cl0" if full else "cl1"].show(1 if t > c0 + .2 else 0); run(WC, c0 + .2, pl="green", sp=.45, t1=w("chip", "stops") - .1)
        if S["ad"].e.scale.x > .01: S["al1" if power else "al0"].show(1)
        if house and S["lamp"].e.scale.x > .01: S["ll1" if power else "ll0"].show(1)
        if S["ba"].e.scale.x > .01: S["bh" if hot > .5 else "bc"].show(1); S["bf"].e.scale = (max(.05, fill), 1, 1)
        else: S["bf"].show(0)
        if S["ro"].e.scale.x > .01:
            S["r1" if net else "r2" if boot and math.sin(t * 9) > 0 else "r0"].show(1)
            if net: [o.show(1 if (t * 2.2) % 4 > i else 0) for i, o in enumerate(S["wv"])]
        if S["lp"].e.scale.x < .01: S["lps"].show(0); [o.show(0) for o in S["lpb"]]
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("diode", "forward"), w("cut", "nothing"), w("chip", "stops"), w("lap", "running")), (w("start", "gone") - .1, w("hand", "minutes") - .1, w("both", "hot") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, ha, bo, di, wi, cut, ch, lap, end, fin = (w(k) - .12 for k in "start hand both diode win cut chip lap end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.5), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.0)), (s0 + .04, *mid(-.3, -8.5)), (w("start", "out"), *mid(.1, -7.8)), (ha, *mid(.2, -8.2)), (w("hand", "hand"), *mid(0, -7.7)), (bo, *mid(-.2, -8.1)), (w("both", "hot"), *mid(-.1, -7.6)), (di, *mid(.2, -8.1)), (w("diode", "forward"), *mid(0, -7.6)), (wi, *mid(.2, -8.0)), (w("win", "waits"), *mid(0, -7.6)), (cut, *mid(-.1, -8.1)), (w("cut", "nothing"), *mid(.1, -7.6)),
                (ch, *mid(-.2, -8.1)), (w("chip", "stops"), *mid(0, -7.7)), (lap, *mid(.1, -8.1)), (lap + .04, *mid(.3, -8.4)), (end, *mid(0, -7.8)), (end + .04, *mid(.2, -8.4)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.4)), (self.end + 2, *mid(.2, -7.7))]
