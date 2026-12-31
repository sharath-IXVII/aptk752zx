"""Silence out of two sounds: a speaker that shakes the air, a second one that does the opposite, a noisy bus, a headphone cup cut open (microphone, amplifier, speaker, ear), three traces (noise, its mirror picture, the sum), a listener.
White dots = air. Yellow = noise, blue = the mirror wave and its current, green = what the ear gets."""
from kit import *

Y = -7.5; FY = Y - .26
AXX, AZZ = [-.66 + .098 * i for i in range(13)], [1.52 + .165 * i for i in range(6)]     # the air between speaker and ear
HX, HZ = .98, 1.98                          # the listener's head
CX, CZ = .20, 1.92                          # the cup, cut open
R1, R2, R3 = 2.42, 1.98, 1.50               # three traces
POOLS["air"] = lambda: pool(90, ball(.030, sub=2), mat("#eaf6ff", glow=1.05))
POOLS["dot"] = lambda: pool(170, ball(.030, sub=2), mat("#ffe14a", glow=1.25))
POOLS["cool"] = lambda: pool(150, ball(.030, sub=2), mat("#59c8ff", glow=1.2))
POOLS["green"] = lambda: pool(90, ball(.034, sub=2), mat("#5be07a", glow=1.25))
POOLS["ring"] = lambda: pool(16, ringm(1, .955, .012, "y", 56), mat("#fff6c0", glow=1.1), False)
def noise(t): return .55 * math.sin(TAU * .9 * t) + .33 * math.sin(TAU * 1.63 * t + 1) + .18 * math.sin(TAU * 2.71 * t + 2)
def tune(t): return .8 * math.sin(TAU * 2.0 * t) * (.55 + .45 * math.sin(TAU * .5 * t))


