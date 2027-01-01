"""The TV remote: a lamp with a button and a TV with a sensor, an LED with invisible light and a phone that sees it, the sun that disturbs, a rhythm and a filter that lets only this rhythm pass, pauses as zeros and ones, three buttons, the bounce from the ceiling.
Yellow dots = light that we see. Violet dots = light that we don't see."""
from kit import *

Y = -7.5; FY = Y - .30
UX, UZ, SX_ = -.98, 1.82, .10               # the hand unit, the sensor
POOLS["dot"] = lambda: pool(60, ball(.040, sub=2), mat("#ffe14a", glow=1.3))
POOLS["warm"] = lambda: pool(110, ball(.036, sub=2), mat("#c77bff", glow=1.25))
POOLS["bar"] = lambda: pool(16, box(.09, .03, .15, 0), mat("#c77bff", glow=1.0), False)
POOLS["zero"] = lambda: pool(8, ringm(.074, .046, .02, "y", 28), mat("#ffffff", glow=.6), False)
POOLS["onei"] = lambda: pool(8, box(.036, .02, .15, 0), mat("#ffffff", glow=.6), False)
POOLS["ring"] = lambda: pool(4, ringm(.13, .105, .012, "y", 32), mat("#5be07a", glow=1.1), False)
PAT = ((0, 1, 1, 0, 1), (1, 0, 1, 0, 0), (0, 0, 1, 1, 0), (1, 1, 0, 0, 1))
def edges(p):
    """bars of a pattern: list of (start, end) and the bit of the pause after each bar"""
    x = 0; out = []
    for b in list(p) + [None]: out.append((x, x + .09, b)); x += .09 + (.17 if b == 0 else .36)
    return out


