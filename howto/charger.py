"""The phone charger: socket on the left, phone on the right, and between them first nothing, then two coils on a big iron ring, then a bridge, a fast switch and a small cube.
Dots on wires are the current: from the socket they run back and forth, behind the diode one way. The violet dots in the iron are the magnetism that carries the push over."""
from kit import *

Y = -7.5; F_ = Y - .20; YD = F_ - .06
XS, XP = -1.12, 1.10                       # socket, phone
ZT, ZB, ZC = 2.16, 1.68, 1.92              # upper wire, lower wire, middle
TX, TW, TH = -.30, .74, .92                # big iron ring: middle, width and height between the legs' centres
CX = .06                                   # the small one stands here
POOLS["mag"] = lambda: pool(60, ball(.040, sub=2), mat("#c79bff", glow=1.2))
POOLS["cold"] = lambda: pool(70, ball(.030, sub=2), mat("#7ff0b0", glow=1.2))


class Movie(Film):
    USE = ("puff", "smoke", "dot", "mag", "cold", "spark"); SUN = .55
    def build(self):
        S, c = self.S, self.c; iron, dark, steel, light, brass, white, copper = (c[k] for k in "iron dark steel light brass white copper".split()); red, blue, gold = mat("#ff6a4d"), mat("#4f9be8"), mat("#ffb347"); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0): S.setdefault(k, Part(None, at))
        W = lambda q, m, *p, y=Y - .05, r=.026: q.add(tube([Vector((x, y, z)) for x, z in p], r, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.78, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.90, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.42, 1.42)]
        q = P_("sock", (XS, Y - .05, ZC)); q.add(box(.46, .12, .86, .04), white); q.add(box(.34, .03, .70, .02, at=(0, -.06, 0)), mat("#d9cdb6")); [q.add(cyl(.05, .02, "y", 18, at=(.02, -.082, z)), dark) for z in (-.24, .24)]
        # the phone: whole, and burst
        for k, m, m2 in (("phone", dark, mat("#141833")), ("burst", mat("#2b2630"), mat("#0d0b12"))):
            q = P_(k, (XP, Y - .16, ZC)); q.add(box(.52, .08, 1.06, .05), m); q.add(box(.45, .02, .94, .02, at=(0, -.04, 0)), m2)
            if k == "phone":
                [q.add(box(*s, .006, at=p), white) for s, p in (((.34, .012, .03), (0, -.056, .36)), ((.34, .012, .03), (0, -.056, -.36)), ((.03, .012, .75), (-.17, -.056, 0)), ((.03, .012, .75), (.17, -.056, 0)), ((.14, .012, .05), (0, -.056, .40)))]
                S["low"] = q.add(box(.25, .014, .06, .01, at=(0, -.058, -.29)), mat("#ff4d3a", glow=1.2)); S["bar"] = [q.add(box(.25, .014, .13, .01, at=(0, -.058, -.255 + .165 * i)), mat("#5fe08a", glow=1.15)) for i in range(4)]
            else: [q.add(rod((a, -.06, b), (x, -.06, z), .012, 8), light) for a, b, x, z in ((-.03, .05, -.20, .42), (-.03, .05, .20, .30), (-.03, .05, .19, -.18), (-.03, .05, -.17, -.33), (-.03, .05, -.21, .08), (.09, .19, .05, .44), (.08, -.06, .10, -.42))]
        S["phone"].o[-1].name = "bar"
        q = P_("wa"); W(q, gold, (-1.05, ZT), (.86, ZT)); W(q, gold, (-1.05, ZB), (.86, ZB))
        # iron ring with two coils, built around its own middle: the same thing, big and small
        def ring(k, few):
            q = P_(k); m = mat("#8d97a3", "metal"); a, b, t = TW / 2, TH / 2, .20
            [q.add(box(TW + t, .26, t, .012, at=(0, 0, s * b)), m) for s in (-1, 1)]; [q.add(box(t, .26, TH, .012, at=(s * a, 0, 0)), m) for s in (-1, 1)]; [q.add(box(TW + t + .004, .264, .008, 0, at=(0, 0, s * b + d)), dark) for s in (-1, 1) for d in (-.04, .04)]
            return q
        ring("core", 0); ring("cube", 0)
        S["c1"], S["c2"], S["d1"], S["d2"] = [], [], [], []
        for lst, x, n, r, m in (("c1", -TW / 2, 13, .024, copper), ("c2", TW / 2, 4, .040, blue)):
            for i in range(n): z = -.24 + .48 * (i + .5) / n; o = Part(None, (TX + x, Y - .22, ZC + z)); o.add(ringm(.20, .20 - 2 * r, 2 * r * .92, "z", 32), m, smooth=True); S[lst].append(o)
        q = S["cube"]; [q.add(ringm(.21, .15, .040, "z", 28), m, at=(x, 0, z)) for x, m, zs in ((-TW / 2, copper, [-.24 + .053 * i for i in range(10)]), (TW / 2, blue, [-.18, 0, .18])) for z in zs]
        a, b = TX - TW / 2, TX + TW / 2; y = Y - .22
        q = P_("w1"); W(q, gold, (-1.05, ZT), (a - .19, ZT), y=y); W(q, gold, (-1.05, ZB), (a - .19, ZB), y=y)
        q = P_("w2"); W(q, blue, (b + .19, ZT), (.86, ZT), y=y); W(q, blue, (b + .19, ZB), (.86, ZB), y=y)
        q = P_("w3"); W(q, gold, (-1.05, ZT), (CX - .28, ZT), (CX - .28, ZC + .09), (CX - .20, ZC + .09), y=y); W(q, gold, (-1.05, ZB), (CX - .28, ZB), (CX - .28, ZC - .09), (CX - .20, ZC - .09), y=y)
        q = P_("w4"); W(q, blue, (CX + .20, ZC + .09), (CX + .27, ZC + .09), (CX + .27, ZT), (.86, ZT), y=y); W(q, blue, (CX + .20, ZC - .09), (CX + .27, ZC - .09), (CX + .27, ZB), (.86, ZB), y=y)
        def diode(q, k=1.0): q.add(cyl(.115 * k, .46 * k, "x", 32, bev=.012), mat("#6d5bb8")); q.add(cyl(.119 * k, .075 * k, "x", 32, at=(.13 * k, 0, 0)), light)
        diode(P_("dio", (.49, Y - .24, ZT)), .62)
        q = P_("can", (.70, Y - .24, ZC)); q.add(cyl(.115, .36, "z", 32, bev=.02), mat("#3f7fd0")); q.add(cyl(.117, .03, "z", 32, at=(0, 0, .15)), light); q.add(box(.05, .01, .28, 0, at=(.03, -.116, -.02)), white); [q.add(rod((0, 0, s * .17), (0, 0, s * .24), .02, 8), light) for s in (-1, 1)]
        # bridge of diodes in one little box, the switch and its chip
        q = P_("bri", (-.76, Y - .26, ZC)); q.add(box(.20, .14, .66, .03), mat("#6d5bb8")); q.add(box(.05, .145, .665, 0, at=(.06, 0, 0)), light)
        q = P_("sw", (-.47, Y - .26, ZT)); q.add(cyl(.045, .10, "y", 20, at=(-.12, 0, 0)), brass); q.add(cyl(.045, .10, "y", 20, at=(.12, 0, 0)), brass); q.add(box(.16, .10, .10, 0, at=(0, .06, 0)), mat("#1f4d58"))
        S["lev"] = Part(S["sw"].e, (-.12, -.06, 0)); S["lev"].add(rod((0, 0, 0), (.25, 0, 0), .026, 12), mat("#ffe14a", glow=1.05))
        q = P_("chip", (-.47, Y - .26, 1.42)); q.add(box(.34, .10, .24, .02), dark); [q.add(box(.03, .04, .05, 0, at=(x, .02, s * .14)), light) for x in (-.11, 0, .11) for s in (-1, 1)]; S["eye"] = Part(q.e, (0, -.06, 0)); S["eye"].add(ball(.075, sq=(1, .4, 1)), white); S["eye"].add(ball(.036, (.02, -.03, 0), sq=(1, .5, 1)), mat("#1a1830"))
        q = P_("fb"); W(q, mat("#7ff0b0"), (.70, 1.66), (.70, 1.42), (-.30, 1.42), y=y - .02, r=.018); W(q, mat("#7ff0b0"), (-.47, 1.54), (-.47, 2.10), y=y - .02, r=.018)
        # a dial for the output
        q = P_("dial", (.70, Y - .16, 2.47)); q.add(cyl(.17, .06, "y", 36), dark); q.add(cyl(.145, .02, "y", 36, at=(0, -.03, 0)), white); [q.add(box(.012, .012, .035, 0), m, at=(.115 * math.sin(a), -.045, .115 * math.cos(a)), rot=(0, a, 0)) for a, m in ((-1.2, dark), (-.6, dark), (.6, dark), (1.2, dark))]; q.add(box(.05, .012, .045, 0, at=(0, -.043, .115)), mat("#2fb56b"))
        S["nee"] = Part(q.e, (0, -.055, -.02)); S["nee"].add(box(.018, .012, .13, 0, at=(0, 0, .055)), red); S["nee"].add(cyl(.02, .02, "y", 14), dark)
        # the same weight, as a brick
        q = P_("brick", (0, Y - .62, 1.31)); q.add(box(.62, .30, .26, .02), mat("#c4573f", "wood")); [q.add(cyl(.045, .01, "y", 18, at=(x, -.151, 0)), mat("#8f3b2c")) for x in (-.18, 0, .18)]
        S["mpos"] = (-1.85, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1; [setattr(n.inputs["Strength"], "default_value", .30) for n in mat("#ffd66b", glow=1.15).node_tree.nodes if n.type == "EMISSION"]
        s0, boom, coil, calm, heavy, why, chop, small, watch, end, fin = w("start") - .12, w("boom", "boom") - .1, w("coil") - .12, w("calm"), w("heavy"), w("why"), w("chop"), w("small"), w("watch"), w("end") - .12, w("end2") - .12
        tease = t < s0 or end <= t < fin; last = t >= fin; first = s0 <= t < coil; shr = w("small", "shrinks") - .15; cub = w("small", "cube")
        for k in "phone burst wa core cube w1 w2 w3 w4 dio can bri sw lev chip eye fb dial nee brick sock".split(): S[k].show(0)
        for k in ("c1", "c2"): [q.show(0) for q in S[k]]
        S["bench"].show(1); S["board"].show(1); self.puff((0, Y - .6, 2.0), s0, 1.9, 18); self.puff((0, Y - .6, 2.0), fin, 1.9, 18)
        if first: S["sock"].pop(t, w("start", "socket") - .35)
        else: S["sock"].show(1)
        if first and t < boom: S["phone"].pop(t, w("start", "phone") - .4)
        elif first: S["burst"].show(1)
        elif last or tease: S["phone"].show(1)
        else: S["phone"].pop(t, coil + .1)
        # how full the phone is
        fl = w("calm", "fills") - .1; full = 4 if tease and t >= end else (t * 1.6) % 5 if t < s0 else 0 if last or t < fl else min(4, (t - fl) / .3) if t < heavy else 4 if t < chop + .1 else 0 if t < cub else min(4, (t - cub) / .45)
        ph = S["phone"].e.scale.x > .01 and not (first and t >= boom); S["low"].hide_render = not ph or full >= 1 or (t * 1.6) % 1 > .62
        for i, o in enumerate(S["bar"]): o.hide_render = not ph or full < i + 1
        fast = tease or shr + .35 <= t < end; big = coil <= t < shr + .35 and not tease; swing = lambda T=1.5, a=.42: a * math.sin(TAU * t / T)
        for j, o in enumerate(S["phone"].o):
            if o is not S["low"] and o not in S["bar"]: o.hide_render = not ph
        if first:
            cn = w("start", "connect") - .2; S["wa"].pop(t, cn)
            if cn + .2 < t < boom: F["dot"] += along([(-1.0, YD, ZT), (.86, YD, ZT)], 16, 50 + swing(.8, .5), 1, 1.25) + along([(-1.0, YD, ZB), (.86, YD, ZB)], 16, 50 - swing(.8, .5), 1, 1.25)
            self.puff((XP - .05, Y - .7, ZC), boom, 1.7, 22)
            if t > boom: F["smoke"] += [((XP + .22 * math.sin(i * 2.1) * (.4 + v), Y - .50, 2.2 + 1.15 * v), (.5 + 1.1 * v) * math.sin(P * min(1, v + .12)), (0, 0, i)) for i in range(12) for v in [(t * .55 + i / 12) % 1]]
            if boom < t < boom + .7: k = (t - boom) / .7; F["spark"] += [((XP - .1 + 1.1 * k * math.cos(a), Y - .8, ZC + 1.0 * k * math.sin(a)), 1.8 * (1 - k), (0, -a, 0)) for i in range(16) for a in [TAU * i / 16 + .3]]
        # --- big iron ring
        if big:
            ir, mn, fw = w("coil", "iron") - .3, w("coil", "many") - .2, w("coil", "few") - .2; u = ramp(t, chop, chop + .5); k = 1 - .32 * u - .30 * ramp(t, shr, shr + .4); x0 = lerp(TX, CX, u); on = w("coil", "big") - .2; out = w("coil", "small") - .2
            S["core"].pop(t, ir); S["core"].e.location = (x0, Y - .22, ZC); S["core"].e.scale = S["core"].e.scale * k
            for lst, a, st in (("c1", mn, .07), ("c2", fw, .13)):
                for i, q in enumerate(S[lst]): q.pop(t, a + st * i); q.e.location = Vector((x0, Y - .22, ZC)) + (q.at - Vector((TX, Y - .22, ZC))) * k; q.e.scale = q.e.scale * k
            S["w1"].pop(t, mn + .5, chop); S["w2"].pop(t, fw + .4, chop); S["w3"].pop(t, w("chop", "way") - .5); S["w4"].pop(t, chop + .2)
            S["dio"].pop(t, w("calm", "diode") - .3); S["can"].pop(t, w("calm", "can") - .3); T = 1.5 if t < why else 1.9
            if on < t < chop:
                a = TX - TW / 2 - .19; F["dot"] += along([(-.98, YD - .05, ZT), (a, YD - .05, ZT)], 3, 50 + swing(T, .2), 1, 1.7) + along([(-.98, YD - .05, ZB), (a, YD - .05, ZB)], 3, 50 - swing(T, .2), 1, 1.7); h, v = TW / 2, TH / 2
                if t > on + .3: F["mag"] += [(q, 1.15, r) for q, _, r in along([(TX - h, Y - .40, ZC - v), (TX - h, Y - .40, ZC + v), (TX + h, Y - .40, ZC + v), (TX + h, Y - .40, ZC - v), (TX - h, Y - .40, ZC - v)], 22, 50 + swing(T, .55), 1)]
                if t > out: b = TX + TW / 2 + .20; m = t * .45 if t > w("calm", "can") - .1 else 50 + swing(T, .10); F["cold"] += along([(b, YD - .05, ZT), (.84, YD - .05, ZT)], 8, m, 1, 1) + along([(.84, YD - .05, ZB), (b, YD - .05, ZB)], 8, m, 1, 1)
            bk = w("heavy", "brick") - .3; S["brick"].pop(t, bk, chop)
            if t > w("heavy", "heavy") - .1 and t < why: S["core"].e.location.z += -.03 * abs(math.sin((t - w("heavy", "heavy")) * 14)) * (1 - ramp(t, bk, bk + .5))
            S["bri"].pop(t, w("chop", "way") - .5); S["sw"].pop(t, w("chop", "switch") - .4); S["lev"].pop(t, w("chop", "switch") - .4)
        # --- fast switch and small cube
        if fast:
            for k in ("bri", "sw", "lev", "dio", "can", "w3", "w4"): S[k].show(1)
            S["cube"].show(.38 * (1 + .25 * math.sin(P * ramp(t, cub - .1, cub + .35)) if not tease else 1)); S["cube"].e.location = (CX, Y - .22, ZC); cy = 9 * t
            if tease or t >= watch:
                if tease: [S[k].show(1) for k in ("chip", "eye", "fb", "dial", "nee")]
                else: a = w("watch", "chip") - .3; S["chip"].pop(t, a); S["eye"].pop(t, a + .1); S["fb"].pop(t, w("watch", "output") - .3); S["dial"].pop(t, w("watch", "output") - .2); S["nee"].pop(t, w("watch", "output") - .2)
            n = 0 if tease else 1.15 * ramp(t, w("watch", "much") - .2, w("watch", "much") + .2) * (1 - ramp(t, w("watch", "less") - .1, w("watch", "less") + .3)) - 1.15 * ramp(t, w("watch", "little") - .2, w("watch", "little") + .2) * (1 - ramp(t, w("watch", "more") - .1, w("watch", "more") + .3))
            S["nee"].e.rotation_euler.y = n + .03 * math.sin(t * 11); S["eye"].e.location.x = .05 + .02 * math.sin(t * 3); a = CX - .28
            F["dot"] += along([(-.98, YD - .05, ZT), (-.84, YD - .05, ZT)], 2, 50 + swing(1.2, .15), 1, 1.4) + along([(-.98, YD - .05, ZB), (-.84, YD - .05, ZB)], 2, 50 - swing(1.2, .15), 1, 1.4)
            gap = lambda q: int((q[0].x - 1.1 * t) * 7) % 2 == 0      # behind the switch the current comes in small packets
            F["dot"] += [q for q in along([(-.35, YD - .05, ZT), (a, YD - .05, ZT), (a, YD - .05, ZC + .09)], 9, t, 1.1, 1) if gap(q)] + along([(a, YD - .05, ZC - .09), (a, YD - .05, ZB), (-.60, YD - .05, ZB)], 8, t, .9, 1)
            h, v = TW / 2 * .38, TH / 2 * .38; F["mag"] += [(q, .55, r) for q, _, r in along([(CX - h, Y - .33, ZC - v), (CX - h, Y - .33, ZC + v), (CX + h, Y - .33, ZC + v), (CX + h, Y - .33, ZC - v), (CX - h, Y - .33, ZC - v)], 14, 50 + .10 * math.sin(t * 26), 1)]
            b = CX + .27; F["cold"] += along([(b, YD - .05, ZC + .09), (b, YD - .05, ZT), (.84, YD - .05, ZT)], 9, t, .5, 1) + along([(.84, YD - .05, ZB), (b, YD - .05, ZB), (b, YD - .05, ZC - .09)], 9, t, .5, 1)
        elif S["lev"].e.scale.x > .01: cy = 9 * t if t > w("chop", "chops") - .15 else .25
        if S["lev"].e.scale.x > .01: S["lev"].e.rotation_euler.y = -.75 * max(0, math.sin(TAU * cy))
        if big and w("chop", "way") < t < shr:
            a = CX - .30; ch = t > w("chop", "chops") - .15; F["dot"] += along([(-.98, YD - .05, ZT), (-.88, YD - .05, ZT)], 2, 50 + swing(1.2, .1), 1, 1.4) + along([(-.98, YD - .05, ZB), (-.88, YD - .05, ZB)], 2, 50 - swing(1.2, .1), 1, 1.4)
            if ch: h, v = TW / 2 * .68, TH / 2 * .68; F["dot"] += [q for q in along([(-.33, YD - .05, ZT), (a, YD - .05, ZT)], 3, t, 1.1, 1)]; F["mag"] += [(q, .8, r) for q, _, r in along([(CX - h, Y - .36, ZC - v), (CX - h, Y - .36, ZC + v), (CX + h, Y - .36, ZC + v), (CX + h, Y - .36, ZC - v), (CX - h, Y - .36, ZC - v)], 18, 50 + .10 * math.sin(t * 26), 1)]
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("calm", "fills"), w("small", "cube"), w("watch", "always")), (boom, w("heavy", "heavy") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, boom, coil, calm, heavy, why, chop, small, watch, end, fin = w("start") - .12, w("boom") - .1, w("coil") - .12, w("calm"), w("heavy") - .1, w("why") - .1, w("chop") - .1, w("small") - .1, w("watch") - .1, w("end") - .12, w("end2") - .12; wide = lambda x=.4, z=2.5: (g(x, -9.0, z), g(-.04, 0, 2.05), 45); mid = lambda x=0, a=0, d=-7.8: (g(x, d, 2.45), g(a, 0, 2.03), 46)
        return [(-1, *wide(.7)), (s0, *mid(.2)), (s0 + .04, *wide(-.3)), (w("start", "connect"), *wide(.2)), (boom, *mid(.4, .15)), (w("boom", "wants"), *mid(.7, .25)), (w("boom", "socket"), *mid(-.3, -.12)), (coil, *mid(-.1)), (coil + .04, *wide(.3)), (w("coil", "many"), *mid(-.3, -.12)), (w("coil", "big"), *mid(.1, -.06)), (calm, *mid(.3)), (w("calm", "fills"), *mid(.6, .12)),
                (heavy, *wide(.4)), (w("heavy", "brick"), *mid(0, -.05)), (why, *mid(-.3, -.1)), (w("why", "iron"), *mid(-.1, -.12, -7.4)), (chop, *mid(.1, -.08)), (w("chop", "switch"), *mid(-.4, -.16, -7.2)), (small, *mid(-.2, -.10, -7.4)), (w("small", "cube"), *mid(.1, 0, -7.4)), (watch, *mid(.2, 0, -7.7)), (w("watch", "much"), *mid(.4, .10, -7.5)), (w("watch", "always"), *wide(.4)), (end, *wide(.6)), (end + .04, *wide(.7)), (fin, *wide(.4)), (fin + .04, *wide(.2)), (self.end + 2, *mid(.4))]
