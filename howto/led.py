"""Light without a hot wire: battery and lamp on a board, ten parts of which nine are heat, two crystals with electrons and holes, flashes at the border, the finished LED, three falls of different height (red, green, blue), blue with a yellow cap = white, the lamp of a room.
Blue dots are electrons, dark rings holes, little snakes light."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .06
XB, XL = -1.02, .92                        # battery, lamp
ZT, ZB, ZC, ZL = 2.44, 1.36, 1.90, 2.52
BX, BZ = .98, 2.12                         # a crystal is this long; its middle
COL = dict(red=("#ff4b3e", "#d99a94"), green=("#46e06a", "#9ccfa8"), blue=("#4a8dff", "#9db6dc"), white=("#fffbe2", "#dfe3e6"))
FALL = (("red", -.84, .34), ("green", 0, .64), ("blue", .84, .98))   # colour, place, how deep the electron falls
Z0 = 1.34                                  # the lower step
def snake(m): return lambda: pool(40, tube([Vector((-.13 + .26 * i / 16, 0, .036 * math.sin(TAU * 2 * i / 16))) for i in range(17)], .016, 6), mat(m, glow=1.3), False)
for k, (a, _) in COL.items(): POOLS["l" + k[0]] = snake(a)
POOLS["hole"] = lambda: pool(70, ringm(.062, .036, .02, "y", 20), mat("#1c1a33"), False)
POOLS["elec"] = lambda: pool(90, ball(.047, sub=2), mat("#59c8ff", glow=1.15))
RND = random.Random(4); SEED = [((i % 8 + .5 + RND.uniform(-.28, .28)) / 8, (i // 8 + .5 + RND.uniform(-.25, .25)) / 4, RND.random()) for i in range(32)]


class Movie(Film):
    USE = ("puff", "dot", "hole", "elec", "spark", "warm", "lr", "lg", "lb", "lw"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange = (c[k] for k in "dark light brass white orange".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); on, off = mat("#ffe98c", glow=1.4), mat("#c3cedb"); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        def battery(q):
            q.add(cyl(.17, .50, "z", 32, at=(0, 0, -.06)), dark); q.add(cyl(.172, .18, "z", 32, at=(0, 0, .26)), orange); q.add(cyl(.06, .06, "z", 20, at=(0, 0, .38)), light); q.add(cyl(.10, .05, "z", 20, at=(0, 0, -.33)), light); [q.add(box(*s, 0), white, at=(0, -.178, .26)) for s in ((.12, .012, .03), (.03, .012, .12))]; q.add(box(.12, .012, .03, 0), white, at=(0, -.176, -.20))
        battery(P_("bat", (XB, Y - .10, ZC))); battery(P_("bat2", (0, Y - .50, 1.36)))
        q = P_("lamp", (XL, Y - .10, ZL)); q.add(cyl(.12, .16, "z", 24, at=(0, 0, .04)), brass); g = [(.10, .12), (.24, .30), (.27, .46), (.20, .62), (0, .70)]; S["on"], S["off"] = q.add(lathe(g, "z", 28), on), q.add(lathe(g, "z", 28), off)
        # the thin wire of the lamp, large, in a round window
        q = P_("fil", (0, Y - .30, 1.92)); q.add(cyl(.50, .05, "y", 48), mat("#23263f")); q.add(ringm(.54, .485, .08, "y", 48), brass); z = [Vector((-.32 + .64 * i / 60, -.07, .085 * math.sin(TAU * 7 * i / 60))) for i in range(61)]; S["cold"], S["hotw"] = q.add(tube(z, .020, 8), light), q.add(tube(z, .026, 8), mat("#fffbe6", glow=2.0)); [q.add(rod((s * .32, -.07, 0), (s * .32, -.07, -.38), .022, 8), light) for s in (-1, 1)]
        q = P_("rays"); [q.add(box(.20 if i % 2 else .13, .02, .034, 0), mat("#ffd93a", glow=1.25), at=(.50 * math.cos(a), 0, .50 * math.sin(a)), rot=(0, -a, 0)) for i in range(12) for a in [TAU * i / 12 + .26]]
        q = P_("wire"); W(q, red, (XB, 2.28), (XB, ZT), (XL - .04, ZT), (XL - .04, ZL)); W(q, blue, (XL + .06, ZL), (XL + .06, ZB), (XB, ZB), (XB, 1.55))
        q = P_("res", (-.05, Y - .10, ZT)); q.add(cyl(.085, .40, "x", 28, bev=.02), mat("#e6c79a")); [q.add(cyl(.088, .04, "x", 28, at=(x, 0, 0)), m) for x, m in ((-.12, mat("#c04a35")), (-.03, mat("#c04a35")), (.06, mat("#7a4a2c")), (.14, brass))]
        # ten parts of the energy
        S["ten"] = []
        for i in range(10): q = Part(None, (-.56 + .32 * (i % 5), Y - .16, 2.10 - .42 * (i // 5))); S["ten"].append((q, q.add(ball(.135, sub=3), mat("#c3cedb")), q.add(ball(.135, sub=3), mat("#ff5b3a", glow=1.05) if i < 9 else mat("#ffe14a", glow=1.4))))
        # crystals: P on the left, N on the right
        for k, m, s in (("sp", mat("#e98fb0"), -1), ("sn", mat("#5a86d6"), 1)): q = P_(k); q.add(box(BX, .34, .84, .03), m); q.add(box(.05, .36, .70, .01, at=(s * BX / 2, 0, 0)), light); q.add(box(.12, .20, .54, .01, at=(s * .22, .06, -.68)), c["wood3"])
        q = P_("w2"); y = Y - .42; [W(q, m, (s * (BX + .02), BZ), (s * (BX + .20), BZ), (s * (BX + .20), 1.36), (s * .40, 1.36), y=y) for s, m in ((-1, red), (1, blue))]
        # an LED: rim, dome, two legs (the longer one is plus); origin = under the rim
        def led(k, cols):
            q = P_(k); D = {}; q.add(cyl(.33, .09, "z", 40, at=(0, 0, .045)), mat("#cfd6dd")); g = [(.28, .09), (.28, .46), (.255, .58), (.18, .69), (.09, .74), (0, .755)]
            for n in cols: D[n] = q.add(lathe(g, "z", 36), mat(COL[n][0], glow=1.35)), q.add(lathe(g, "z", 36), mat(COL[n][1]))
            S[k + "c"] = D; q2 = S[k + "g"] = Part(q.e); q2.add(rod((-.11, 0, 0), (-.11, 0, -.56), .028, 10), light); q2.add(rod((.11, 0, 0), (.11, 0, -.44), .028, 10), light)
        led("L", ("white",)); led("B", ("red", "blue", "white")); [led("C" + n[0], (n,)) for n, _, _ in FALL]
        q = P_("cap"); q.add(lathe([(.315, .08), (.315, .47), (.285, .61), (.20, .73), (.10, .785), (0, .80)], "z", 36), mat("#ffd23c"))
        q = P_("steps", (0, Y - .02, 0))
        for n, x, h in FALL: q.add(box(.38, .16, .075, .01, at=(x - .20, 0, Z0 + h)), white); q.add(box(.46, .16, .075, .01, at=(x + .17, 0, Z0)), mat(COL[n][0])); q.add(box(.05, .06, h, 0, at=(x - .34, .01, Z0 + h / 2)), white)
        q = P_("room", (0, Y - .40, 1.33)); q.add(cyl(.17, .26, "z", 32, at=(0, 0, 0)), brass); [q.add(cyl(.185, .03, "z", 32, at=(0, 0, z)), light) for z in (-.08, 0, .08)]; q.add(lathe([(.17, .12), (.30, .34), (.32, .42)], "z", 40), white); q.add(lathe([(.32, .42), (.40, .60), (.40, .78), (.30, .98), (.14, 1.08), (0, 1.10)], "z", 40), mat("#fffbe2", glow=1.4))
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def shine(self, k, n=None):
        """which colour of the LED k burns; n = (colour, lit)"""
        S = self.S; vis = S[k].e.scale.x > .01
        for m, (a, b) in S[k + "c"].items(): a.hide_render = not (vis and n and n[0] == m and n[1]); b.hide_render = not (vis and n and n[0] == m and not n[1])

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1; [setattr(n.inputs["Strength"], "default_value", .30) for n in mat("#ffd66b", glow=1.15).node_tree.nodes if n.type == "EMISSION"]
        s0, hot, sil, fall, led, colour, wh, end, fin = (w(k) - .12 for k in "start hot sil fall led colour white end end2".split()); tease = t < s0 or end <= t < fin; last = t >= fin; first = s0 <= t < sil; cry = sil <= t < led + 9
        dome = w("led", "dome") - .35; cry = sil <= t < dome; one = dome <= t < colour; three = colour <= t < wh; wht = wh <= t < end
        for k in "bat bat2 lamp fil rays wire res sp sn w2 L B Cr Cg Cb cap steps room".split(): S[k].show(0)
        [q.show(0) for q, _, _ in S["ten"]]; S["bench"].show(1); S["board"].show(1 if tease or last or first or three else 0); self.puff((0, Y - .6, 2.0), s0, 1.9, 18); self.puff((0, Y - .6, 2.0), fin, 1.9, 18)
        loop = [(XB, FY, 2.30), (XB, FY, ZT), (XL - .04, FY, ZT), (XL - .04, FY, ZL), (XL + .06, FY, ZL), (XL + .06, FY, ZB), (XB, FY, ZB), (XB, FY, 1.55)]; lit = 0; ray = None
        def fly(p, a, r, pl, s=1.0): F[pl].append(((p[0] + r * math.cos(a), p[1] - .04, p[2] + r * math.sin(a)), s, (0, -a, 0)))
        if tease: S["bat"].show(1); S["wire"].show(1); S["res"].show(1); S["L"].show(.95); S["L"].e.location = (XL + .01, Y - .10, ZL + .10); F["dot"] += along(loop, 36, t, 1.0, 1.2); ray = (XL + .01, Y - .12, ZL + .48, 1.15)
        self.shine("L", ("white", 1) if tease else None)
        # --- battery and lamp; the hot wire; ten parts
        if last: S["bat"].show(1); S["lamp"].show(1); S["wire"].show(1); lit = 1; F["dot"] += along(loop, 36, t, 1.4, 1.25)
        if first:
            S["bat"].pop(t, w("start", "battery") - .3); S["lamp"].pop(t, w("start", "lamp") - .3); S["wire"].pop(t, w("start", "lamp") - .05); fi = w("start", "inside") - .25; go = w("start", "white") - .15; S["fil"].pop(t, fi, hot + .05)
            if t > go: lit = 1; F["dot"] += along(loop, 36, t, 1.4, 1.25)
            wa, ni, he = w("hot", "wastes") - .2, w("hot", "nine") - .25, w("hot", "heat") - .1
            for i, (q, a, b) in enumerate(S["ten"]): q.pop(t, wa + .04 * i); o = t > ni + .1 * i; vis = q.e.scale.x > .01; a.hide_render, b.hide_render = not vis or o, not vis or not o
            if t > ni:
                for i in range(27):
                    j = i % 9; v = (t * .8 + i * .37) % 1; st = ni + .1 * j
                    if t > st + .2: F["warm"].append(((-.56 + .32 * (j % 5) + .05 * math.sin(t * 6 + i), Y - .36, 2.10 - .42 * (j // 5) + .10 + .42 * v), 1.1 * math.sin(P * v), (0, 0, 0)))
            v = (t * .9) % 1
            if t > hot + .2: F["warm"] += [((XL + .30 * math.sin(i * 2.4), Y - .45, ZL + .55 + .8 * u), 1.3 * math.sin(P * u), (0, 0, 0)) for i in range(12) for u in [(t * .7 + i / 12) % 1]]
        S["cold"].hide_render = S["fil"].e.scale.x < .01 or t > w("start", "white") - .15; S["hotw"].hide_render = S["fil"].e.scale.x < .01 or not S["cold"].hide_render
        # --- two crystals
        if cry:
            jo = w("fall", "join") - .05; ba = w("fall", "battery") - .3; q0 = w("fall", "falls") + .1; run = w("fall", "each") - .15; gap = .34 * (1 - ramp(t, jo, jo + .3)); y = Y - .45; fy = y - .205; ze = lambda v: BZ + (v - .5) * .70
            for k, s in (("sp", -1), ("sn", 1)): S[k].pop(t, w("sil", "crystals") - .3 + (.15 if s < 0 else 0)); S[k].e.location = (s * (BX / 2 + gap), y, BZ)
            S["bat2"].pop(t, ba); S["bat2"].e.rotation_euler = (0, -P / 2, 0); S["w2"].pop(t, ba + .2); pe, ph = w("sil", "electrons") - .3, w("sil", "holes") - .3; e0 = w("fall", "electron") - .25
            for i, (a, v, r) in enumerate(SEED):
                if t > run:
                    T_ = 1.35; n = (t - run) / T_ + 1 - a; d = n % 1; m = min(1, d * 8); F["elec"].append(((lerp(.92, .02, d), fy, ze(v)), m, (0, 0, 0))); F["hole"].append(((lerp(-.92, -.02, d), fy, ze(v)), m, (0, 0, 0)))
                    if n >= 1 and d < .60: ang = TAU * ((r + .37 * int(n)) % 1); fly((0, fy - .10, ze(v)), ang, .10 + 1.9 * d, "lr", 1.25 * min(1, (.60 - d) * 6))
                    continue
                jx, jz = .012 * math.sin(t * 5 + i), .012 * math.cos(t * 4.3 + i * 2); x = gap + .07 + a * (BX - .13); hero = i == 8
                if hero and t > e0:   # one electron, one hole, very slowly
                    big = 1 + .9 * ramp(t, e0, e0 + .3); g = ramp(t, q0 - .55, q0); x = lerp(.34, .0, g); k = 1 - ramp(t, q0 - .02, q0 + .04); F["elec"].append(((x, fy - .05, BZ + .20 * math.sin(P * g)), big * k, (0, 0, 0))); F["hole"].append(((-lerp(.34, .0, g), fy - .04, BZ), big * k, (0, 0, 0))); continue
                F["elec"].append(((x + jx, fy, ze(v) + jz), ramp(t, pe + .4 * a, pe + .4 * a + .2), (0, 0, 0))); F["hole"].append(((-x - jx, fy, ze(v) - jz), ramp(t, ph + .4 * a, ph + .4 * a + .2), (0, 0, 0)))
            k = (t - q0) / .7
            if 0 < k < 1: [fly((0, fy - .16, BZ), TAU * i / 10 + .2, .12 + 1.0 * k, "lr", 2.0 * math.sin(P * min(1, k + .15))) for i in range(10)]
            if t > ba + .5: far = BX + .20; F["dot"] += along([(-.40, Y - .50, 1.36), (-far, Y - .50, 1.36), (-far, Y - .50, BZ), (-BX, Y - .50, BZ)], 14, t, 1.4 if t > run else .6, 1.25) + along([(BX, Y - .50, BZ), (far, Y - .50, BZ), (far, Y - .50, 1.36), (.40, Y - .50, 1.36)], 14, t, 1.4 if t > run else .6, 1.25)
        # --- the LED
        k = None
        if one or t < dome + .6: self.puff((0, Y - .8, BZ), dome, 1.5, 14)
        if one:
            lg = w("led", "legs") - .25; S["B"].pop(t, dome + .05); S["B"].e.location = (0, Y - .45, 1.78); q = S["B"].e.scale; S["B"].e.scale = tuple(1.25 * v for v in q); S["Bg"].show(1); S["Bg"].e.scale = (1, 1, max(.02, ramp(t, lg, lg + .3))); shine = t > w("led", "led") - .15; k = ("red", shine)
            if shine: ray = (0, Y - .40, 2.30, 1.5); [fly((0, Y - .9, 2.30), TAU * (i / 14 + .02 * (i % 3)), .55 + .75 * v, "lr", 1.5 * math.sin(P * v)) for i in range(14) for v in [(t * .8 + i * .37) % 1]]
        # --- three falls
        if three:
            S["steps"].pop(t, colour + .05); [S["C" + n[0]].show(0) for n, _, _ in FALL]
            for n, x, h in FALL:
                a = w("colour", {"red": "small", "green": "bigger", "blue": "biggest"}[n]) - .3; S["C" + n[0]].pop(t, a); S["C" + n[0]].e.location = (x, Y - .10, 2.86); q = S["C" + n[0]].e.scale; S["C" + n[0]].e.scale = tuple(.62 * v for v in q); burn = t > w("colour", n) - .12; self.shine("C" + n[0], (n, burn))
                T_ = .95; v = ((t - a) / T_) % 1 if t > a else 0; top, low = Z0 + h + .13, Z0 + .13; u = min(1, v / .45); f = max(0, min(1, (v - .45) / .2)); px, pz = lerp(x - .32, x - .02, u) + .16 * f, lerp(top, low, f * f)
                F["hole"].append(((x + .14, FY, low), 1.9 if f < 1 else 0, (0, 0, 0)))
                F["elec"].append(((px, FY - .04, pz), 2.1 * (1 if v < .72 else max(0, 1 - (v - .72) * 8)), (0, 0, 0)))
                if t > a and v > .62: r = (v - .62) / .38; [fly((x + .14, FY - .1, low), ang, .16 + .62 * r, "l" + n[0], 1.7 * math.sin(P * min(1, r + .1))) for ang in (.35, 1.1, 1.75, 2.5)]
        else: [self.shine("C" + n[0], None) for n, _, _ in FALL]
        # --- white
        if wht:
            ye, pw, la = w("white", "yellow") - .3, w("white", "powder") + .25, w("white", "lamp") - .25
            if t < la + .1:
                S["B"].pop(t, wh + .05); S["B"].e.location = (0, Y - .45, 1.78); q = S["B"].e.scale; S["B"].e.scale = tuple(1.25 * v for v in q); S["Bg"].show(1); S["Bg"].e.scale = (1, 1, 1); bl = t > w("white", "blue") - .2; k = ("white", 1) if t > pw else ("blue", bl)
                S["cap"].pop(t, ye); u = ramp(t, ye + .1, pw - .05); S["cap"].e.location = (0, Y - .45, lerp(2.75, 1.78, u)); q = S["cap"].e.scale; S["cap"].e.scale = tuple(1.25 * v for v in q)
                if t > pw: S["cap"].show(0)
                if bl: ray = (0, Y - .40, 2.30, 1.5) if t > pw else None; [fly((0, Y - .9, 2.30), TAU * (i / 14 + .02 * (i % 3)), .55 + .75 * v, "lw" if t > pw else "lb", 1.5 * math.sin(P * v)) for i in range(14) for v in [(t * .8 + i * .37) % 1]]
            self.puff((0, Y - .9, 2.2), la, 1.2, 14); S["room"].pop(t, la + .05)
            if t > la + .15: ray = (0, Y - .36, 2.08, 1.75)
        self.shine("B", k)
        # light
        S["on"].hide_render, S["off"].hide_render = not (lit and S["lamp"].e.scale.x > .01), bool(lit) or S["lamp"].e.scale.x < .01
        if lit: ray = (XL, Y - .12, ZL + .42, 1)
        if ray: S["rays"].show((.93 + .07 * math.sin(t * 9)) * ray[3]); S["rays"].e.location = ray[:3]
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "glows"), w("fall", "flash"), w("led", "led"), w("colour", "blue"), w("white", "lamp")), (w("hot", "heat") - .2,))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, hot, sil, fall, led, colour, wh, end, fin = (w(k) - .12 for k in "start hot sil fall led colour white end end2".split()); wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.10, 0, 2.16), 45); right = lambda x=.9: (g(x, -7.8, 2.5), g(.26, 0, 2.14), 46); si = lambda x=0, d=-7.6: (g(x, d, 2.5), g(0, 0, 2.02), 46); dm = w("led", "dome") - .35
        return [(-1, *wide(.9)), (s0, *wide(.4)), (s0 + .04, *wide(-.3)), (w("start", "inside") - .3, *wide(.1)), (w("start", "white"), g(.1, -7.6, 2.3), g(.05, 0, 2.05), 46), (hot, *wide(.2)), (w("hot", "nine"), g(.2, -8.0, 2.4), g(.08, 0, 2.10), 46), (w("hot", "heat") + .3, *right(.4)),
                (sil, *right(.5)), (sil + .04, *si(.4, -8.4)), (w("sil", "holes"), *si(-.1)), (fall, *si(.1, -7.9)), (w("fall", "electron") - .2, *si(.05, -7.6)), (w("fall", "falls"), g(.05, -6.4, 2.35), g(0, 0, 2.06), 46), (w("fall", "each"), *si(.1, -7.8)), (dm - .05, *si(.2, -7.8)), (dm, *si(-.2, -7.8)), (w("led", "led"), *si(.2, -7.4)),
                (colour, *si(.3, -7.6)), (colour + .04, g(-.3, -8.0, 2.6), g(0, 0, 2.20), 45), (w("colour", "blue"), g(.4, -7.8, 2.6), g(0, 0, 2.20), 45), (wh, g(.4, -7.8, 2.6), g(0, 0, 2.20), 45), (wh + .04, *si(-.3, -8.0)), (w("white", "powder"), *si(.1, -7.6)), (end, *si(.3, -7.9)), (end + .04, *wide(.8)), (fin, *wide(.5)), (fin + .04, *wide(.2)), (self.end + 2, g(.5, -8.0, 2.4), g(-.05, 0, 2.18), 46)]
