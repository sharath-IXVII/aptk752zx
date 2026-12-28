"""The lamp that thinks: battery and lamp on a board, a switch, a street of lamps, a light sensor, a transistor, day and night, then an ear, a fridge, a phone and a computer.
The circuit is a real one: resistor from plus to the base, light sensor from the base to minus, lamp from plus to the collector."""
from kit import *

Y = -7.5; F_ = Y - .12                     # the board's front; the streams of dots run a little before it
XB, XL, XM = -1.02, .92, .02               # battery, lamp and transistor, the middle branch
ZT, ZB, ZG, ZL = 2.44, 1.36, 1.78, 2.52    # upper wire, lower wire, middle of the gap, foot of the lamp
ROW = [(12.6 + 2.3 * i, -4.3) for i in range(14)]
POOLS["ray"] = lambda: pool(24, ball(.5, sq=(.035, .035, 1), sub=2), mat("#ffe67a", glow=1.15))


class Movie(Film):
    USE = ("puff", "dot", "cool", "ray", "warm"); SUN = .40
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, wood2, white, orange = (c[k] for k in "iron dark steel light brass wood2 white orange".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); on, off = mat("#ffe98c", glow=1.4), mat("#c3cedb"); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        W = lambda q, m, *p: q.add(tube([Vector((x, Y - .05, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#34306a")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("bat", (XB, Y - .10, (ZT + ZB) / 2)); q.add(cyl(.17, .50, "z", 32, at=(0, 0, -.06)), dark); q.add(cyl(.172, .18, "z", 32, at=(0, 0, .26)), orange); q.add(cyl(.06, .06, "z", 20, at=(0, 0, .38)), light); q.add(cyl(.10, .03, "z", 20, at=(0, 0, -.33)), light); [q.add(box(*s, 0), white, at=(0, -.178, .26)) for s in ((.12, .012, .03), (.03, .012, .12))]; q.add(box(.12, .012, .03, 0), white, at=(0, -.176, -.20))
        # the lamp, a small street lantern
        def lantern(q, k=1.0):
            q.add(cyl(.10 * k, .12 * k, "z", 24, at=(0, 0, .03 * k)), brass); q.add(lathe([(.10 * k, .08 * k), (.17 * k, .12 * k), (.17 * k, .15 * k)], "z", 6), iron, smooth=False); g = [(.15 * k, .15 * k), (.22 * k, .52 * k)]; a = q.add(lathe([(0, .15 * k), *g, (0, .52 * k)], "z", 6), on); b = q.add(lathe([(0, .15 * k), *g, (0, .52 * k)], "z", 6), off)
            q.add(lathe([(.27 * k, .52 * k), (.27 * k, .55 * k), (.06 * k, .70 * k), (.05 * k, .76 * k), (0, .78 * k)], "z", 6), iron); [q.add(rod((.152 * k * math.cos(e), .152 * k * math.sin(e), .15 * k), (.222 * k * math.cos(e), .222 * k * math.sin(e), .52 * k), .012 * k, 6), iron) for e in [TAU * i / 6 for i in range(6)]]; return a, b
        q = P_("lamp", (XL, Y - .10, ZL)); S["on"], S["off"] = lantern(q, 1.15); q = P_("rays", (XL, Y - .12, ZL + .40)); [q.add(box(.20 if i % 2 else .13, .02, .034, 0), mat("#ffd93a", glow=1.25), at=(.50 * math.cos(a), 0, .50 * math.sin(a)), rot=(0, -a, 0)) for i in range(12) for a in [TAU * i / 12 + .26]]
        # wires: outer loop (with a gap in the right branch), the piece that closes the gap, the middle branch
        q = P_("wA"); W(q, red, (XB, 2.28), (XB, ZT), (XL - .02, ZT), (XL - .02, ZL - .02)); W(q, blue, (XL + .10, ZL), (XL + .10, 2.30), (XL, 2.30), (XL, ZG + .24)); W(q, blue, (XL, ZG - .24), (XL, ZB), (XB, ZB), (XB, 1.55)); q = P_("wG"); W(q, blue, (XL, ZG + .26), (XL, ZG - .26))
        q = P_("wR"); W(q, red, (XM, ZT), (XM, ZG)); q.add(cyl(.085, .30, "z", 24, at=(XM, Y - .06, 2.12)), mat("#e8c48c")); [q.add(cyl(.088, .028, "z", 24, at=(XM, Y - .06, 2.02 + .06 * i)), mat(k)) for i, k in enumerate(("#d9a520", "#e8641f", "#2c2c35", "#8a4a22"))]; q.add(ball(.045, (XM, Y - .05, ZG), sub=2), white)
        q = P_("wB"); W(q, mat("#5fd08a"), (XM, ZG), (XL - .20, ZG)); q = P_("wE"); W(q, blue, (XM, ZG), (XM, ZB)); q.add(ball(.045, (XM, Y - .05, ZB), sub=2), white); q.add(ball(.045, (XM, Y - .05, ZT), sub=2), white)
        # what comes into the gap: a switch, the light sensor, the transistor; later an ear (microphone)
        q = P_("sw", (XL, Y - .08, ZG)); q.add(box(.24, .07, .62, .015), wood2); [q.add(cyl(.045, .10, "y", 18, at=(0, -.06, z)), brass) for z in (-.22, .22)]; S["lev"] = empty("lev", q.e, (0, -.10, -.22)); q.add(box(.06, .03, .48, .01), light, at=(0, 0, .22), parent=S["lev"]); q.add(ball(.065, (0, -.02, .48), sub=2), mat("#ff5a43"), parent=S["lev"], smooth=True)
        q = P_("eye", (XL, Y - .13, ZG)); q.add(cyl(.20, .07, "y", 40), mat("#f2efe6")); q.add(cyl(.175, .02, "y", 40, at=(0, -.04, 0)), mat("#ff9d4a")); b = bmesh.new(); z = [(-.11 + .044 * i, .105 if i % 2 else -.105) for i in range(6)]; [rod((x0, -.052, z0), (x1, -.052, z1), .014, 8, bm=b) for (x0, z0), (x1, z1) in zip(z, z[1:])]; q.add(b, mat("#7a2f1d")); [q.add(rod((0, .05, s * .17), (0, .05, s * .27), .022, 8), light) for s in (-1, 1)]
        q = P_("cup", (XL, Y - .30, ZG)); q.add(cyl(.25, .20, "y", 40, bev=.03), mat("#2a2740")); q.add(cyl(.05, .10, "y", 20, at=(0, -.14, 0)), orange)
        q = P_("tr", (XL, Y - .13, ZG)); blk = mat("#59608a"); q.add(box(.40, .20, .40, .05), blk); q.add(box(.20, .012, .03, 0), white, at=(0, -.106, .07)); q.add(box(.13, .012, .03, 0), white, at=(0, -.106, .01)); [q.add(rod(a, b, .026, 10), light) for a, b in (((0, .05, .15), (0, .05, .27)), ((0, .05, -.15), (0, .05, -.27)), ((-.15, .05, 0), (-.27, .05, 0)))]
        q = P_("ear", (XM, Y - .15, 1.57)); q.add(cyl(.17, .14, "y", 36), steel); q.add(cyl(.15, .02, "y", 36, at=(0, -.075, 0)), dark); [q.add(cyl(.018, .012, "y", 10, at=(.085 * math.cos(a) * r, -.088, .085 * math.sin(a) * r)), light) for r in (0, 1) for a in ([0] if not r else [TAU * i / 6 for i in range(6)])]; S["ring"] = []
        for i in range(3): q = Part(None); S["ring"].append(q); q.add(ringm(.40, .365, .012, "y", 48), mat("#ffe14a", glow=1.2))
        # the street
        S["row"] = []
        for x, y in ROW: q = Part(None, (x, y, 0)); q.add(rod((0, 0, 0), (0, 0, 2.5), .055, 12), dark); q.add(cyl(.13, .22, "z", 16, at=(0, 0, .11)), dark); e = Part(None, (x, y, 2.48)); S["row"].append(lantern(e, 1.25))
        # fridge, phone, computer
        q = P_("fridge", (-.10, Y - .35, 1.175)); fr = mat("#6fc7c2"); q.add(box(.84, .60, 1.62, .06, at=(0, .05, .81)), fr); q.add(box(.80, .05, .98, .04, at=(0, -.27, .53)), mat("#8fdad4")); q.add(box(.80, .05, .48, .04, at=(0, -.27, 1.32)), mat("#8fdad4")); [q.add(cyl(.025, h, "z", 12, at=(-.30, -.33, z)), light) for h, z in ((.40, .72), (.22, 1.30))]; q.add(cyl(.075, .03, "y", 24, at=(.22, -.30, 1.36)), dark); q.add(box(.10, .02, .025, 0), mat("#59e0ff", glow=1.3), at=(.22, -.32, 1.36))
        scr = mat("#141833"); a, b = mat("#ffe14a", glow=1.2), mat("#2f5f8a", glow=.8); S["cell"] = []
        def grid(q, nx, nz, d, x0, z0, y): [S["cell"].append([q.add(box(d * .76, .012, d * .76, .004), m, at=(x0 + d * i, y, z0 + d * j)) for m in (a, b)]) for i in range(nx) for j in range(nz)]
        q = P_("phone", (-.86, Y - .55, 1.80)); q.add(box(.62, .08, 1.16, .05), dark); q.add(box(.55, .02, 1.04, .02, at=(0, -.04, 0)), scr); grid(q, 5, 9, .105, -.21, -.42, -.056)
        q = P_("comp", (.42, Y - .35, 1.175)); q.add(box(1.50, .08, 1.0, .03, at=(0, .10, .86)), dark); q.add(box(1.40, .02, .90, .01, at=(0, .055, .86)), scr); q.add(box(.16, .08, .34, .01, at=(0, .12, .22)), steel); q.add(box(.60, .34, .04, .01, at=(0, .08, .03)), steel); q.add(box(1.20, .30, .05, .02, at=(0, -.30, .03)), white); grid(q, 12, 7, .112, -.616, .524, .042)
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self):
        w = self.w; hold = lambda *k: k; N = w("night", "sun"); K = [(0, .3), (w("come", "thinks") - .5, -1), (w("start") - .12, -1), (w("start") - .11, 1), (w("tran") - .05, 1), (N - .1, 1), (w("night", "eye") - .2, -1), (w("ear") - .1, -1), (w("ear", "heat") - .4, -1), (w("ear", "fridge") - .1, 0), (w("end") - .12, 0), (w("end") - .11, -1), (w("end2") - .12, -1), (w("end2") - .11, 0), (1e9, 0)]; self.K_ = K

    def act(self, t):
        S, w, F = self.S, self.w, self.F; K = self.K_; i = max(j for j in range(len(K)) if K[j][0] <= t) if t > 0 else 0; a, b = K[i], K[min(i + 1, len(K) - 1)]; self.day = (lerp(a[1], b[1], ease((t - a[0]) / max(.02, b[0] - a[0]))) if b[1] != a[1] else a[1])
        [setattr(n.inputs["Strength"], "default_value", lerp(1.15, .30, max(0, self.day))) for n in mat("#ffd66b", glow=1.15).node_tree.nodes if n.type == "EMISSION"]   # by day the windows do not glow
        s0, ask, city, eye, weak, tran, day, night, ear, comp, end, fin = w("start") - .12, w("ask"), w("city") - .1, w("eye") - .1, w("weak"), w("tran") - .05, w("day"), w("night"), w("ear") - .1, w("comp") - .1, w("end") - .12, w("end2") - .12
        tease, street = t < s0, city <= t < eye; full = tease or end <= t < fin; shop = w("ear", "heat") - .25 <= t < end   # shop: the board makes room for the fridge and the computer
        sw0, press, eve, e0, cov, tr0, tiny, big, on_ = w("ask", "switch") - .35, w("ask", "press"), w("ask", "evening"), w("eye", "eye") - .3, w("eye", "dark") - .3, w("tran", "transistor") - .35, w("tran", "tiny"), w("tran", "big") - .1, w("night", "turns") - .1
        S["bench"].show(0 if street else 1); S["board"].show(0 if street else 1 - ramp(t, w("ear", "heat") - .3, w("ear", "heat")) if ear < t < comp else 0 if shop else 1); vis = lambda k, a, b=1e9: S[k].show(1) if full else S[k].show(0) if street or shop else S[k].pop(t, a, b)
        self.puff((0, Y - .6, 2.0), s0, 1.9, 18); self.puff((0, Y - .6, 2.0), fin, 1.9, 18)
        if t < fin - .001: vis("bat", w("start", "battery") - .3); vis("lamp", w("start", "lamp") - .3); vis("wA", w("start", "join") - .2)
        else: S["bat"].show(1); S["lamp"].show(1); S["wA"].show(1)
        vis("wG", w("start", "join") - .1, sw0 + .1) if not full else S["wG"].show(0); S["wG"].show(1) if t >= fin else None
        gone = lambda k: S[k].show(0) if full or t >= fin else None
        vis("sw", sw0, e0); gone("sw"); press_ = ramp(t, press - .1, press + .1) * (1 - ramp(t, eve - .1, eve + .1)); S["lev"].rotation_euler.x = 1.0 * press_   # press in the morning: it opens, in the evening: it closes
        k = ramp(t, tr0 - .55, tr0 - .05) if not full else 1; vis("eye", e0, ear + .15) if not full else S["eye"].show(1); S["eye"].e.location = (lerp(XL, XM, k), Y - .13 - .25 * math.sin(P * k), lerp(ZG, 1.57, k)); t >= fin and S["eye"].show(0)
        vis("cup", cov, weak + .1); gone("cup"); S["cup"].e.location.y = Y - .30 - .7 * (1 - ramp(t, cov, cov + .3)) - .7 * ramp(t, weak - .1, weak + .2)
        vis("tr", tr0); [vis(k_, tr0 + .15 * (i + 1)) for i, k_ in enumerate(("wR", "wE", "wB"))]
        if t >= fin: [S[k_].show(0) for k_ in ("tr", "wR", "wE", "wB")]
        # light: on by the wire, by the switch, by the transistor
        clp = w("ear", "clap") - .05; lit = (t > w("come", "thinks") - .1 if tease else 1 if end <= t else w("start", "lights") - .1 < t < sw0 or sw0 + .1 < t < city and press_ < .4 or big < t < day + .5 or on_ < t < ear + .15 or clp < t < clp + .28 or clp + .32 < t < clp + .75)
        S["on"].hide_render, S["off"].hide_render = not (lit and not street and not shop), bool(lit) or street or shop; S["rays"].show((.92 + .08 * math.sin(t * 9)) if lit and not street and not shop else 0)
        # streams (plus -> lamp -> minus); y is just before the board
        p = lambda *q: [(x, F_ - .08, z) for x, z in q]; loop = p((XB, 2.30), (XB, ZT), (XL - .02, ZT), (XL - .02, ZL + .05), (XL + .10, ZL), (XL + .10, 2.30), (XL, 2.30), (XL, ZB), (XB, ZB), (XB, 1.52)); easy = t < tran + .02 or t >= fin
        if lit and not street and not shop: F["dot"] += along(loop, 34, t, 1.5, 1.25)
        up, near = p((XB, 2.30), (XB, ZT), (XM, ZT), (XM, ZG)), p((XB, ZB), (XB, 1.52))
        if (tiny - .1 < t < day + .5 or w("night", "lets") + .4 < t < ear + .1 or tease and lit or end <= t < fin) and not street: F["cool"] += along(up + p((XL - .10, ZG), (XL, ZG - .25), (XL, ZB)) + near, 26, t, 1.0, 1.05)
        if day + .5 <= t < w("night", "lets") or tease and not lit: F["cool"] += along(up + p((XM, ZB)) + near, 20, t, 1.0, 1.05)
        if w("eye", "passes") - .3 < t < cov + .15 or weak + .2 < t < tr0 - .5: F["cool"] += along(loop, 14, t, .8, .95)
        # sun rays falling on the eye
        ex, ez = S["eye"].e.location.x, S["eye"].e.location.z; sun = 1 if w("eye", "feels") - .2 < t < cov + .1 or weak + .2 < t < tr0 - .6 or day - .1 < t < w("night", "sun") + .6 else 0
        if sun: F["ray"] += [((ex + .75 * (1 - u) + .11 * (i % 3 - 1), Y - .45 - .4 * (1 - u), ez + 1.0 * (1 - u) + .10 * (i % 2)), (1, 1, .20 * math.sin(P * u) ** .5 + .001), (0, .64, 0)) for i in range(9) for u in [(t * 1.3 + i / 9) % 1]]
        # the ear and the clap
        S["ear"].pop(t, w("ear", "ear") - .3, w("ear", "heat") - .3) if ear < t < shop + 1e9 and not shop and t < end else S["ear"].show(0)
        for i, q in enumerate(S["ring"]): u = (t - clp) / .5 - .28 * (i % 3); q.show((.3 + 1.0 * u) if 0 < u < 1 and t < clp + 1.1 else 0); q.e.location = (XM - 1.15 + 1.0 * u, Y - .6, 1.57)
        # the street of lamps: on even in the day
        for a_, b_ in S["row"]: a_.hide_render, b_.hide_render = False, True
        # fridge, phone, computer
        S["fridge"].pop(t, w("ear", "heat") - .1, comp) if t < end else S["fridge"].show(0); S["phone"].pop(t, w("comp", "phone") - .4) if t < end else S["phone"].show(0); S["comp"].pop(t, w("comp", "billions") - .3) if t < end else S["comp"].show(0)
        if w("ear", "cold") - .4 < t < comp: F["cool"] += [((-.10 + .55 * math.cos(i * 2.4) * (.6 + .5 * u), Y - .80, 1.35 + .16 * (i % 9) - .25 * u), .9 * math.sin(P * u), (0, 0, 0)) for i in range(26) for u in [(t * .7 + i * .618) % 1]]
        show = comp <= t < end
        for i, (a_, b_) in enumerate(S["cell"]): k = (math.sin(i * 12.9898 + int(t * 6 + i * .37) * 78.233) * 43758.5453) % 1 > .5; v = show and t > (w("comp", "phone") - .3 if i < 45 else w("comp", "billions") - .25); a_.hide_render = not (v and k); b_.hide_render = not (v and not k)
        # the robot: at the bench, running along the street
        m = S["man"].e
        if street: u = t - city; m.location = (14.4 + 2.2 * u, -5.4, .06 * abs(math.sin(t * 11))); m.rotation_euler.z = .06 * math.sin(t * 11); S["man"].o[-1].hide_render = True
        else: m.location = S["mpos"]; m.rotation_euler.z = -.75; S["man"].o[-1].hide_render = False
        self.moods(t, (.6, w("start", "lights"), on_, w("is", "electronics")), (w("ask", "burns"), w("weak", "weak") - .2))
        if street: [setattr(o, "rotation_euler", (0, -.5 + .9 * math.sin(t * 11 + P * i), 0)) for i, o in enumerate(S["arms"])]

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, city, eye, ear, comp, end, fin = w("start") - .12, w("city") - .1, w("eye") - .1, w("ear") - .1, w("comp") - .1, w("end") - .12, w("end2") - .12; wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.10, 0, 2.16), 45); right = lambda x=.9: (g(x, -7.4, 2.5), g(.36, 0, 2.18), 46)
        return [(-1, *wide(.9)), (s0, *wide(.3)), (s0 + .04, *wide(-.3)), (w("start", "lights") + .3, *wide(.2)), (w("ask", "switch"), *right()), (city, *right(.5)), (city + .04, (9.4, -8.8, 1.9), (17.6, -4.4, 1.95), 40), (eye, (12.0, -8.8, 2.0), (20.6, -4.4, 1.95), 40),
                (eye + .04, *right(.9)), (w("eye", "feels"), g(.95, -6.0, 2.4), g(.62, 0, 2.05), 47), (w("eye", "nothing") + .3, g(.6, -6.2, 2.3), g(.58, 0, 2.08), 47), (w("weak", "weak"), *wide(.4)), (w("tran", "transistor"), *right(.7)), (w("tran", "tiny"), g(.4, -6.6, 2.3), g(.44, 0, 2.08), 47), (w("tran", "big") + .2, *wide(.6)), (w("day") + .1, *wide(.3)), (w("day", "tiny"), g(-.1, -7.0, 2.3), g(.05, 0, 2.02), 47), (w("night"), *wide(-.1)),
                (w("night", "lets"), g(.3, -7.0, 2.3), g(.15, 0, 2.06), 47), (w("night", "turns"), *wide(.4)), (w("is", "work"), *wide(.8)), (ear, *wide(1.0)), (ear + .04, g(.2, -7.6, 2.3), g(.05, 0, 2.10), 47), (w("ear", "clap") + .5, *wide(.2)), (w("ear", "fridge"), g(.5, -8.2, 2.3), g(-.10, 0, 2.08), 46), (comp, g(.2, -8.0, 2.3), g(-.10, 0, 2.05), 46), (comp + .04, g(-.3, -8.8, 2.5), g(-.02, 0, 2.10), 46), (end, g(.5, -8.0, 2.4), g(-.02, 0, 2.05), 46), (end + .04, *wide(.7)), (fin, *wide(.4)), (fin + .04, *wide(.2)), (self.end + 2, g(.5, -8.0, 2.4), g(-.05, 0, 2.18), 46)]
