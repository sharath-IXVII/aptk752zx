"""The fan regulator: socket and fan on a board, one part in the way (resistor that glows, capacitor whose plates fill and empty), then three ways side by side (small capacitor, bigger capacitor, plain wire) and a knob that picks; at the end the wall and the ceiling fan.
Yellow dots = the current, going back and forth. Red dots = heat. Blue dots = electrons waiting on a plate."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .06
XB, XF, XE = -1.02, .78, -.24              # socket, fan, the part in the way
ZT, ZB, ZF = 2.41, 1.34, 1.90
NL, NR, ROW = -.66, .18, (2.41, 2.13, 1.85)
POOLS["dot"] = lambda: pool(120, ball(.036, sub=2), mat("#ffe14a", glow=1.25))
POOLS["cool"] = lambda: pool(60, ball(.030, sub=2), mat("#59c8ff", glow=1.2))
POOLS["warm"] = lambda: pool(40, ball(.036, sub=2), mat("#ff5b3a", glow=1.2))
class Path:
    def __init__(s, *p): s.p = p; s.s = np.cumsum([0] + [math.dist(a, b) for a, b in zip(p, p[1:])])
    def at(s, x): i = min(len(s.p) - 2, max(0, int(np.searchsorted(s.s, x)) - 1)); k = (x - s.s[i]) / max(1e-6, s.s[i + 1] - s.s[i]); return tuple(lerp(a, b, k) for a, b in zip(s.p[i], s.p[i + 1]))
def way(z): return Path((XB, 2.10), (XB, ZT), (NL, ZT), (NL, z), (NR, z), (NR, ZT), (XF, ZT), (XF, ZF + .12)) if z != ZT else Path((XB, 2.10), (XB, ZT), (XF, ZT), (XF, ZF + .12))
WAYS = [way(z) for z in ROW]; BACK = Path((XF, ZF - .12), (XF, ZB), (XB, ZB), (XB, 1.66))


class Movie(Film):
    USE = ("puff", "dot", "cool", "warm", "wind"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, copper = (c[k] for k in "dark light brass white orange copper".split()); red, blue, grey = mat("#ff6a4d"), mat("#4f9be8"), mat("#c9d2dc", "metal"); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("sock", (XB, Y - .06, 1.88)); q.add(box(.40, .10, .46, .03), white); q.add(cyl(.155, .03, "y", 36, at=(0, -.055, 0)), mat("#d9d2c0")); [q.add(cyl(.030, .03, "y", 16, at=(x, -.075, z)), dark) for x, z in ((-.065, -.03), (.065, -.03), (0, .075))]
        def blades(q, r, w_, m):
            for i in range(3): a = TAU * i / 3; q.add(box(r - .06, .022, w_, .03), m, at=((r + .08) / 2 * math.cos(a), 0, (r + .08) / 2 * math.sin(a)), rot=(.22, -a, 0))
        q = P_("fan", (XF, Y - .16, ZF)); q.add(cyl(.05, .16, "y", 16, at=(0, .09, 0)), dark); o = S["rot"] = Part(q.e); blades(o, .46, .17, mat("#e8b04a")); o.add(cyl(.115, .11, "y", 32, bev=.02), mat("#7a4a2c")); o.add(cyl(.05, .13, "y", 20), brass)
        q = P_("wl"); W(q, red, (XB, 2.10), (XB, ZT), (NL, ZT)); W(q, red, (NR, ZT), (XF, ZT), (XF, ZF)); W(q, blue, (XF, ZF), (XF, ZB), (XB, ZB), (XB, 1.66))
        q = P_("wm"); W(q, red, (NL, ZT), (NR, ZT))                                         # straight through
        q = P_("wg"); W(q, red, (NL, ZT), (XE - .07, ZT)); W(q, red, (XE + .07, ZT), (NR, ZT))   # with a gap
        q = P_("res", (XE, Y - .12, ZT)); R0 = [(.10, .44), (.06, .56)]; S["rc"], S["rh"] = q.add(cyl(.10, .46, "x", 28, bev=.02), mat("#e6c79a")), q.add(cyl(.10, .46, "x", 28, bev=.02), mat("#ff5a30", glow=1.2)); [q.add(cyl(.104, .045, "x", 28, at=(x, 0, 0)), m) for x, m in ((-.14, mat("#7a4a2c")), (-.04, dark), (.06, mat("#c04a35")), (.15, brass))]
        def capa(k, z, h): q = P_(k, (XE, Y - .14, z)); [q.add(box(.035, .30, h, .008, at=(s * .072, 0, 0)), copper if s < 0 else grey) for s in (-1, 1)]
        capa("c0", ZT - .0, .34); capa("c1", ROW[0], .15); capa("c2", ROW[1], .27)
        for i, z in enumerate(ROW):
            q = P_(f"r{i}"); W(q, mat("#8a93a0"), *([(NL, ROW[i - 1] if i else ZT), (NL, z)] if i else [(NL, z), (NL + .01, z)])); W(q, mat("#8a93a0"), *([(NR, ROW[i - 1]), (NR, z)] if i else [(NR - .01, z), (NR, z)]))
            if i < 2: W(q, mat("#8a93a0"), (NL, z), (XE - .07, z)); W(q, mat("#8a93a0"), (XE + .07, z), (NR, z))
            else: W(q, mat("#8a93a0"), (NL, z), (NR, z))
        def knob(q, r): q.add(cyl(r * 1.5, .03, "y", 40), white); [q.add(box(.018, .02, .05, 0), orange, at=(r * 1.28 * math.sin(a), -.02, r * 1.28 * math.cos(a)), rot=(0, a, 0)) for a in (-1.0, 0, 1.0)]; o = Part(q.e, (0, -.04, 0)); o.add(cyl(r, .10, "y", 32, bev=.015), dark); o.add(box(.035, .02, r * .9, 0, at=(0, -.056, r * .5)), white); return o
        q = P_("kn", (XE, Y - .10, 1.60)); S["k1"] = knob(q, .135)
        # the wall of a room: plate with switches and the knob; the fan under the ceiling
        q = P_("room", (0, Y - .02, 0)); q.add(box(2.62, .05, 1.50, .01, at=(0, .06, 1.94)), mat("#e9d9b8")); q.add(box(2.70, .50, .08, .01, at=(0, -.14, 2.72)), mat("#cdb58c")); q.add(box(2.62, .07, .12, .01, at=(0, .03, 1.24)), mat("#a4632f"))
        q = P_("plate", (-.72, Y - .06, 1.86)); q.add(box(.86, .06, .44, .03), white); [q.add(box(.13, .03, .22, .01, at=(x, -.04, 0)), mat("#f7f3ea")) for x in (-.31, -.14)]; [q.add(box(.03, .01, .05, 0, at=(x, -.058, .06)), red) for x in (-.31, -.14)]; h = Part(q.e, (.20, -.03, 0)); S["k2"] = knob(h, .115); S["kh"] = h
        q = P_("cfan", (.62, Y - .34, 2.34)); q.add(rod((0, 0, .04), (0, 0, .36), .025, 12), dark); q.add(cyl(.10, .06, "z", 28, at=(0, 0, .34)), brass); o = S["crot"] = Part(q.e); [o.add(box(.44, .15, .018, .02), mat("#e8b04a"), at=(.34 * math.cos(a), .34 * math.sin(a), 0), rot=(.16, 0, a)) for a in (0, TAU / 3, 2 * TAU / 3)]; o.add(cyl(.12, .11, "z", 32, bev=.02), mat("#7a4a2c")); o.add(ball(.05, (0, 0, -.06), sub=2), brass)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self):
        """V: how much current runs (0 .. 1); from it the turning of the fan and the swing of the dots"""
        w = self.w; T, q = self.T, self.q; self.day = 1; c0 = self.clicks = [w("knob", "click") - .12 + .5 * i for i in range(3)]
        K = [(w("start", "back") - .2, 1), (w("res", "resistor") - .1, .45), (w("cap") - .1, 0), (w("cap", "fills") - .2, .45), (w("small") - .1, 0), (w("small", "fills") - .2, .25), (w("big", "bigger"), .55), (w("big", "wire"), 1), (c0[0], .25), (c0[1], .55), (c0[2], 1), (w("end2") - .2, 0), (w("end2", "fan") + .2, 1)]
        V = np.zeros_like(T); last = 0
        for t, v in K: V = V + (v - last) * q(t, t + .15); last = v
        self.V = V; sp = np.zeros_like(T); x = 0; a = self.dt / .45
        for i, v in enumerate(V): x += (v - x) * a; sp[i] = x
        self.G = self.turned(1.9 * sp); self.OS = self.turned(np.where(T < w("start", "back") - .2, 0, .95))
        W0 = w("wall"); self.RS = self.turned(np.where(T < w("start"), 1.6 - 1.25 * q(w("come", "slows") - .2, w("come", "slows") + .9), 1.6 - 1.25 * q(w("wall", "slow") - .3, w("wall", "slow") + .8)))

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, res, cap, cool, small, big, knob, wall, end, fin = (w(k) - .12 for k in "start res cap cool small big knob wall end end2".split()); room = t < s0 or wall <= t < fin; last = t >= fin; three = small <= t < wall
        for k in "sock fan wl wm wg res c0 c1 c2 r0 r1 r2 kn room plate cfan".split(): S[k].show(0)
        [S[k].show(1) for k in ("rot", "k1", "k2", "kh", "crot")]; S["bench"].show(1); S["board"].show(0 if room else 1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, small, wall, fin)]
        V = self.at(self.V, t); os_ = self.at(self.OS, t); swing = math.sin(TAU * os_); hot = 0
        # --- the room
        if room:
            S["room"].show(1); S["plate"].show(1); S["cfan"].show(1); S["crot"].e.rotation_euler = (0, 0, TAU * self.at(self.RS, t)); a = ramp(t, w("come", "slows") - .2, w("come", "slows") + .3) if t < s0 else ramp(t, w("wall", "slow") - .3, w("wall", "slow") + .2) if t < end else 1; S["k2"].e.rotation_euler = (0, 1.0 - 2.0 * a, 0)
            if wall <= t < w("wall", "hides") + 2.0: S["kh"].show(1 + .12 * max(0, math.sin((t - w("wall", "hides") + .2) * 6)))
            for i in range(0): v = (t * (1.3 - .8 * a) + i / 8) % 1; F["wind"].append(((.62 + (i % 4 - 1.5) * .24, Y - .5, 2.20 - .75 * v), (.030, 1, 5.5 * math.sin(P * v) * (1 - .4 * a)), (0, 0, 0)))
        else:
            S["fan"].show(1); S["sock"].show(1); S["wl"].show(1); S["rot"].e.rotation_euler = (0, TAU * self.at(self.G, t), 0); row = 0; gap = False; z = ZT
            if last: S["wm"].show(1)
            elif t < small:
                if t < res: S["fan"].pop(t, w("start", "fan") - .35); S["sock"].pop(t, w("start", "socket") - .35); S["wl"].pop(t, w("start", "socket") - .3); S["wm"].pop(t, w("start", "socket") - .2)
                else:
                    r0 = w("res", "resistor") - .3; S["wm"].show(1 if t < cap else 0); S["res"].pop(t, r0, w("cap", "capacitor") - .5); hot = ramp(t, w("res", "heat") - .4, w("res", "hot")) * (t < cap)
                    if t >= cap: S["wg"].show(1); S["c0"].pop(t, w("cap", "capacitor") - .35); gap = True
            else:
                for i in range(3): S[f"r{i}"].show(1)
                S["c1"].pop(t, small + .1); S["c2"].pop(t, small + .2); S["kn"].pop(t, knob - .1) if t >= knob - .1 else None
                b0, b1 = w("big", "bigger") + .05, w("big", "wire") + .05; c = self.clicks; row = 0 if t < b0 else 1 if t < b1 else 2 if t < c[0] else 0 if t < c[1] else 1 if t < c[2] else 2; gap = row < 2; z = ROW[row]
                a = [1.0 * (r - 1) for r in (0, 1, 2)]; k = 2 if t < c[0] else 0; ang = lerp(1.0, -1.0, ramp(t, c[0] - .1, c[0] + .08)) + ramp(t, c[1] - .1, c[1] + .08) + ramp(t, c[2] - .1, c[2] + .08); S["k1"].e.rotation_euler = (0, ang, 0)
                pt = {0: "c1", 1: "c2"}.get(row)
                if pt and t > small + .7: S[pt].show(1 + .10 * abs(math.sin(t * 4)))
            # the current: a row of dots that swings back and forth, wide or narrow
            on = 1 if last else ramp(t, w("start", "back") - .4, w("start", "back"))
            if on > 0:
                d = .125; sh = .52 * V * swing
                for p, sg in ((WAYS[row], 1), (BACK, 1)):
                    n = int(p.s[-1] / d)
                    for i in range(n):
                        x, zz = p.at((i * d + sh * sg) % (n * d))
                        if gap and abs(x - XE) < .10 and abs(zz - z) < .02: continue
                        if hot > 0 or (res <= t < cap): pass
                        F["dot"].append(((x, FY - (.10 if res <= t < cap and abs(x - XE) < .26 else 0), zz), on * (.75 + .35 * V), (0, 0, 0)))
                if gap:   # what waits on the plates
                    q = -math.cos(TAU * os_); h, N = ((.34, 7) if t < small else ((.15, 3), (.27, 6))[row]); m = min(1, V / (.45 if t < small else (.25, .55)[row]))
                    for s in (-1, 1):
                        for i in range(N): F["cool"].append(((XE + s * .115, FY - .20, z - h / 2 + h * (i + .5) / N), 1.3 * m * min(1, max(0, (1 + s * q) / 2 * N - (i * 3) % N)), (0, 0, 0)))
            if hot > .05: F["warm"] += [((XE + .20 * math.sin(i * 2.4) + .03 * math.sin(t * 5 + i), FY - .16, ZT + .10 + .52 * v), 1.2 * hot * math.sin(P * v), (0, 0, 0)) for i in range(16) for v in [(t * .7 + i / 16) % 1]]
            if V > .1: sp = V; F["wind"] += [((XF + .34 * math.cos(i * 1.1), Y - .45 - 1.1 * v, ZF + .34 * math.sin(i * 1.1)), (.05, 12 * sp * math.sin(P * v), .6), (0, 0, 0)) for i in range(0) for v in [(t * 1.6 * sp + i / 6) % 1]]
        vis = S["res"].e.scale.x > .01; S["rh"].hide_render, S["rc"].hide_render = not (vis and hot > .45), not vis or hot > .45
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "full"), w("cool", "cool"), w("big", "full"), w("knob", "picks"), w("wall", "less")), (w("res", "hot") - .1,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, res, cap, cool, small, big, knob, wall, end, fin = (w(k) - .12 for k in "start res cap cool small big knob wall end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46); near = lambda x=0, d=-7.0: (g(x, d, 2.45), g(-.12, 0, 2.12), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.1)), (s0 + .04, *mid(-.3, -8.6)), (w("start", "spins"), *mid(.1, -7.8)), (res, *mid(.2, -8.1)), (w("res", "heat"), *near(-.1, -7.2)), (cap, *mid(.1, -7.8)), (w("cap", "fills"), *near(.1)), (cool, *near(-.1, -7.2)), (small, *mid(.1, -8.0)), (small + .04, *mid(.3, -8.4)), (w("small", "little"), *mid(0, -7.7)), (big, *mid(-.2, -8.0)), (knob, *mid(.1, -7.7)), (wall, *mid(-.1, -7.9)),
                (wall + .04, *mid(-.2, -8.5)), (end, *mid(.2, -7.9)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.5)), (self.end + 2, *mid(.2, -7.8))]
