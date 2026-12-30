"""The bucket for electricity: battery and lamp on a board, a camera flash that stays weak, two metal plates with a gap, electrons that pile up on one of them, a switch, two foils rolled into a can.
The blue dots are electrons: they run from the battery's minus (below) to its plus. The dark rings on the upper plate are the places they have left."""
from kit import *

Y = -7.5; F_ = Y - .20; FY = F_ - .06
XB, XL = -1.02, .92                        # battery, lamp or camera; the plates stand in the middle
ZT, ZB, ZC, ZL = 2.44, 1.36, 1.90, 2.52
PZ, PH = .21, .20                          # a plate stands this far from the middle; how thick it is
SX = .43                                   # the switch
POOLS["hole"] = lambda: pool(60, ringm(.050, .028, .02, "y", 20), mat("#1c1a33"), False)
POOLS["elec"] = lambda: pool(130, ball(.040, sub=2), mat("#59c8ff", glow=1.15))
SEED = [((i % 9 + .5 + (.25 if i // 9 % 2 else -.05)) / 9.3, i // 9) for i in range(36)]


class Movie(Film):
    USE = ("puff", "hole", "elec", "spark"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, copper = (c[k] for k in "dark light brass white orange copper".split()); red, blue = mat("#ff6a4d"), mat("#4f9be8"); S["bench"] = self.bench((0, Y), 1.35); on, off = mat("#ffe98c", glow=1.4), mat("#c3cedb"); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at))
        W = lambda q, m, *p, y=Y - .05: q.add(tube([Vector((x, y, z)) for x, z in p], .026, 10), m, smooth=True)
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        q = P_("bat", (XB, Y - .10, ZC)); q.add(cyl(.17, .50, "z", 32, at=(0, 0, -.06)), dark); q.add(cyl(.172, .18, "z", 32, at=(0, 0, .26)), orange); q.add(cyl(.06, .06, "z", 20, at=(0, 0, .38)), light); q.add(cyl(.10, .05, "z", 20, at=(0, 0, -.33)), light); [q.add(box(*s, 0), white, at=(0, -.178, .26)) for s in ((.12, .012, .03), (.03, .012, .12))]; q.add(box(.12, .012, .03, 0), white, at=(0, -.176, -.20))
        q = P_("lamp", (XL, Y - .10, ZL)); q.add(cyl(.12, .16, "z", 24, at=(0, 0, .04)), brass); g = [(.10, .12), (.24, .30), (.27, .46), (.20, .62), (0, .70)]; S["on"], S["off"] = q.add(lathe(g, "z", 28), on), q.add(lathe(g, "z", 28), off)
        q = P_("rays"); [q.add(box(.20 if i % 2 else .13, .02, .034, 0), mat("#ffd93a", glow=1.25), at=(.50 * math.cos(a), 0, .50 * math.sin(a)), rot=(0, -a, 0)) for i in range(12) for a in [TAU * i / 12 + .26]]
        # wires: straight through, left half and right half
        q = P_("w0"); W(q, red, (XB, 2.28), (XB, ZT), (XL - .04, ZT), (XL - .04, ZL)); W(q, blue, (XL + .06, ZL), (XL + .06, ZB), (XB, ZB), (XB, 1.55))
        q = P_("wl"); W(q, red, (XB, 2.28), (XB, ZT), (0, ZT), (0, ZC + PZ)); W(q, blue, (XB, 1.55), (XB, ZB), (0, ZB), (0, ZC - PZ))
        q = P_("wr"); W(q, red, (0, ZT), (SX - .14, ZT)); W(q, red, (SX + .14, ZT), (XL - .04, ZT), (XL - .04, ZL)); W(q, blue, (0, ZB), (XL + .06, ZB), (XL + .06, ZL)); W(q, red, (0, ZT), (0, ZC + PZ)); W(q, blue, (0, ZB), (0, ZC - PZ))
        q = P_("sw", (SX, Y - .10, ZT)); [q.add(cyl(.05, .12, "y", 20, at=(x, 0, 0)), brass) for x in (-.14, .14)]; S["lev"] = Part(q.e, (-.14, -.07, 0)); S["lev"].add(rod((0, 0, 0), (.30, 0, 0), .030, 12), mat("#ffe14a", glow=1.05)); S["lev"].add(ball(.05, (.32, 0, 0), sub=2), red)
        # the two plates
        for k, s in (("pt", 1), ("pb", -1)): q = P_(k, (0, Y - .22, ZC + s * PZ)); q.add(box(.84, .34, PH, .015), mat("#aeb9c6", "metal")); q.add(box(.85, .345, .02, 0, at=(0, 0, -s * PH / 2)), light)
        # two foils with paper, flat on the bench, and the roll that they become
        for i, (k, m) in enumerate((("f1", copper), ("f2", white), ("f3", blue), ("f4", white))): q = P_(k); q.add(box(1, .46, .030, 0, at=(.5, 0, 0)), m)
        q = P_("spool"); S["turn"] = []
        for i in range(8): o = Part(q.e); o.add(ringm(.060 + .030 * i, .030 + .030 * i, .46, "y", 36), (copper, white, blue, white)[i % 4]); S["turn"].append(o)
        q.add(box(.03, .47, .05, 0, at=(.02, 0, 0)), dark)
        # the can: blue sleeve, silver top, a window that shows how full it is
        q = P_("can", (0, Y - .24, ZC)); q.add(cyl(.27, .70, "z", 40, bev=.03), mat("#3f7fd0")); q.add(cyl(.273, .05, "z", 40, at=(0, 0, .30)), light); q.add(box(.15, .03, .50, .01, at=(0, -.262, -.04)), dark); [q.add(rod((0, 0, s * .34), (0, 0, s * .54), .024, 8), light) for s in (-1, 1)]
        S["lv"] = [q.add(box(.11, .02, .080, .01, at=(0, -.275, -.23 + .095 * i)), mat("#59c8ff", glow=1.2)) for i in range(5)]
        # camera
        q = P_("cam", (XL - .02, Y - .36, 1.93)); q.add(box(.78, .28, .52, .04), mat("#3a3f4c")); q.add(box(.79, .285, .10, .01, at=(0, 0, .14)), mat("#e4574a")); q.add(cyl(.19, .16, "y", 36, at=(-.02, -.20, -.05)), dark); q.add(cyl(.14, .02, "y", 36, at=(-.02, -.285, -.05)), mat("#6fb4e8")); q.add(ball(.035, (-.07, -.30, .0), sub=2), white); q.add(box(.40, .22, .26, .02, at=(0, 0, .40)), mat("#3a3f4c")); S["btn"] = q.add(cyl(.05, .06, "z", 18, at=(-.29, 0, .28)), orange); S["fl0"] = q.add(box(.33, .02, .18, .01, at=(0, -.115, .40)), off); S["fl1"] = q.add(box(.33, .02, .18, .01, at=(0, -.115, .40)), on)
        q = P_("blast", (XL - .02, Y - .56, 2.34)); q.add(ball(.30, sub=3), mat("#fffbe6", glow=2.2)); [q.add(box(.55 if i % 2 else .38, .02, .05, 0), mat("#ffd93a", glow=1.25), at=(.66 * math.cos(a), 0, .66 * math.sin(a)), rot=(0, -a, 0)) for i in range(16) for a in [TAU * i / 16 + .1]]
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; self.day = 1; [setattr(n.inputs["Strength"], "default_value", .30) for n in mat("#ffd66b", glow=1.15).node_tree.nodes if n.type == "EMISSION"]
        s0, need, plate, fill, stay, fire, big, roll, cam, end, fin = (w(k) - .12 for k in "start need plate fill stay fire big roll cam end end2".split())
        tease = t < s0 or end <= t < fin; last = t >= fin; first = s0 <= t < need; foil = roll <= t < cam; plates = plate <= t < roll
        for k in "bat lamp rays w0 wl wr sw lev pt pb f1 f2 f3 f4 spool can cam blast".split(): S[k].show(0)
        S["bench"].show(1); S["board"].show(0 if foil else 1); self.puff((0, Y - .6, 2.0), s0, 1.9, 18); self.puff((0, Y - .6, 2.0), fin, 1.9, 18)
        lit, flash, dim, fullc = 0, 0, 0, None
        bl = [(XB, FY, 1.55), (XB, FY, ZB), (0, FY, ZB), (0, FY, ZC - PZ - .1)]; tl = [(0, FY, ZC + PZ + .1), (0, FY, ZT), (XB, FY, ZT), (XB, FY, 2.30)]
        rr = [(0, FY, ZC - PZ - .1), (0, FY, ZB), (XL + .06, FY, ZB), (XL + .06, FY, ZL)]; rt = [(XL - .04, FY, ZL), (XL - .04, FY, ZT), (0, FY, ZT), (0, FY, ZC + PZ + .1)]
        loop = [(XB, FY, 1.55), (XB, FY, ZB), (XL + .06, FY, ZB), (XL + .06, FY, ZL)], [(XL - .04, FY, ZL), (XL - .04, FY, ZT), (XB, FY, ZT), (XB, FY, 2.30)]
        # --- battery and lamp alone; then the camera on the weak battery
        if first or last or need <= t < plate:
            out = w("start", "pull") - .1
            if last: S["bat"].show(1); S["lamp"].show(1); S["w0"].show(1); run = True
            elif first:
                S["bat"].pop(t, w("start", "battery") - .3); S["lamp"].pop(t, w("start", "lamp") - .3); S["w0"].pop(t, w("start", "lamp") + .1); u = ramp(t, out, out + .45); S["bat"].e.location = (XB, Y - .10 - .75 * u, ZC + .10 * u); S["bat"].e.rotation_euler.y = -.35 * u; run = w("start", "glows") - .2 < t < out + .06
            else:
                S["bat"].show(1); S["bat"].e.location = (XB, Y - .10, ZC); S["bat"].e.rotation_euler.y = 0; S["w0"].show(1); S["cam"].pop(t, need + .05); run = t > w("need", "little") - .2; dim = .20 + .08 * math.sin(t * 23) if run else 0
            if last: S["bat"].e.location = (XB, Y - .10, ZC); S["bat"].e.rotation_euler.y = 0
            if run and dim == 0: lit = 1
            if run:
                n = 18 if not dim else 6
                for p in loop: F["elec"] += along(p, n, t, 1.3 if not dim else .5, 1)
            if w("need", "huge") - .2 < t < w("need", "huge") + 1.1: k = (t - w("need", "huge") + .2) / 1.3; F["spark"] += [((XL + (.5 + .5 * k) * math.cos(a), Y - .9, 2.34 + (.5 + .5 * k) * math.sin(a)), 1.5 * math.sin(P * k), (0, -a, 0)) for i in range(14) for a in [TAU * i / 14]]
        # --- two plates
        if plates:
            a = w("plate", "metal") - .3; near = w("plate", "close") - .15; dz = .26 * (1 - ramp(t, near, near + .4)); g = 1 + .50 * ramp(t, w("big", "bigger") - .15, w("big", "bigger") + .45)
            for k, s in (("pt", 1), ("pb", -1)): S[k].pop(t, a + (.12 if s < 0 else 0)); S[k].e.location = (0, Y - .22, ZC + s * (PZ + dz)); q = S[k].e.scale; S[k].e.scale = (q[0] * g, q[1], q[2])
            if w("plate", "never") - .2 < t < w("plate", "never") + 1.2: F["spark"] += [((-.36 + .18 * i, Y - .42, ZC), (.55 * abs(math.sin((t - w("plate", "never")) * 5)), 2, 2), (0, 0, 0)) for i in range(5)]
            wb = fill - .15; ta = w("stay", "away") - .3; bk = big + .05; S["wl"].pop(t, wb, ta) if t < big else S["wl"].pop(t, bk)
            if t < big: S["bat"].pop(t, wb); u = ramp(t, ta, ta + .6); S["bat"].e.location = (XB - .10 * u, Y - .10 - 1.0 * u, ZC + .3 * u); S["bat"].e.rotation_euler.y = -.5 * u; S["bat"].show(max(0, 1 - ramp(t, ta + .45, ta + .75))) if t > ta + .4 else None
            else: S["bat"].pop(t, bk); S["bat"].e.location = (XB, Y - .10, ZC); S["bat"].e.rotation_euler.y = 0
            f0, f1 = w("fill", "electrons") - .2, w("fill", "across") - .1; go = w("fire", "rush") - .15; b0, b1 = min(w("big", "hold") - .3, w("big", "bigger") + .6), roll - .1
            lev = ramp(t, f0, f1) * .5 if t < go else .5 * (1 - ramp(t, go, go + .75)) if t < b0 else ramp(t, b0, b1); lev = min(1, lev)
            if f0 < t < f1 + .2: F["elec"] += along(bl, 13, t, 1.3, 1) + along(tl, 13, t, 1.3, 1)
            if b0 < t < b1 + .2: F["elec"] += along(bl, 13, t, 2.2, 1) + along(tl, 13, t, 2.2, 1)
            try_ = w("fill", "across") - .3 < t < stay; n = lev * 36
            for i, (x, r) in enumerate(SEED):
                m = max(0, min(1, n - i)); r2 = r % 2; row = (.052 if r2 else -.052) if i < 18 else (.0 if r2 else -.0)
                if i >= 18: x = (x + (.055 if r2 else 0)) % 1
                hop = .10 * abs(math.sin(t * 7 + i * 1.7)) if try_ and r2 else 0; jx = .008 * math.sin(t * 6 + i)
                p = ((x - .5) * .78 * g + jx, Y - .22 - .19, ZC - PZ - dz + row + hop)
                if m > .01: F["elec"].append((p, m, (0, 0, 0))); F["hole"].append((((x - .5) * .78 * g, Y - .22 - .185, ZC + PZ + dz + row), m, (0, 0, 0)))
            # lamp and switch
            if fire <= t < big:
                S["lamp"].pop(t, fire); S["wr"].pop(t, fire + .05); S["sw"].pop(t, fire + .05); S["lev"].show(S["sw"].e.scale.x > .01 and 1 or 0); cl = ramp(t, w("fire", "close") - .05, w("fire", "close") + .25); S["lev"].e.rotation_euler.y = -.8 * (1 - cl)
                if go < t < go + .95: F["elec"] += along(rr, 16, t, 3.4, 1.05) + along(rt, 16, t, 3.4, 1.05)
                lit = ramp(t, go + .1, go + .2) * (1 - ramp(t, go + .75, go + 1.15)) * 1.55
        # --- two foils become a roll, the roll goes into a can
        if foil:
            a = w("roll", "foils") - .3; pa = w("roll", "paper") - .2; r0 = w("roll", "roll") - .1; r1 = max(r0 + .75, w("roll", "put") - .05); cn = max(w("roll", "can") - .25, r1 + .22); u = ramp(t, r0, r1); y = Y - .35; x0 = lerp(-1.18, .02, u); open_ = .11 * (1 - ramp(t, r0 - .35, r0)); R_ = .06 + .24 * math.sqrt(u) * 1.0; base = 1.42
            if t < cn + .2:
                for i, (k, st) in enumerate((("f1", a), ("f2", pa), ("f3", a + .2), ("f4", pa + .15))):
                    S[k].pop(t, st); q = S[k].e.scale; L_ = 2.36 * (1 - u); S[k].e.scale = (max(.001, L_) * q[0], q[1], q[2]); S[k].e.location = (lerp(-1.18, .30, u), y, base + i * (.032 + open_)); 
                    if u > .985: S[k].show(0)
                if t > r0 - .1:
                    S["spool"].show(1); S["spool"].e.location = (x0, y, base + R_ + .02); S["spool"].e.rotation_euler.y = TAU * 3.2 * u
                    for i, o in enumerate(S["turn"]): o.show(max(0, min(1, (u ** .5) * 8.4 - i + .3)))
                if t > r1: k = ramp(t, r1, cn); S["spool"].e.location = (.02 * (1 - k), y, lerp(base + R_ + .02, ZC, k)); S["spool"].e.rotation_euler.x = P / 2 * k
            self.puff((0, Y - .7, ZC), cn, 1.1, 14); S["can"].pop(t, cn); S["can"].e.location = (0, Y - .35, ZC); fullc = 0
        # --- camera
        if tease or cam <= t < end:
            if tease: T = 1.7; v = ((t if t < s0 else t - end) + (.45 if t < s0 else .9)) % T; fullc = min(5, 5.6 * v / (T - .35)) if v < T - .3 else 0; flash = max(0, 1 - (v - (T - .3)) / .3) if v >= T - .3 else 0; [S[k].show(1) for k in ("bat", "wl", "can", "cam", "wr", "sw", "lev")]; S["lev"].e.rotation_euler.y = 0 if flash else -.8
            else:
                a, ck = w("cam", "takes") - .1, w("cam", "click") - .02; S["can"].show(1); S["cam"].pop(t, w("cam", "camera") - .35); S["bat"].pop(t, w("cam", "battery") - .3); S["wl"].pop(t, w("cam", "battery") - .1); S["wr"].pop(t, w("cam", "camera")); S["sw"].pop(t, w("cam", "camera")); S["lev"].show(1 if S["sw"].e.scale.x > .01 else 0)
                fullc = min(5, 5.2 * (t - a) / (ck - .15 - a)) if a < t < ck else 0; flash = max(0, 1 - (t - ck) / .55) if t >= ck else 0; S["lev"].e.rotation_euler.y = 0 if ck - .05 < t < ck + .6 else -.8; S["btn"].location.z = -.03 if ck - .1 < t < ck + .3 else 0
            S["bat"].e.location = (XB, Y - .10, ZC); S["bat"].e.rotation_euler.y = 0; S["can"].e.location = (0, Y - .24, ZC)
            if 0 < (fullc or 0) < 5: F["elec"] += along(bl, 13, t, 1.1, 1) + along(tl, 13, t, 1.1, 1)
            if flash > .3: F["elec"] += along(rr[:3] + [(XL + .06, FY, 1.75)], 12, t, 4, 1)
        for i, o in enumerate(S["lv"]): o.hide_render = not (S["can"].e.scale.x > .01 and (fullc or 0) >= i + .8)
        # light
        lon = lit > .03 and S["lamp"].e.scale.x > .01; S["on"].hide_render, S["off"].hide_render = not lon, bool(lon) or S["lamp"].e.scale.x < .01; S["rays"].show(0)
        if lon: S["rays"].show((.92 + .08 * math.sin(t * 9)) * max(.3, lit)); S["rays"].e.location = (XL, Y - .12, ZL + .42)
        cv = S["cam"].e.scale.x > .01; S["fl1"].hide_render = not (cv and (flash > 0 or dim)); S["fl0"].hide_render = not cv or not S["fl1"].hide_render
        if dim: S["rays"].show(.45 + dim); S["rays"].e.location = (XL - .02, Y - .55, 2.33)
        if flash: S["blast"].show(1.25 * flash ** .6)
        m = S["man"].e; m.location = S["mpos"]; m.rotation_euler.z = -.75
        self.moods(t, (.6, w("start", "glows"), w("stay", "stay"), w("fire", "rush"), w("roll", "can"), w("cam", "click")), (w("start", "dark") - .1, w("need", "little") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, need, plate, fill, stay, fire, big, roll, cam, end, fin = (w(k) - .12 for k in "start need plate fill stay fire big roll cam end end2".split()); wide = lambda x=.5, z=2.5: (g(x, -9.2, z), g(-.10, 0, 2.16), 45); right = lambda x=.9: (g(x, -7.8, 2.5), g(.26, 0, 2.14), 46); mid = lambda x=0, d=-7.8: (g(x, d, 2.45), g(0, 0, 2.03), 46)
        return [(-1, *wide(.8)), (s0, *wide(.4)), (s0 + .04, *wide(-.3)), (w("start", "pull"), *wide(.1)), (need, *wide(.3)), (w("need", "huge"), *right(.6)), (w("need", "little"), *wide(.2)), (plate, *wide(.4)), (plate + .04, *mid(.3)), (w("plate", "close"), *mid(0, -7.0)), (fill, *mid(-.2, -7.6)), (w("fill", "across"), *mid(.1, -6.6)), (stay, *mid(.2, -7.2)), (w("stay", "stay"), *mid(.2, -7.0)),
                (fire, *wide(.2)), (w("fire", "rush"), *wide(.5)), (big, *mid(.3, -8.2)), (w("big", "hold"), *mid(-.1, -7.6)), (roll, *mid(-.2, -7.8)), (roll + .04, g(.3, -7.8, 2.9), g(0, 0, 1.90), 46), (w("roll", "roll"), g(0, -7.6, 2.7), g(0, 0, 1.90), 46), (cam, *mid(.2)), (cam + .04, *wide(.2)), (w("cam", "takes"), *wide(.1)), (w("cam", "click"), *right(.5)), (end, *right(.8)), (end + .04, *wide(.8)), (fin, *wide(.5)), (fin + .04, *wide(.2)), (self.end + 2, g(.5, -8.0, 2.4), g(-.05, 0, 2.18), 46)]