class Movie(Film):
    USE = ("puff", "dot", "warm", "bar", "zero", "onei", "ring"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, steel = (c[k] for k in "dark light brass white orange steel".split()); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); red = mat("#ff6a4d")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        def unit(k): q = P_(k, (UX, Y - .26, UZ)); q.add(box(.36, .16, .26, .03), mat("#59608a")); o = S[k + "b"] = Part(q.e, (-.05, -.09, 0)); o.add(cyl(.060, .05, "y", 28), red); return q
        q = unit("u1"); q.add(cyl(.05, .06, "x", 20, at=(.20, 0, 0)), steel); S["b0"], S["b1"] = q.add(ball(.085, (.29, 0, 0), sub=3), mat("#8c99a6")), q.add(ball(.085, (.29, 0, 0), sub=3), mat("#ffe680", glow=1.6))
        q = unit("u2"); q.add(cyl(.062, .03, "x", 24, at=(.19, 0, 0)), steel); q.add(cyl(.050, .10, "x", 24, at=(.24, 0, 0)), mat("#7f6aa8")); q.add(ball(.050, (.29, 0, 0), sub=3), mat("#7f6aa8"))
        q = P_("rem", (-.92, Y - .30, UZ)); q.add(box(.62, .14, .19, .04), dark); [q.add(cyl(.026, .03, "y", 16, at=(-.22 + .085 * i, -.075, z)), m) for i, m in enumerate((red, white, white, mat("#4fd06a"), mat("#4f9be8"))) for z in (-.04, .04)]; q.add(ball(.040, (.31, 0, 0), sub=3), mat("#7f6aa8"))
        q = P_("tv", (.76, Y - .12, 1.98)); q.add(box(1.02, .12, .70, .03), dark); q.add(box(.90, .02, .58, .01, at=(0, -.06, 0)), mat("#2b3340")); q.add(box(.10, .08, .16, 0, at=(0, .02, -.42)), dark); q.add(box(.50, .22, .05, .01, at=(0, -.02, -.51)), dark)
        for k, sky, hill in (("s1", "#8fd3ff", "#5bb04a"), ("s2", "#ffb36b", "#8a4fb0")): o = S[k] = Part(q.e); o.add(box(.88, .02, .56, 0, at=(0, -.075, 0)), mat(sky, glow=.9)); o.add(ball(.28, (.16, -.07, -.28), (1.0, .05, .62), sub=3), mat(hill, glow=.6)); o.add(ball(.085, (-.26, -.085, .13), (1, .2, 1), sub=3), mat("#ffe14a", glow=1.2)); o.add(box(.90, .03, .07, 0, at=(0, -.07, -.32)), dark)
        S["vol"] = []
        for i in range(5): o = Part(q.e, (-.30 + .09 * i, -.10, -.20)); o.add(box(.055, .02, .06 + .035 * i, 0, at=(0, 0, .0175 * i)), white); S["vol"].append(o)
        q = P_("sens", (SX_ + .06, Y - .24, UZ)); q.add(box(.13, .14, .20, .02), mat("#3a4048")); q.add(ball(.062, (-.06, -.01, 0), sub=3), mat("#5a2f4a"))
        q = P_("fil", (SX_ - .10, Y - .26, UZ)); [q.add(box(.035, .16, .035, 0, at=(0, 0, -.12 + .06 * i)), mat("#4fd06a", glow=.3)) for i in range(5)]
        q = P_("sun", (-.38, Y - .26, 2.42)); q.add(ball(.115, sub=3), mat("#ffd23f", glow=1.5)); [q.add(box(.06, .02, .022, 0), mat("#ffd23f", glow=1.4), at=(.175 * math.cos(a), 0, .175 * math.sin(a)), rot=(0, -a, 0)) for a in [TAU * i / 10 for i in range(10)]]
        q = P_("eye", (-.28, Y - .28, 2.36)); q.add(ball(.13, (0, 0, 0), (1.25, .35, .70), sub=3), white); q.add(ball(.065, (-.01, -.04, 0), (1, .4, 1), sub=3), mat("#3f7f9c")); q.add(ball(.032, (-.01, -.06, 0), (1, .4, 1), sub=2), dark); [q.add(box(.40, .03, .024, 0), red, at=(0, -.10, 0), rot=(0, a, 0)) for a in (.7, -.7)]
        q = P_("cam", (-.28, Y - .30, 2.28)); q.add(box(.56, .06, .44, .03), dark); q.add(box(.48, .02, .36, 0, at=(0, -.03, 0)), mat("#8fb6c9", glow=.5)); q.add(box(.20, .02, .12, .01, at=(-.12, -.045, 0)), mat("#59608a")); q.add(ball(.10, (.06, -.045, 0), (1, .15, 1), sub=3), mat("#e6c2ff", glow=1.5)); q.add(ball(.05, (.06, -.065, 0), (1, .15, 1), sub=3), white)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1
        s0, ir, sun, bl, code, num, wall, end, fin = (w(k) - .12 for k in "start ir sun blink code num wall end end2".split()); tease = t < s0 or wall <= t < fin; last = t >= fin
        for k in "u1 u2 rem tv s1 s2 sens fil sun eye cam".split(): S[k].show(0)
        [S[k].show(1) for k in ("u1b", "u2b")]; [v.show(0) for v in S["vol"]]; S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, wall, fin)]
        x0, x1 = -.66, SX_ - .02; on = 0; lit = 0; press = 0; scr = None; rot = 0
        def beam(pool_, a, b, gate, n=14, sp=1.1, sc=1.0):
            """dots that fly from a to b; gate(s) = how bright the source was at the moment s"""
            d = math.dist(a, b); T = d / sp
            for i in range(n):
                v = (t * sp / d + i / n) % 1; g = gate(t - v * T)
                if g > .05: F[pool_].append(((lerp(a[0], b[0], v), FY, lerp(a[1], b[1], v)), g * sc, (0, 0, 0)))
        if tease:
            S["rem"].show(1); S["tv"].show(1); S["sens"].show(1); wl = wall <= t < end; a = ramp(t, w("wall", "ceiling") - .7, w("wall", "ceiling")) if wl else 1 if t >= end else 0; rot = 1.02 * a; S["rem"].e.rotation_euler = (0, -rot, 0); S["rem"].e.location.z = UZ - .12 * a
            z0 = UZ - .12 * a; tip = (-.92 + .36 * math.cos(rot), z0 + .36 * math.sin(rot)); top = (tip[0] + (2.58 - tip[1]) / math.tan(rot), 2.58) if rot > .96 else None
            p0 = w("come", "remote") - .1 if t < s0 else w("wall", "point") - .1 if wl else end - 9; go = lambda s: 1 if s > p0 and math.sin(s * 16) > -.1 else 0
            if a <= 0: beam("warm", tip, (SX_, UZ), go)
            elif top: beam("warm", tip, top, go, 9); beam("warm", top, (SX_, UZ), lambda s: go(s - .5), 9)
            k = (t - p0 - .5) / 1.3; scr = (None if k < 0 and t < s0 else "s1" if k < 0 or int(k) % 2 == 0 else "s2")
            if wl and t < w("wall", "works") - .2: scr = "s1"
            elif wl: scr = "s2"
        elif last:
            S["u1"].show(1); press = .5 + .5 * math.sin(t * 7); lit = press > .3
            if lit: beam("dot", (x0 + .02, UZ), (.2, UZ), lambda s: 1 if math.sin(s * 7) > -.4 else 0, 9)
        else:
            S["tv"].pop(t, w("start", "tv") - .3) if t < ir else S["tv"].show(1); S["sens"].pop(t, w("start", "sensor") - .3) if t < ir else S["sens"].show(1)
            led = w("ir", "led") - .3
            if t < led: S["u1"].pop(t, w("start", "lamp") - .3); S["u1"].show(S["u1"].e.scale.x)
            else: S["u2"].pop(t, led)
            if t < led:
                pr = w("start", "press") - .1; fl = t >= ir; g = (lambda s: 1 if s > w("ir", "flashing") - .2 and math.sin(s * 11) > 0 else 0) if fl else (lambda s: 1 if pr < s < pr + 1.5 else 0); lit = press = g(t); beam("dot", (x0 + .02, UZ), (x1, UZ), g, 12); scr = "s1" if t > w("start", "turns") - .05 else None
            elif t < sun:
                g = lambda s: 1 if s > led + .4 else 0; press = g(t); beam("warm", (x0, UZ), (x1, UZ), g); ca = w("ir", "cameras") - .3; S["eye"].pop(t, w("ir", "eyes") - .3, ca - .05); S["eye"].e.scale = tuple(1.5 * v for v in S["eye"].e.scale); S["cam"].pop(t, ca); scr = "s1"
            elif t < code:
                f0 = w("blink", "rhythm") - .5; S["sun"].pop(t, w("sun", "sun") - .3); S["fil"].pop(t, f0); sd = w("sun", "same") - .2; sg = lambda s: 1 if s > sd else 0; ok = t > w("blink", "ignores") - .2; b = w("blink", "blink") - .1
                for j in range(3): beam("warm", (-.30 + .05 * j, 2.34 - .02 * j), (SX_ - (.13 if t > f0 + .2 else .02), UZ + .09 - .05 * j), sg, 7, .9, .85)
                beam("warm", (x0, UZ), (x1, UZ), lambda s: (.35 + .95 * max(0, math.sin(s * 22))) if s > b else 0, 18); press = t > b; scr = "s1" if ok or t < w("sun", "confused") - .2 else ("s1", "s2", None)[int(t * 5) % 3]
                if ok: F["ring"] += [((SX_ + .01, FY - .06, UZ), 1 + .8 * v, (0, 0, 0)) for v in [(t * 1.5) % 1]]
            else:
                S["fil"].show(1); i3 = [w("num", x) - .15 for x in ("louder", "next", "off")]; k = 0 if t < i3[0] else 1 if t < i3[1] else 2 if t < i3[2] else 3; E = edges(PAT[k]); Wd = E[-1][1]; st = (code + .3) if k == 0 else i3[k - 1]; sp = Wd / 2.2 if k == 0 else Wd / .55
                x_ = -Wd / 2; zt = 1.40; pz, po = w("code", "zero") - .15, w("code", "one") - .15
                for (a, b_, bit) in E:
                    F["bar"].append(((x_ + a + .045, FY - .05, zt), 1 if (t - st) * sp > a else 0, (0, 0, 0)))
                    if bit is not None: m = x_ + b_ + (.085 if bit == 0 else .18); show = (t > pz if bit == 0 else t > po) if k == 0 else (t - st) * sp > b_; pu = 1 + .25 * max(0, math.sin((t - (pz if bit == 0 else po)) * 6)) * (k == 0 and 0 < t - (pz if bit == 0 else po) < 1.1); F["zero" if bit == 0 else "onei"].append(((m, FY - .05, zt), pu * show, (0, 0, 0)))
                def g(s):
                    u = (s - st) * (Wd / 1.6); u = u % (Wd + .25) if k == 0 else u
                    return 1 if s > st and any(a <= u <= b_ for a, b_, _ in E) else 0
                beam("warm", (x0, UZ), (x1, UZ), g, 26, 1.0, .95); press = g(t) if k == 0 else t - st < .35; scr = "s1" if t < i3[1] + .2 else "s2" if t < i3[2] + .3 else None
                if i3[0] + .1 < t < i3[1]: [v.pop(t, i3[0] + .1 + .1 * i) for i, v in enumerate(S["vol"])]
        if scr and S["tv"].e.scale.x > .01: S[scr].show(1)
        for k in ("u1", "u2"): S[k + "b"].e.location.y = -.09 + .025 * min(1, max(0, press))
        vis = S["u1"].e.scale.x > .01; S["b1"].hide_render, S["b0"].hide_render = not (vis and lit), not vis or bool(lit)
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "turns"), w("ir", "cameras"), w("blink", "ignores"), w("num", "louder"), w("wall", "works")), (w("ir", "annoying") - .1, w("sun", "confused") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, ir, sun, bl, code, num, wall, end, fin = (w(k) - .12 for k in "start ir sun blink code num wall end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.1)), (s0 + .04, *mid(-.3, -8.6)), (w("start", "press"), *mid(.1, -7.9)), (ir, *mid(.2, -8.2)), (w("ir", "led"), *mid(-.1, -7.9)), (w("ir", "cameras"), *mid(.1, -7.7)), (sun, *mid(.2, -8.1)), (w("sun", "confused"), *mid(-.1, -7.7)), (bl, *mid(.1, -8.1)), (w("blink", "rhythm"), *mid(0, -7.6)), (code, *mid(.2, -8.0)), (w("code", "zero"), *mid(0, -7.6)), (num, *mid(.2, -8.1)),
                (w("num", "off"), *mid(0, -7.8)), (wall, *mid(.1, -8.1)), (wall + .04, *mid(-.2, -8.5)), (end, *mid(.2, -7.9)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.5)), (self.end + 2, *mid(.2, -7.8))]
