"""The one-way road: battery and lamp on a board, the battery turns around, a radio that burns, two pieces of silicon with electrons and holes, the empty wall between them, the finished diode, a charger with four of them.
Dots on wires show the current from plus to minus; in the silicon the blue dots are electrons, the dark rings holes."""
from kit import *

Y = -7.5; F_ = Y - .20
XB, XL, XD = -1.02, .92, -.05              # battery, lamp or radio, diode
ZT, ZB, ZC, ZL = 2.44, 1.36, 1.90, 2.52
BX, BZ = .98, 2.12                         # a block of silicon is this long; its middle
DC, DR = (-.12, 1.98), .46                 # the four diodes of the charger: middle and size
POOLS["hole"] = lambda: pool(70, ringm(.062, .036, .02, "y", 20), mat("#1c1a33"), False)
POOLS["elec"] = lambda: pool(70, ball(.047, sub=2), mat("#59c8ff", glow=1.15))
RND = random.Random(4); SEED = [((i % 8 + .5 + RND.uniform(-.28, .28)) / 8, (i // 8 + .5 + RND.uniform(-.25, .25)) / 4) for i in range(32)]


class Movie(Film):
    USE = ("puff", "smoke", "dot", "hole", "elec"); SUN = .55
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, wood2, white, orange = (c[k] for k in "iron dark steel light brass wood2 white orange".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); on, off = mat("#ffe98c", glow=1.4), mat("#c3cedb"); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        def battery(q):
            q.add(cyl(.17, .50, "z", 32, at=(0, 0, -.06)), dark); q.add(cyl(.172, .18, "z", 32, at=(0, 0, .26)), orange); q.add(cyl(.06, .06, "z", 20, at=(0, 0, .38)), light); q.add(cyl(.10, .05, "z", 20, at=(0, 0, -.33)), light); [q.add(box(*s, 0), white, at=(0, -.178, .26)) for s in ((.12, .012, .03), (.03, .012, .12))]; q.add(box(.12, .012, .03, 0), white, at=(0, -.176, -.20))
        battery(P_("bat", (XB, Y - .10, ZC))); battery(P_("bat2", (0, Y - .50, 1.36)))
        q = P_("lamp", (XL, Y - .10, ZL)); q.add(cyl(.12, .16, "z", 24, at=(0, 0, .04)), brass); g = [(.10, .12), (.24, .30), (.27, .46), (.20, .62), (0, .70)]; S["on"], S["off"] = q.add(lathe(g, "z", 28), on), q.add(lathe(g, "z", 28), off)
        q = P_("rays", (XL, Y - .12, ZL + .42)); [q.add(box(.20 if i % 2 else .13, .02, .034, 0), mat("#ffd93a", glow=1.25), at=(.50 * math.cos(a), 0, .50 * math.sin(a)), rot=(0, -a, 0)) for i in range(12) for a in [TAU * i / 12 + .26]]
        q = P_("wire"); W(q, red, (XB, 2.28), (XB, ZT), (XL - .04, ZT), (XL - .04, ZL)); W(q, blue, (XL + .06, ZL), (XL + .06, ZB), (XB, ZB), (XB, 1.55))
        # the radio, whole and burnt
        for k, m, m2 in (("rad", mat("#e4574a"), white), ("burnt", mat("#3a3540"), mat("#6a6470"))):
            q = P_(k, (XL - .06, Y - .32, 2.13)); q.add(box(.92, .30, .66, .05), m); q.add(cyl(.21, .03, "y", 32, at=(-.20, -.155, -.03)), m2); [q.add(cyl(.022, .02, "y", 10, at=(-.20 + .12 * r * math.cos(a), -.175, -.03 + .12 * r * math.sin(a))), dark) for r in (0, 1) for a in ([0] if not r else [TAU * i / 7 for i in range(7)])]; q.add(box(.34, .02, .15, .01, at=(.22, -.155, .13)), mat("#ffe7a0", glow=1.1) if k == "rad" else dark); [q.add(cyl(.065, .05, "y", 20, at=(x, -.17, -.14)), m2) for x in (.13, .32)]; q.add(rod((.36, .05, .32), (.60 if k == "rad" else .30, .05, .86 if k == "rad" else .62), .016, 8), light); S[k + "w"] = q
        S["ring"] = []
        for i in range(3): q = Part(None); S["ring"].append(q); q.add(ringm(.40, .365, .012, "y", 48), mat("#ffe14a", glow=1.2))
        # silicon: P on the left, N on the right, the empty wall, wires to the second battery
        for k, m, s in (("sp", mat("#e98fb0"), -1), ("sn", mat("#5a86d6"), 1)): q = P_(k); q.add(box(BX, .34, .84, .03), m); q.add(box(.05, .36, .70, .01, at=(s * BX / 2, 0, 0)), light); q.add(box(.12, .20, .54, .01, at=(s * .22, .06, -.68)), c["wood3"])
        q = P_("wall"); q.add(box(1, .365, .85, 0), mat("#fff4d6", glow=1.0)); q = P_("w2"); y = Y - .42; [W(q, m, (s * (BX + .02), BZ), (s * (BX + .20), BZ), (s * (BX + .20), 1.36), (s * .40, 1.36), y=y) for s, m in ((-1, red), (1, blue))]
        # diodes: black case, silver ring where the current comes out
        def diode(q, k=1.0): q.add(cyl(.115 * k, .46 * k, "x", 32, bev=.012), mat("#6d5bb8")); q.add(cyl(.119 * k, .075 * k, "x", 32, at=(.13 * k, 0, 0)), light); [q.add(rod((s * .22 * k, 0, 0), (s * .40 * k, 0, 0), .024, 10), light) for s in (-1, 1)]
        diode(P_("dio", (XD, Y - .10, ZT))); diode(P_("big", (0, Y - .45, BZ)), 3.2)
        # charger: socket on a wall plate, four diodes, a phone
        q = P_("sock", (-1.32, Y - .05, 1.98)); q.add(box(.56, .12, .90, .04), white); [q.add(cyl(.05, .02, "y", 18, at=(.05, -.065, z)), dark) for z in (-.24, .24)]
        x, z = DC; S["br"] = []
        for i, (dx, dz, a) in enumerate(((.5, .5, .785), (.5, -.5, -.785), (-.5, .5, -.785), (-.5, -.5, .785))): q = Part(None, (x + dx * DR, Y - .12, z + dz * DR)); q.e.rotation_euler.y = a; diode(q, .80); S["br"].append(q)
        q = P_("w4"); r = DR; W(q, orange, (-1.27, 2.22), (-1.0, 2.22), (-1.0, z + r + .10), (x, z + r + .10), (x, z + r)); W(q, orange, (-1.27, 1.74), (-1.0, 1.74), (-1.0, z - r - .06), (x, z - r - .06), (x, z - r)); W(q, red, (x + r, z), (.86, z)); W(q, blue, (.86, 1.34), (-.80, 1.34), (-.80, z), (x - r, z), y=Y - .20); [q.add(ball(.045, (x + a * r, Y - .06, z + b * r), sub=2), white) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        q = P_("phone", (1.06, Y - .30, 1.86)); q.add(box(.56, .08, 1.12, .05), dark); q.add(box(.49, .02, 1.0, .02, at=(0, -.04, 0)), mat("#141833")); S["bar"] = [q.add(box(.32, .012, .13, .01, at=(0, -.056, -.30 + .17 * i)), mat("#5fe08a", glow=1.15)) for i in range(4)]
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1; [setattr(n.inputs["Strength"], "default_value", .30) for n in mat("#ffd66b", glow=1.15).node_tree.nodes if n.type == "EMISSION"]
        s0, rad, need, sil, join, fwd, rev, dio, safe, more, end, fin = w("start") - .12, w("radio", "radio") - .35, w("need") - .1, w("sil") - .12, w("join"), w("fwd"), w("rev"), w("dio"), w("safe") - .12, w("more") - .12, w("end") - .12, w("end2") - .12
        tease = t < s0 or end <= t < fin; silic = sil <= t < safe; chg = more <= t < end; board = not silic and not chg; S["bench"].show(1)
        for k in ("sp", "sn", "wall", "w2", "bat2", "big", "sock", "w4", "phone", "dio", "rad", "burnt", "lamp", "rays"): S[k].show(0)
        [q.show(0) for q in S["br"]]; S["board"].show(0 if silic else 1); self.puff((0, Y - .6, 2.0), s0, 1.9, 18); self.puff((0, Y - .6, 2.0), fin, 1.9, 18)
        # how the battery stands: 0 right, 1 turned around
        tr = [(w("start", "turn") - .1, 1), (rad - .1, 0), (w("radio", "backwards") - .1, 1), (safe - .1, 0), (w("safe", "wrong") - .15, 1)]; u, last = 0, -9
        for a, v in tr:
            if t > a: u = lerp(u, v, ramp(t, a, a + .5)); last = a
        if t >= end: u = 0; last = -9
        still = t < last + .5; back = u > .5; full = tease or t >= fin; late = t >= s0
        # --- the board with the battery
        S["bat"].show(0); S["wire"].show(0)
        if board:
            if full: S["bat"].show(1); S["wire"].show(1)
            else: S["bat"].pop(t, w("start", "battery") - .3) if t < sil else S["bat"].show(1); S["wire"].pop(t, w("start", "current") - .4) if t < sil else S["wire"].show(1)
            S["bat"].e.rotation_euler.y = P * u; S["bat"].e.location.y = Y - .10 - .45 * math.sin(P * u)
            lampy = full or t < rad; wired = full or t > w("start", "current") - .1
            if lampy: S["lamp"].show(1) if full else S["lamp"].pop(t, w("start", "lamp") - .3, rad)
            burn = w("radio", "burns") - .15; sr = w("safe", "radio") - .25
            if not full and rad < t < sil: (S["rad"].pop(t, rad) if t < burn else S["burnt"].show(1)); self.puff((XL, Y - .7, 2.2), burn, .9, 10)
            if not full and t >= safe: S["rad"].show(1); S["dio"].pop(t, safe + .1)
            if tease: S["dio"].show(1)
            flow = wired and not still and (t < s0 or t >= end or lampy or rad + .5 < t < burn or w("safe", "right") - .3 < t < w("safe", "wrong") - .15)
            if rad + .5 < t < w("radio", "backwards") - .1 and not full: flow = True
            lit = lampy and flow; S["on"].hide_render, S["off"].hide_render = not lit, bool(lit) or not lampy or S["lamp"].e.scale.x < .01; S["rays"].show((.92 + .08 * math.sin(t * 9)) if lit else 0)
            loop = [(x, F_ - .06, z) for x, z in ((XB, 2.30), (XB, ZT), (XL - .04, ZT), (XL - .04, ZL + .05), (XL + .06, ZL), (XL + .06, ZB), (XB, ZB), (XB, 1.52))]
            if flow: F["dot"] += along(loop[::-1] if back else loop, 36, t, 1.4, 1.25)
            if t > w("safe", "wrong") + .35 and not full and t < more: F["dot"] += [((lerp(XD + .32, XL - .55, i / 5) + .02 * math.sin(t * 14 + i), F_ - .06, ZT), 1.25, (0, 0, 0)) for i in range(5)]   # they stand in front of the closed gate
            mus = not full and (rad + .5 < t < w("radio", "backwards") - .1 or w("safe", "music") - .1 < t < w("safe", "wrong") - .15)
            if burn < t < sil: F["smoke"] += [((XL + .25 * math.sin(i * 2.1) * (.4 + v), Y - .62, 2.35 + 1.1 * v), (.5 + 1.1 * v) * math.sin(P * min(1, v + .12)), (0, 0, i)) for i in range(12) for v in [(t * .55 + i / 12) % 1]]
        else: mus = False; S["on"].hide_render = S["off"].hide_render = True
        for i, q in enumerate(S["ring"]): v = (t * .9 + i / 3) % 1; q.show(.35 + 1.1 * v if mus else 0); q.e.location = (XL - .26, Y - .62 - .1 * v, 2.10)
        # --- silicon
        if silic:
            pk, tg = w("dio", "case") - .3, w("join", "together") - .1; gap = .34 * (1 - ramp(t, join - .05, tg)); y = Y - .45; vis = t < pk + .25; q = 1 - .0 * t
            for k, s, a in (("sp", -1, w("sil", "holes") - .75), ("sn", 1, w("sil", "silicon") - .3)):
                S[k].pop(t, w("sil", "silicon") - .3 + (.15 if s < 0 else 0), pk); S[k].e.location = (s * (BX / 2 + gap), y, BZ)
            fall, nar, thk = w("join", "fall") - .1, w("fwd", "wall") - .1, w("rev", "thick") - .35; wd = .34 * ramp(t, fall, w("join", "wall") + .2); wd = lerp(wd, .035, ramp(t, nar, w("fwd", "thin") + .15)); wd = lerp(wd, .34, ramp(t, rev, rev + .4)); wd = lerp(wd, .86, ramp(t, thk, w("rev", "thick") + .3))
            if wd > .02 and t < pk: S["wall"].show(1); S["wall"].e.location = (0, y, BZ); S["wall"].e.scale = (wd, 1, 1)
            ba = w("fwd", "battery") - .3; S["bat2"].pop(t, ba, pk); r2 = ramp(t, rev + .05, rev + .6); S["bat2"].e.rotation_euler = (0, -P / 2 + P * r2, 0); S["bat2"].e.location = (0, Y - .50 - .35 * math.sin(P * r2), 1.36); S["w2"].pop(t, ba + .2, pk)
            run = w("fwd", "runs") - .15 < t < rev; fy = y - .205; ze = lambda v: BZ + (v - .5) * .70
            pe, ph = w("sil", "electrons") - .3, w("sil", "holes") - .3
            if t < pk:
                for i, (a, v) in enumerate(SEED):
                    if run: d = (a + t * .75) % 1; m = min(1, d * 8, (1 - d) * 6); F["elec"].append(((lerp(.92, -.16, d), fy, ze(v)), m, (0, 0, 0))); F["hole"].append(((lerp(-.92, .16, d), fy, ze(v)), m, (0, 0, 0))); continue
                    jx, jz = .012 * math.sin(t * 5 + i), .012 * math.cos(t * 4.3 + i * 2); x = gap + wd / 2 + .05 + a * (BX - wd / 2 - .11); g = .0 if a > .22 else ramp(t, fall + .3 * v, fall + .3 * v + .5)   # those near the border fall into the holes
                    k = ramp(t, pe + .4 * a, pe + .4 * a + .2) * (1 - (g if g > .98 else 0)); F["elec"].append(((lerp(x, -x, g) + jx, fy - .10 * math.sin(P * g), ze(v) + jz), k, (0, 0, 0)))
                    k = ramp(t, ph + .4 * a, ph + .4 * a + .2) * (1 - ramp(g, .9, 1)); F["hole"].append(((-x - jx, fy, ze(v) - jz), k, (0, 0, 0)))
            if run:
                far = BX + .20; F["dot"] += along([(-.40, Y - .50, 1.36), (-far, Y - .50, 1.36), (-far, Y - .50, BZ), (-BX, Y - .50, BZ)], 14, t, 1.4, 1.25) + along([(BX, Y - .50, BZ), (far, Y - .50, BZ), (far, Y - .50, 1.36), (.40, Y - .50, 1.36)], 14, t, 1.4, 1.25)
            self.puff((0, Y - .8, BZ), pk, 1.5, 14); S["big"].pop(t, pk + .05)
            if t > w("dio", "ring") - .1: S["big"].e.rotation_euler.x = 0; S["big"].e.scale = (1 + .05 * math.sin((t - w("dio", "ring")) * 9) * (1 - ramp(t, w("dio", "ring") + .5, w("dio", "ring") + 1.2)),) * 3
        # --- the charger
        if chg:
            S["sock"].pop(t, w("more", "socket") - .35); four = w("more", "four") - .3; x, z = DC; r = DR; wz = z + r + .10; wl = z - r - .06; y = F_ - .06; T = 1.7; plus = (t / T) % 1 < .5; S["phone"].pop(t, w("more", "four") + .7); S["w4"].pop(t, w("more", "socket") + .3)
            [q.pop(t, four + .14 * i) for i, q in enumerate(S["br"])]; up = [(-1.27, y, 2.22), (-1.0, y, 2.22), (-1.0, y, wz), (x, y, wz), (x, y, z + r)]; lo = [(-1.27, y, 1.74), (-1.0, y, 1.74), (-1.0, y, wl), (x, y, wl), (x, y, z - r)]; one = w("more", "direction") - .8
            if t > w("more", "pushes") - .2:
                sw = .5 * math.sin(TAU * t / T)                    # back and forth in the wires of the socket
                for L_, s in ((up, 1), (lo, -1)): F["dot"] += along(L_, 13, s * sw + 50, 1, 1.25)
            if t > one:
                a, b = (up, lo) if math.cos(TAU * t / T) > 0 else (lo, up); F["elec"] += along([a[-1], (x + r, y, z), (.80, y, z)], 9, t, 1.5, .72) + along([(.80, y - .1, 1.34), (-.80, y - .1, 1.34), (-.80, y - .1, z), (x - r, y, z), b[-1]], 20, t, 1.5, .72)
            for i, o in enumerate(S["bar"]): o.hide_render = not (t > one + .3 + .3 * i)
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "glows"), w("fwd", "runs"), w("dio", "diode"), w("safe", "music"), w("more", "direction")), (w("radio", "burns") - .1, w("rev", "nothing") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, rad, need, sil, dio, safe, more, end, fin = w("start") - .12, w("radio") - .1, w("need") - .1, w("sil") - .12, w("dio"), w("safe") - .12, w("more") - .12, w("end") - .12, w("end2") - .12; wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.10, 0, 2.16), 45); right = lambda x=.9: (g(x, -7.6, 2.5), g(.30, 0, 2.16), 46); si = lambda x=0, d=-7.6: (g(x, d, 2.5), g(0, 0, 2.02), 46)
        return [(-1, *wide(.9)), (s0, *wide(.3)), (s0 + .04, *wide(-.3)), (w("start", "turn") - .2, *wide(.2)), (w("start", "turn") + .5, g(-.5, -8.2, 2.4), g(-.15, 0, 2.14), 46), (rad, *wide(.2)), (w("radio", "backwards"), *right(.5)), (w("radio", "burns") + .2, *right(.8)), (need, *right(.9)), (w("need", "opens"), *wide(.4)),
                (sil, *wide(.5)), (sil + .04, *si(.4, -8.4)), (w("sil", "holes"), *si(-.1)), (w("join", "border"), *si(.1, -6.6)), (w("join", "wall") + .3, *si(.2, -6.6)), (w("fwd", "battery"), *si(0, -7.9)), (w("rev"), *si(.3, -7.9)), (w("rev", "thick"), *si(.1, -7.4)), (dio, *si(-.1, -7.8)), (w("dio", "ring"), *si(.35, -7.0)),
                (safe, *si(.4, -7.0)), (safe + .04, *wide(-.2)), (w("safe", "music"), *right(.5)), (w("safe", "wrong"), *wide(.1)), (w("safe", "nothing"), *wide(.5)), (more, *wide(.6)), (more + .04, g(-.5, -8.6, 2.5), g(-.12, 0, 2.05), 46), (w("more", "four"), g(-.1, -7.6, 2.4), g(-.08, 0, 2.02), 46), (end, g(.35, -8.0, 2.4), g(-.02, 0, 2.02), 46), (end + .04, *wide(.7)), (fin, *wide(.4)), (fin + .04, *wide(.2)), (self.end + 2, g(.5, -8.0, 2.4), g(-.05, 0, 2.18), 46)]
