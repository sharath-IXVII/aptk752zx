"""The whisper that gets loud: battery and speaker on a board, a microphone (skin, coil, magnet) from the side, a pipe with a gate, a transistor whose middle leg opens the way of the big current.
Yellow dots = the big current, blue dots = the tiny one from the microphone. The two traces above the board show the last second of both."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .06
XB, XS, XT = -1.02, .80, -.05              # battery, speaker, transistor
ZT, ZB, ZC, ZS, ZQ = 2.46, 1.36, 1.90, 2.02, 2.10
MX, MZ = -.56, 1.60                        # the microphone on its little stand
POOLS["ring"] = lambda: pool(16, ringm(1, .955, .012, "y", 56), mat("#fff6c0", glow=1.1), False)
POOLS["arc"] = lambda: pool(20, ball(.5, sq=(.05, .05, 1), sub=2), mat("#e6fbff", glow=1))
POOLS["cool"] = lambda: pool(260, ball(.034, sub=2), mat("#59c8ff", glow=1.1))
POOLS["dot"] = lambda: pool(200, ball(.034, sub=2), mat("#ffe14a", glow=1.2))


class Movie(Film):
    USE = ("puff", "dot", "cool", "ring", "arc", "spark"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, copper, steel = (c[k] for k in "dark light brass white orange copper steel".split()); red, blue, yel = mat("#ff6a4d"), mat("#4f9be8"), mat("#5fd08a"); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("bat", (XB, Y - .10, ZC)); q.add(cyl(.17, .50, "z", 32, at=(0, 0, -.06)), dark); q.add(cyl(.172, .18, "z", 32, at=(0, 0, .26)), orange); q.add(cyl(.06, .06, "z", 20, at=(0, 0, .38)), light); q.add(cyl(.10, .05, "z", 20, at=(0, 0, -.33)), light); [q.add(box(*s, 0), white, at=(0, -.178, .26)) for s in ((.12, .012, .03), (.03, .012, .12))]; q.add(box(.12, .012, .03, 0), white, at=(0, -.176, -.20))
        # speaker: a wooden front, a ring, the cone that moves
        q = P_("spk", (XS, Y - .12, ZS)); q.add(box(.74, .14, .74, .04), mat("#7a3f63")); q.add(ringm(.33, .27, .05, "y", 48, at=(0, -.08, 0)), light); [q.add(cyl(.025, .03, "y", 12, at=(a * .31, -.075, b * .31)), brass) for a in (-1, 1) for b in (-1, 1)]; q.add(cyl(.28, .02, "y", 40, at=(0, -.072, 0)), dark)
        S["cone"] = o = Part(q.e, (0, -.10, 0)); o.add(ringm(.26, .20, .03, "y", 40), mat("#3a3f4c")); o.add(ringm(.205, .10, .03, "y", 40, at=(0, .01, 0)), mat("#c9d2dc")); o.add(ball(.11, sub=3), orange)
        # wires: straight (battery - speaker), with the transistor, microphone - speaker, microphone - middle leg
        q = P_("w0"); W(q, red, (XB, 2.28), (XB, ZT), (XS, ZT), (XS, 2.36)); W(q, blue, (XS, 1.68), (XS, ZB), (XB, ZB), (XB, 1.55))
        q = P_("w1"); W(q, red, (XB, 2.28), (XB, ZT), (XS, ZT), (XS, 2.36)); W(q, blue, (XS, 1.68), (XS, 1.56), (XT + .15, 1.56), (XT + .15, 1.74)); W(q, blue, (XT - .15, 1.74), (XT - .15, ZB), (XB, ZB), (XB, 1.55))
        yf = Y - .42; q = P_("wm"); W(q, yel, (MX, 1.24), (XS, 1.24), (XS, 1.68), y=yf); q = P_("wb"); W(q, yel, (MX, 1.24), (XT, 1.24), (XT, 1.74), y=yf + .16)
        # transistor: body with a flat front, three legs
        q = P_("tr", (XT, Y - .20, ZQ)); blk = mat("#59608a"); q.add(cyl(.27, .46, "z", 40, bev=.02), blk); q.add(box(.46, .05, .42, .01, at=(0, -.235, 0)), mat("#6c74a3")); [q.add(box(a, .012, .03, 0), white, at=(0, -.265, z)) for a, z in ((.26, .10), (.16, .03))]; [q.add(rod((s * .15, 0, -.22), (s * .15, 0, -.40), .028, 10), light) for s in (-1, 0, 1)]; S["glow"] = q.add(cyl(.045, .03, "y", 20, at=(0, -.262, -.11)), mat("#ffe14a", glow=1.4)); S["gl0"] = q.add(cyl(.045, .03, "y", 20, at=(0, -.262, -.11)), dark)
        # microphone
        q = P_("mic", (MX, yf, 1.175)); q.add(cyl(.16, .05, "z", 32, at=(0, 0, .025)), dark); q.add(rod((0, 0, .04), (0, 0, .28), .028, 12), light); q.add(cyl(.085, .22, "z", 28, at=(0, 0, .32), bev=.01), mat("#3a3f4c")); q.add(cyl(.10, .035, "z", 28, at=(0, 0, .43)), orange); q.add(ball(.125, (0, 0, .53), sub=3), steel); [q.add(ringm(.130, .115, .014, a, 32, at=(0, 0, .53)), dark) for a in "xyz"]
        # its inside, large, from the side: skin and coil move together, the magnet stands still
        q = P_("inn", (0, Y - .35, 1.95)); [q.add(box(1.30, .30, .06, .01, at=(.12, .10, s * .56)), mat("#3a3f4c")) for s in (-1, 1)]; q.add(box(.06, .30, 1.18, .01, at=(.80, .10, 0)), mat("#3a3f4c")); q.add(box(.44, .20, .24, .02, at=(.55, 0, 0)), red); q.add(box(.30, .20, .24, .02, at=(.20, 0, 0)), blue); [q.add(box(.05, .02, .16, 0), white, at=(x, -.105, 0)) for x in (.20,)]
        q.add(box(1.34, .04, 1.10, .01, at=(.12, .24, 0)), mat("#23405e")); S["skin"] = o = Part(q.e); o.add(box(.035, .30, 1.04, .01, at=(-.42, 0, 0)), mat("#ffd9a0")); S["coil"] = o = Part(q.e); [o.add(ringm(.23, .185, .036, "x", 32, at=(-.14 + .055 * i, 0, 0)), copper) for i in range(7)]; [o.add(rod((-.42, 0, s * .20), (-.15, 0, s * .20), .014, 8), light) for s in (-1, 1)]
        # the pipe with a gate
        q = P_("pipe", (0, Y - .30, 1.85)); q.add(box(2.40, .05, .62, .01, at=(0, .20, 0)), mat("#23405e")); [q.add(box(2.44, .34, .08, .015, at=(0, .02, s * .33)), steel) for s in (-1, 1)]; [q.add(box(.09, .36, .86, .015, at=(s * .13, .02, .03)), brass) for s in ()]; q.add(box(.40, .36, .10, .015, at=(0, .02, .42)), brass)
        S["gate"] = o = Part(q.e); o.add(box(.10, .30, .58, .01), mat("#e4574a")); o.add(rod((0, 0, .28), (0, 0, .80), .030, 10), light); S["knob"] = o = Part(q.e, (0, -.02, .82)); o.add(ringm(.17, .125, .05, "y", 32), orange); [o.add(rod((-.14 * math.cos(a), 0, -.14 * math.sin(a)), (.14 * math.cos(a), 0, .14 * math.sin(a)), .018, 8), orange) for a in (0, P / 3, 2 * P / 3)]
        S["fing"] = o = Part(q.e, (.42, -.10, 1.0)); o.add(rod((.36, 0, .16), (-.20, 0, -.08), .050, 14), mat("#f2b98c")); o.add(ball(.052, (-.20, 0, -.08), sub=2), mat("#f2b98c")); o.add(cyl(.085, .16, "z", 20, at=(.42, 0, .19)), mat("#4f9be8"))
        # the screen above the board: the tiny wave on the left, the big one on the right
        q = P_("scr", (0, Y + .02, 2.94)); q.add(box(2.74, .06, .54, .03), c["wood3"]); q.add(box(2.64, .02, .46, .01, at=(0, -.04, 0)), mat("#1b1f3d")); q.add(box(.03, .02, .46, 0, at=(-.36, -.055, 0)), c["wood3"])
        # radio and phone
        q = P_("radio", (-.48, Y - .40, 1.175)); q.add(box(1.15, .36, .74, .06, at=(0, 0, .40)), mat("#e4574a")); q.add(cyl(.24, .03, "y", 40, at=(-.26, -.185, .40)), dark); [q.add(ringm(r, r - .02, .02, "y", 40, at=(-.26, -.205, .40)), light) for r in (.24, .17, .10)]; q.add(box(.44, .02, .20, .01, at=(.28, -.18, .54)), mat("#ffe9b0", glow=.9)); q.add(box(.02, .02, .18, 0, at=(.34, -.195, .54)), red); [q.add(cyl(.065, .06, "y", 24, at=(x, -.20, .24)), brass) for x in (.16, .40)]; q.add(rod((.45, .05, .76), (.72, .05, 1.42), .014, 8), light)
        q = P_("phone", (.72, Y - .50, 1.74)); q.add(box(.56, .08, 1.08, .05), dark); q.add(box(.49, .02, .94, .02, at=(0, -.04, 0)), mat("#2b6f86", glow=.7)); q.add(box(.18, .02, .025, 0, at=(0, -.05, .49)), light); S["bars"] = [q.add(box(.05, .02, .40, 0), mat("#ffe14a", glow=1.2), at=(-.18 + .09 * i, -.056, 0)) for i in range(5)]
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def level(self, t):
        """what the microphone hears: -1 .. 1"""
        w = self.w; a, b, c = w("same", "up") - .15, w("same", "down") - .15, w("same", "same") - .25; talk = math.sin(TAU * 1.35 * t) * (.72 + .28 * math.sin(TAU * .37 * t))
        if w("same") - .12 <= t < c: return .9 * ramp(t, a, a + .5) - 1.75 * ramp(t, b, b + .6)
        return talk

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1; V = self.level
        s0, mic, weak, tap, tran, same, loud, truth, more, end, fin = (w(k) - .12 for k in "start mic weak tap tran same loud truth more end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin; first = s0 <= t < mic
        for k in "bat spk w0 w1 wm wb tr mic inn pipe scr radio phone".split(): S[k].show(0)
        [S[k].show(1) for k in "cone skin coil gate knob fing".split()]; S["bench"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, tap, w("tran", "transistor") - .4, more, end, fin)]
        inside = w("mic", "skin") - .25; closed = tap <= t < tran + 9 and t < w("tran", "transistor") - .4; S["board"].show(0 if closed or more <= t < end or inside <= t < weak else 1)
        cone = 0; ringing = 0; big = [(XB, FY, 2.30), (XB, FY, ZT), (XS, FY, ZT), (XS, FY, 2.36)]; low = [(XS, FY, 1.68), (XS, FY, 1.56), (XT + .15, FY, 1.56), (XT + .15, FY, 1.72)]; out = [(XT - .15, FY, 1.72), (XT - .15, FY, ZB), (XB, FY, ZB), (XB, FY, 1.55)]; yf = Y - .42
        small = [(MX, yf + .10, 1.24), (XT, yf + .10, 1.24), (XT, yf + .10, 1.70)]
        def whisper(p=(-1.42, Y - .1, 2.10), q=(MX - .08, Y - .5, 1.74)):
            for i in range(5): v = (t * .9 + i / 5) % 1; F["ring"].append((tuple(lerp(a, b, v) for a, b in zip(p, q)), (.05 + .07 * v) * min(1, 6 * (1 - v)), (0, 0, -.9)))
        def trace(x0, x1, z, amp, pl, size, n=26):
            for i in range(n): F[pl].append(((lerp(x0, x1, i / (n - 1)), Y - .30, z + amp * V(t - (n - 1 - i) * .042)), size, (0, 0, 0)))
        def sing(x, y, z, k=1.0):
            for i in range(4): v = (t * 1.1 + i / 4) % 1; F["ring"].append(((x, y - .1 - .5 * v, z), k * (.30 + .75 * v) * min(1, 5 * (1 - v)), (0, 0, 0)))
        # --- everything together
        if tease or same <= t < more:
            [S[k].show(1) for k in ("bat", "spk", "w1", "wb", "tr", "mic")]; v = V(t); m = 1 + .75 * v; whisper(); cone = v; F["dot"] += along(big, 14, t, 1.3, 1.25 * m) + along(low, 14, t, 1.3, 1.25 * m) + along(out, 14, t, 1.3, 1.25 * m); F["cool"] += along(small, 14, t, 1.0, .75 * (1 + .6 * v))
            if same <= t < truth + .3: S["scr"].pop(t, same, truth)
            if same + .35 < t < truth: trace(-1.24, -.48, 2.94, .022, "cool", .75, 20); trace(-.22, 1.24, 2.94, .17, "dot", 1.2, 32)
            if tease or t >= w("same", "hundred") - .2: sing(XS, Y - .2, ZS)
            if truth <= t: k = max(0, math.sin((t - w("truth", "power") + .1) * 5)) if t > w("truth", "power") - .1 else 0; S["bat"].show(1 + .16 * k); q = max(0, math.sin((t - w("truth", "whisper")) * 6)) if t > w("truth", "whisper") else 0; S["mic"].show(1 + .15 * q)
        # --- battery and speaker
        if first or last:
            if last: S["bat"].show(1); S["spk"].show(1); S["w0"].show(1); ck = fin + .6
            else: S["bat"].pop(t, w("start", "battery") - .3); S["spk"].pop(t, w("start", "speaker") - .3); S["w0"].pop(t, w("start", "together") - .2); ck = w("start", "clicks") - .12
            if t > ck:
                k = t - ck; cone = 1.5 * (1 - math.exp(-k * 14) * math.cos(k * 40)); lp_ = big + [(XS, FY, 1.68), (XS, FY, ZB), (XB, FY, ZB), (XB, FY, 1.55)]; F["dot"] += along(big, 14, t, 1.3, 1.25) + along(lp_[4:], 14, t, 1.3, 1.25)
                if k < .6: F["ring"].append(((XS, Y - .4, ZS), .3 + 1.2 * k, (0, 0, 0)))
        # --- the microphone, then its inside
        if mic <= t < weak:
            S["mic"].pop(t, w("mic", "microphone") - .35, inside)
            if t < inside: t > w("mic", "microphone") and whisper()
            else:
                S["inn"].pop(t, inside + .05); x = .07 * math.sin(TAU * 1.5 * t); on = t > inside + .4; x = x if on else 0; S["skin"].e.location = (x, 0, 0); S["coil"].e.location = (x, 0, 0); S["coil"].pop(t, w("mic", "coil") - .25)
                if on:
                    for i in range(6): v = (t * .75 + i / 6) % 1; F["arc"].append(((lerp(-1.45, -.50, v), Y - .35, 1.95), (1, 1, .70 * min(1, 5 * v, 6 * (1 - v)))))
                    F["arc"] = [(p, s, (0, 0, 0)) for p, s in F["arc"]]
                    if t > w("mic", "current") - .25:
                        for i in range(16): F["cool"].append(((.90 + .038 * i, Y - .45, 1.95 + .10 * math.sin(TAU * 1.5 * (t - i * .055))), 1.0, (0, 0, 0)))
        # --- too weak
        if weak <= t < tap: S["mic"].show(1); S["spk"].pop(t, w("weak", "speaker") - .35); S["wm"].pop(t, weak + .1); whisper(); F["cool"] += along([(MX, yf - .05, 1.24), (XS, yf - .05, 1.24), (XS, yf - .05, 1.62)], 22, t, .8, .7); cone = 0
        # --- a tap in a river
        if closed and t >= tap:
            S["pipe"].show(1); a, h, r = w("tap", "tap") - .3, w("tap", "hand") - .3, w("tap", "river") - .5; g = .42 * ramp(t, h + .25, r + .2) + (.12 * math.sin((t - r) * 3.4) if t > r + .4 else 0); S["gate"].e.location = (0, 0, g); S["knob"].e.location = (0, -.02, .82 + g); S["knob"].e.rotation_euler = (0, 9 * g, 0); S["fing"].show(0); S["fing"].pop(t, h); S["fing"].e.location = (.42, -.10, .98 + g)
            for i in range(66):   # waiting water on the left
                u, r_ = (i % 11) / 11, i // 11; F["cool"].append(((-1.14 + u * 1.06 + .012 * math.sin(t * 5 + i), Y - .36, 1.62 + .092 * r_), 1.35, (0, 0, 0)))
            if g > .02:
                rows = max(1, int(g / .085))
                for j in range(min(6, rows + 1)):
                    for i in range(12): v = ((t * 1.3 + i / 12 + j * .037) % 1); k = (t - h - .3) * 1.3; F["cool"].append(((lerp(-.05, 1.16, v), Y - .37, 1.62 + .092 * j), 1.35 * (1 if v < k else 0) * min(1, max(0, g / .085 - j + .2)), (0, 0, 0)))
        # --- the transistor
        if w("tran", "transistor") - .4 <= t < same:
            a, b, m_, o = w("tran", "transistor") - .35, w("tran", "battery") - .3, w("tran", "tiny") - .3, w("tran", "opens") - .1; S["tr"].pop(t, a); S["bat"].pop(t, b); S["w1"].pop(t, b + .2); S["spk"].pop(t, b + .1); S["mic"].pop(t, m_); S["wb"].pop(t, m_ + .15); op = ramp(t, o, o + .5)
            if t > b + .5: sp = 1.3 if op > .5 else 0; F["dot"] += along(big, 14, t if op > .5 else .3, 1.3, 1.25) + along(low, 14, t if op > .5 else .3, 1.3, 1.25)
            if t > m_ + .4: whisper(); F["cool"] += along(small, 14, t, 1.0, .85)
            if op > .5: F["dot"] += along(out, 14, t, 1.3, 1.25); cone = .5
        # --- radio and phone
        if more <= t < end:
            ra, ph = w("more", "radio") - .3, w("more", "phone") - .3; S["radio"].pop(t, ra); S["phone"].pop(t, ph)
            if t > ra + .3: sing(-.74, Y - .6, 1.575, .72)
            for i, o in enumerate(S["bars"]): o.scale = (1, 1, .35 + .65 * abs(math.sin(t * 7 + i * 1.3)))
        S["cone"].e.location.y = -.10 - .055 * cone; k = 1 + .05 * cone; S["cone"].e.scale = tuple(k * v for v in S["cone"].e.scale)
        on = S["tr"].e.scale.x > .01; gl = on and (tease or t > w("tran", "opens") - .1); S["glow"].hide_render, S["gl0"].hide_render = not gl, not on or bool(gl)
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "clicks"), w("tap", "river"), w("tran", "opens"), w("same", "hundred"), w("loud", "hear"), w("more", "phone")), (w("weak", "tiny") - .1,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, mic, weak, tap, tran, same, loud, truth, more, end, fin = (w(k) - .12 for k in "start mic weak tap tran same loud truth more end end2".split()); wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.10, 0, 2.14), 45); mid = lambda x=0, d=-7.9, z=2.02: (g(x, d, 2.45), g(0, 0, z), 46); ins = w("mic", "skin") - .25; tr = w("tran", "transistor") - .4
        return [(-1, *wide(.8)), (s0, *wide(.4)), (s0 + .04, *wide(-.3)), (w("start", "clicks"), g(.6, -7.8, 2.4), g(.20, 0, 2.05), 46), (mic, *wide(.4)), (mic + .04, *wide(.1)), (w("mic", "microphone"), g(-.3, -8.0, 2.3), g(-.35, 0, 1.95), 46), (ins, g(-.3, -7.8, 2.3), g(-.3, 0, 1.95), 46), (ins + .04, *mid(-.2, -8.4, 1.98)), (weak, *mid(.3, -8.0, 1.98)), (weak + .04, *wide(.2)), (tap, *wide(.4)),
                (tap + .04, *mid(.3, -8.8, 2.12)), (tr, *mid(-.2, -8.2, 2.12)), (tr + .04, g(.3, -7.6, 2.4), g(-.02, 0, 2.02), 46), (w("tran", "battery"), *wide(.3)), (w("tran", "tiny"), g(-.2, -7.6, 2.3), g(-.10, 0, 1.92), 46), (same, *wide(.1)), (same + .04, g(-.1, -9.6, 2.6), g(-.10, 0, 2.28), 45), (w("same", "hundred"), g(.3, -9.4, 2.6), g(-.05, 0, 2.28), 45), (loud, g(.6, -9.4, 2.6), g(-.05, 0, 2.28), 45), (w("loud", "last"), g(.9, -8.8, 2.6), g(.06, 0, 2.28), 45), (truth, *wide(.4)), (truth + .04, g(-.3, -8.2, 2.4), g(-.30, 0, 2.05), 46), (more, *wide(.2)),
                (more + .04, *mid(-.2, -8.6)), (end, *mid(.3, -8.3)), (end + .04, *wide(.8)), (fin, *wide(.5)), (fin + .04, *wide(.2)), (self.end + 2, g(.5, -8.2, 2.4), g(0, 0, 2.12), 46)]