class Movie(Film):
    USE = ("puff", "air", "dot", "cool", "green", "ring"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, steel = (c[k] for k in "dark light brass white orange steel".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); skin, hair = mat("#f2b98c"), mat("#4a2f28")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        for k, m in (("sa", mat("#7a3f63")), ("sb", mat("#2f6fa8"))):   # speakers seen from the side, facing the ear
            q = P_(k, (-1.0, Y - .25, 2.0)); q.add(box(.32, .34, .56, .03), m); q.add(ringm(.24, .19, .05, "x", 40, at=(.17, 0, 0)), light); o = S[k + "c"] = Part(q.e, (.17, 0, 0)); o.add(cyl(.19, .07, "x", 36, r2=.10), mat("#c9d2dc")); o.add(ball(.085, (.05, 0, 0), sub=3), orange)
        # the listener, looking at us; the ear turned to the sound
        q = P_("lis", (HX, Y - .25, HZ)); q.add(cyl(.21, .30, "z", 28, at=(0, .02, -.60), r2=.13), mat("#27a6a4")); q.add(cyl(.085, .20, "z", 20, at=(0, .02, -.38)), skin); q.add(ball(.30, (0, 0, 0), (.92, .92, 1.05), sub=3), skin, smooth=True); q.add(ball(.315, (0, .06, .06), (.95, .95, 1.03), sub=3), hair, smooth=True); [q.add(ball(.075, (s * .285, -.01, -.03), (.55, .8, 1.1), sub=2), skin, smooth=True) for s in (-1, 1)]; [q.add(ball(.032, (s * .10, -.268, .03), sub=2), dark) for s in (-1, 1)]
        arc = lambda up: tube([Vector((-.085 + .17 * i / 10, -.262 + .01 * abs(i - 5) / 5, -.125 + up * .035 * ((i - 5) / 5) ** 2 - up * .015)) for i in range(11)], .013, 8); S["smile"], S["frown"] = q.add(arc(1), dark), q.add(arc(-1), dark)
        h = S["hp"] = Part(q.e); h.add(tube([Vector((.335 * math.cos(a), 0, .02 + .375 * math.sin(a))) for a in [P * i / 24 for i in range(25)]], .034, 12), mat("#e4574a"), smooth=True); [h.add(cyl(.145, .11, "x", 32, at=(s * .335, -.02, -.03), bev=.02), mat("#e4574a")) for s in (-1, 1)]; [h.add(cyl(.10, .02, "x", 28, at=(s * .395, -.02, -.03)), dark) for s in (-1, 1)]
        # a bus from the side
        q = P_("bus", (-.72, Y - .30, 1.60)); q.add(box(1.02, .40, .52, .06), mat("#f2a52b")); [q.add(box(.17, .02, .19, .01, at=(-.36 + .23 * i, -.205, .10)), mat("#bfe9f7", glow=.6)) for i in range(4)]; q.add(box(1.03, .41, .05, 0, at=(0, 0, -.10)), mat("#c04a35"))
        for x in (-.30, .30): q.add(cyl(.125, .10, "y", 28, at=(x, -.17, -.28)), dark); q.add(cyl(.055, .11, "y", 20, at=(x, -.175, -.28)), light)
        # the cup cut open: shell, cushions, microphone outside, amplifier and speaker inside, the ear
        q = P_("cup", (CX, Y - .20, CZ)); q.add(ringm(.60, .52, .30, "y", 40, a0=0, a1=TAU), mat("#e4574a")); q.add(cyl(.53, .04, "y", 40, at=(0, .13, 0)), mat("#23405e")); q.add(box(.30, .34, .56, 0, at=(.52, 0, 0)), mat("#1f4d58")); [q.add(box(.20, .32, .20, .07, at=(.42, 0, s * .40)), mat("#59405e")) for s in (-1, 1)]
        q.add(box(.10, .16, .20, .02, at=(-.62, -.02, 0)), dark); q.add(ball(.085, (-.70, -.02, 0), (.8, 1, 1), sub=3), steel); q.add(box(.24, .10, .22, .02, at=(-.24, -.06, 0)), mat("#59608a")); [q.add(box(.12, .012, .028, 0, at=(-.24, -.115, 0)), white)]; q.add(box(.10, .20, .36, .02, at=(.10, -.03, 0)), mat("#7a3f63")); o = S["cc"] = Part(q.e, (.16, -.03, 0)); o.add(cyl(.15, .06, "x", 32, r2=.08), mat("#c9d2dc")); o.add(ball(.055, (.04, 0, 0), sub=2), orange)
        q.add(rod((-.57, -.12, 0), (-.36, -.12, 0), .018, 8), blue); q.add(rod((-.12, -.12, 0), (.06, -.12, 0), .018, 8), blue)
        q = P_("ear", (1.02, Y - .18, CZ)); q.add(ball(.36, (.14, .06, 0), (.62, .5, 1.25), sub=3), skin, smooth=True); q.add(ringm(.25, .185, .07, "y", 48, at=(.05, -.09, .03)), skin); q.add(ball(.075, (.03, -.12, -.02), (1, .5, 1.3), sub=2), mat("#8a4f3c"), smooth=True)
        # signs beside the three traces
        q = P_("i1", (-1.02, Y - .12, R1)); q.add(cyl(.075, .20, "x", 24, at=(.05, 0, 0)), dark); q.add(ball(.095, (-.08, 0, 0), sub=3), steel)
        q = P_("i2", (-1.02, Y - .12, R2)); q.add(cyl(.20, .10, "y", 3), mat("#59608a")); q.add(box(.13, .012, .032, 0), white, at=(0, -.057, 0))
        q = P_("i3", (-1.02, Y - .10, R3)); q.add(ball(.13, (0, 0, 0), (.62, .4, 1.1), sub=3), skin, smooth=True); q.add(ringm(.115, .075, .05, "y", 28, at=(-.01, -.035, .02)), skin); q.add(ball(.030, (0, -.055, -.01), sub=2), mat("#8a4f3c"))
        q = P_("plus", (-1.02, Y - .06, (R1 + R2) / 2)); 
        q = P_("sg"); z = (R1 + R2) / 2 - .01; [q.add(box(*s, 0), white, at=(-.74, Y - .02, z)) for s in ((.19, .03, .05), (.05, .03, .19))]; z = (R2 + R3) / 2; [q.add(box(.19, .03, .045, 0), white, at=(-.74, Y - .02, z + d)) for d in (-.045, .045)]
        q = P_("l1"); q.add(box(1.88, .012, .010, 0), mat("#4d8792"), at=(.31, Y + .01, R1)); q = P_("l2"); q.add(box(1.88, .012, .010, 0), mat("#4d8792"), at=(.31, Y + .01, R2)); q = P_("l3"); q.add(box(1.88, .012, .010, 0), mat("#4d8792"), at=(.31, Y + .01, R3))
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, two, bus, mic, flip, fast, sm_, clap, music, end, fin = (w(k) - .12 for k in "start two bus mic flip fast sum clap music end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin; one = s0 <= t < bus; cup = mic <= t < flip or fast <= t < sm_; tr = flip <= t < fast or sm_ <= t < end
        for k in "sa sb lis hp bus cup ear i1 i2 i3 plus sg l1 l2 l3".split(): S[k].show(0)
        [S[k].show(1) for k in ("sac", "sbc", "cc")]; S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, bus, mic, flip, fast, sm_, end, fin)]; happy = 1; f = 1.25
        def air(d, m=lambda x: 1.0):
            for j, z in enumerate(AZZ):
                for i, x in enumerate(AXX): F["air"].append(((x + d(x), FY, z), m(x), (0, 0, 0)))
        wave = lambda x, a, u: a * math.sin(TAU * (f * u - (x + .66) / .80))
        # --- one speaker, two speakers
        if one or last:
            S["lis"].show(1); p0 = w("start", "pushes") - .12 if not last else fin + .5
            if last: S["sa"].show(1)
            else: S["sa"].pop(t, w("start", "speaker") - .35)
            b0, op, st = w("two", "second") - .3, w("two", "opposite") - .15, w("two", "still") - .2; on = ramp(t, p0, p0 + .3); u = t - p0; mv = ramp(t, two, two + .5) if not last else 0; calm = ramp(t, op, st + .3) if not last else 0; a = math.sin(TAU * f * u) * on; S["sac"].e.location = (.17 + .055 * a, 0, 0); S["sa"].e.location.z = 2.0 + .30 * mv
            reach = lambda x: min(1, max(0, u * 1.4 - (x + .66) * .9))
            air(lambda x: wave(x, .058, u) * on * reach(x) * (1 - calm), lambda x: ramp(t, s0 + .1, s0 + .6) if not last else 1)
            if not last and t > b0: S["sb"].pop(t, b0); S["sb"].e.location.z = 1.70; S["sbc"].e.location = (.17 - .055 * a * ramp(t, op, op + .3), 0, 0)
            if u > 1.2 and calm < .6: F["ring"] += [((HX - .30 - .06 * v, FY - .1, HZ - .03), .07 + .10 * v, (0, 0, 0)) for v in [(t * 1.3) % 1]]
        # --- the bus (and the listener with headphones at the beginning and the end)
        if bus <= t < mic or tease:
            S["lis"].show(1); S["bus"].show(1) if tease else S["bus"].pop(t, w("bus", "bus") - .4); bz = 1.60 + .010 * math.sin(t * 40); S["bus"].e.location.z = bz
            if tease: S["hp"].show(1)
            go = 1 if tease else ramp(t, w("bus", "bus") - .1, w("bus", "bus") + .4); happy = tease; lim = .42 if tease else 9
            for j, z in enumerate(AZZ[2:] if False else AZZ):
                for i in range(8): x = -.14 + .100 * i; F["air"].append(((x + .085 * go * noise(1.5 * t - 1.2 * x), FY, z), 1.0, (0, 0, 0)))
            for i in range(3): v = (t * .8 + i / 3) % 1; F["ring"].append(((-.72, Y - .55, 1.70), go * (.35 + .75 * v) * min(1, 5 * (1 - v)), (0, 0, 0)))
            if not tease: S["lis"].e.rotation_euler = (0, .10 * go * math.sin(t * 9), 0)
        if not (bus <= t < mic): S["lis"].e.rotation_euler = (0, 0, 0)
        # --- the cup, cut open
        if cup:
            if t < flip: S["cup"].pop(t, mic); S["ear"].pop(t, mic + .15); m0 = w("mic", "microphone") - .2; hear = w("mic", "first") - .3; k = 1 + .10 * max(0, math.sin((t - m0) * 7)) * (m0 < t < m0 + 1.4); S["cup"].e.scale = tuple(k * v for v in S["cup"].e.scale); run = t > hear; race = 0
            else: S["cup"].show(1); S["ear"].show(1); run = 1; race = 1
            q0 = fast + .15; T_ = 1.7
            if not race:
                for i in range(46): x = -1.28 + .016 * i; F["dot"].append(((x, FY - .12, CZ + .15 * noise(t * 1.2 - (x + 1.28) * 1.3)), .9 * ramp(t, mic + .3, mic + .6), (0, 0, 0)))
                if run: F["cool"] += along([(-.37, FY - .12, CZ), (-.16, FY - .12, CZ)], 4, t, .7, 1.0)
            else:   # the race: a wave crawls over the shell, the current is already there
                q1 = max(q0 + T_, w("fast", "faster") - .55); v = min(.999, (t - q0) / T_) if t < q1 else min(.70, (t - q1) / T_); a = P - P * v * .86; r = .72
                if t > q0:
                    for i in range(9):
                        vv = v - i * .022
                        if vv > 0:
                            if vv < .25: x, z = lerp(-1.28, CX - r, vv / .25), CZ + .10 + .05 * i / 9
                            else: a = P - (vv - .25) / .75 * P * .80; x, z = CX + r * math.cos(a), CZ + .02 + r * .98 * math.sin(a)
                            F["dot"].append(((x, FY - .14, z), 1.7 * (1 - i / 11), (0, 0, 0)))
                    e_ = max(0, (v - .25) * T_)
                    if v > .25: F["cool"] += [((lerp(CX - .56, CX + .04, min(1, max(0, e_ * 5 - i * .10))), FY - .10, CZ), 1.4, (0, 0, 0)) for i in range(6) if e_ * 5 - i * .10 > 0]
                    if v > .42: S["cc"].e.location = (.16 + .03 * math.sin(t * 26), -.03, 0); F["ring"] += [((CX + .32 + .22 * q, FY - .1, CZ), .05 + .10 * q, (0, 0, P / 2 * .0)) for q in [((v - .42) * 3) % 1]]
        # --- three traces: noise, its mirror picture, what is left
        if tr:
            am, tc, no, mu = w("flip", "amplifier") - .3, w("clap", "clap") - .05, w("sum", "nothing") - .75, w("music", "added") - .35; late = t >= sm_; n = 74; dt = 2.0 / n
            if late: [S[k].show(1) for k in ("i1", "i2", "l1", "l2", "sg")]; S["i3"].pop(t, w("sum", "plays") - .5); S["l3"].show(1)
            else: S["i1"].pop(t, flip); S["l1"].show(1); S["i2"].pop(t, am); S["l2"].show(1); 
            hit = lambda s: 1.5 * (math.exp(-((s - tc) / .040) ** 2) - .8 * math.exp(-((s - tc - .09) / .040) ** 2))
            f0 = am + .35
            for i in range(n):
                s = t - (n - 1 - i) * dt; x = -.60 + 1.82 * i / (n - 1); v = noise(s * 1.15); F["dot"].append(((x, Y - .04, R1 + .15 * (v + hit(s))), 1, (0, 0, 0)))
                if late or s > f0: F["cool"].append(((x, Y - .04, R2 - .15 * v), 1, (0, 0, 0)))
                if late: c_ = ramp(s, no - .25, no + .25); k = ramp(t, w("sum", "plays") - .3, w("sum", "plays") + .1); F["green"].append(((x, Y - .04, R3 + .15 * (v * (1 - .95 * c_) + hit(s) + 1.1 * ramp(s, mu, mu + .2) * tune(s))), k, (0, 0, 0)))
            if not late and t > w("flip", "upside") - .1: S["i2"].show(1 + .15 * max(0, math.sin((t - w("flip", "upside")) * 6)))
        vis = S["lis"].e.scale.x > .01; S["smile"].hide_render, S["frown"].hide_render = not (vis and happy), not vis or bool(happy)
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("two", "silence"), w("mic", "first"), w("fast", "wins"), w("sum", "nothing"), w("music", "stays")), (w("bus", "nobody") - .1,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, two, bus, mic, flip, fast, sm_, clap, music, end, fin = (w(k) - .12 for k in "start two bus mic flip fast sum clap music end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.5)), (s0, *mid(0, -8.1)), (s0 + .04, *mid(-.3, -8.6)), (w("start", "pushes"), *mid(-.1, -8.0)), (two, *mid(.2, -7.7)), (w("two", "opposite"), *mid(-.2, -8.1)), (w("two", "still"), *mid(.1, -7.6)), (bus, *mid(.2, -8.0)), (bus + .04, *mid(-.2, -8.4)), (mic, *mid(.1, -8.0)), (mic + .04, *mid(.3, -8.4, 1.98)), (w("mic", "microphone"), g(-.2, -7.6, 2.4), g(-.10, 0, 1.96), 46), (flip, *mid(0, -7.8)),
                (flip + .04, *mid(-.2, -8.5)), (fast, *mid(.2, -7.9)), (fast + .04, *mid(.2, -8.3, 1.98)), (sm_, *mid(-.1, -7.8, 1.98)), (sm_ + .04, *mid(.2, -8.4)), (w("sum", "nothing"), *mid(0, -7.9)), (clap, *mid(.2, -8.1)), (music, *mid(-.1, -7.9)), (end, *mid(.1, -7.7)), (end + .04, *mid(.3, -8.4)), (fin, *mid(.1, -8.2)), (fin + .04, *mid(-.2, -8.5)), (self.end + 2, *mid(.2, -7.8))]
