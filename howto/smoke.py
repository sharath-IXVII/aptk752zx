"""The smoke detector: a lamp and a sensor in a dark box, first face to face, then around the corner, grains of smoke that throw the light in every direction, a transistor and a siren, an insect, a chip that looks three times, a battery, the detector on the ceiling over a bed.
Yellow dots = light. Grey balls = grains of smoke. The glass tube shows how much light the sensor sees."""
from kit import *
from train import _cloud

Y = -7.5; FY = Y - .24
LX, LZ = -1.00, 1.98                        # the lamp, it shines to the right
SA, SB = (.14, 1.98), (-.20, 1.44)          # the sensor: opposite the lamp, and around the corner
POOLS["dot"] = lambda: pool(150, ball(.030, sub=2), mat("#ffe14a", glow=1.3))
POOLS["gr"] = lambda: pool(46, ball(.040, sub=2), mat("#c3c9cc", glow=.45))
POOLS["smoke"] = lambda: pool(40, _cloud(), mat("#b4b9c0", glow=.75), ink=True)
POOLS["red"] = lambda: pool(40, ball(.034, sub=2), mat("#ff6a5a", glow=1.25))
GR = [(-.66, 2.02), (-.46, 1.94), (-.27, 2.03), (-.09, 1.95)]      # the grains that stand in the light


class Movie(Film):
    USE = ("puff", "dot", "gr", "red", "smoke"); SUN = .55
    def build(self):
        S, c = self.S, self.c; dark, light, brass, white, orange, steel = (c[k] for k in "dark light brass white orange steel".split()); S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu, gm = mat("#e08a45"), mat("#8c99a6"); red = mat("#ff4a36", glow=1.3); black = mat("#1a1f26")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        # the dark box, open in front, with slots at the top where the smoke comes in
        q = P_("bx", (-.46, Y - .08, 1.90)); q.add(box(1.52, .05, 1.12, .01), black); [q.add(box(.05, .34, 1.12, .01, at=(x, -.10, 0)), dark) for x in (-.76, .76)]; q.add(box(1.52, .34, .05, .01, at=(0, -.10, -.56)), dark); [q.add(box(.24, .34, .05, .01, at=(x, -.10, .56)), dark) for x in (-.62, -.21, .21, .62)]
        def two(par, k, a, b): S[k + "0"], S[k + "1"] = Part(par), Part(par); S[k + "0"].add(*a); S[k + "1"].add(*b)
        q = P_("la", (LX, Y - .24, LZ)); q.add(box(.16, .16, .16, .02, at=(-.02, 0, 0)), steel); two(q.e, "ll", (ball(.065, (.08, 0, 0), sub=3), gm), (ball(.065, (.08, 0, 0), sub=3), mat("#ffe680", glow=1.6)))
        q = P_("se", (*[SA[0]], Y - .24, SA[1])); q.add(box(.10, .18, .26, .02, at=(.05, 0, 0)), mat("#3f7fa8")); q.add(box(.03, .13, .20, .01, at=(-.01, 0, 0)), mat("#0f2c44")); two(q.e, "sl", (box(.02, .10, .16, 0, at=(-.03, 0, 0)), mat("#23405e")), (box(.02, .10, .16, 0, at=(-.03, 0, 0)), mat("#ffe14a", glow=1.1)))
        # the glass tube: how much light arrives
        q = P_("tb", (.50, Y - .20, 1.40)); q.add(box(.17, .03, .76, .01, at=(0, .02, .38)), mat("#dff4f7")); o = S["lv"] = Part(q.e, (0, -.01, .02)); o.add(box(.11, .03, .72, 0, at=(0, 0, .36)), mat("#ffcf33", glow=.9))
        # transistor, siren
        q = P_("tr", (.84, Y - .22, 1.66)); q.add(box(.20, .14, .22, .03), dark); [q.add(rod((x, 0, -.11), (x, 0, -.27), .016, 8), steel) for x in (-.06, 0, .06)]
        q = P_("si", (1.02, Y - .24, 2.20)); q.add(cyl(.16, .10, "y", 40), dark); [q.add(ringm(r, r - .018, .02, "y", 36, at=(0, -.055, 0)), white) for r in (.05, .095, .14)]; S["wv"] = []
        for r in (.22, .29): o = Part(q.e, (0, -.05, 0)); [o.add(tube([Vector((s * r * math.cos(a), 0, r * math.sin(a))) for a in [-.7 + 1.4 * i / 12 for i in range(13)]], .016, 8), red, smooth=True) for s in (-1, 1)]; S["wv"].append(o)
        q = P_("w1"); [q.add(rod((a[0], FY + .06, a[1]), (b[0], FY + .06, b[1]), .016, 8), cu) for a, b in zip([(SB[0], 1.36), (SB[0], 1.24), (.66, 1.24), (.66, 1.66), (.74, 1.66)], [(SB[0], 1.24), (.66, 1.24), (.66, 1.66), (.74, 1.66)])]; q.add(rod((.94, FY + .06, 1.66), (1.02, FY + .06, 1.66), .016, 8), cu); q.add(rod((1.02, FY + .06, 1.66), (1.02, FY + .06, 2.05), .016, 8), cu)
        # an insect
        q = P_("fly", (-.3, Y - .36, 1.98)); q.add(ball(.055, sq=(1.5, 1, 1), sub=3), mat("#e08a2c", glow=.5)); q.add(ball(.038, (.085, 0, .01), sub=3), mat("#ffcf6a", glow=.6)); S["wg"] = []
        for s in (-1, 1): o = Part(q.e, (-.01, -.02, .03)); o.add(ball(.07, (s * .035 - .02, 0, .065), (.55, .2, 1.1), sub=3), mat("#dff4f7", glow=.8)); S["wg"].append(o)
        # the chip with three small lamps
        q = P_("ch", (.84, Y - .24, 1.62)); q.add(box(.42, .08, .26, .02), dark); [q.add(box(.04, .05, .06, 0, at=(x, 0, z)), steel) for x in (-.14, 0, .14) for z in (-.15, .15)]; S["c3"] = []
        for i in range(3): two(q.e, f"k{i}", (ball(.040, (-.12 + .12 * i, -.05, 0), sub=3), gm), (ball(.040, (-.12 + .12 * i, -.05, 0), sub=3), red))
        q = P_("bt", (.84, Y - .24, 1.33)); q.add(box(.36, .14, .20, .03), mat("#3a4048")); q.add(box(.05, .08, .08, .01, at=(.20, 0, 0)), steel); q.add(box(.29, .02, .12, 0, at=(0, -.075, 0)), mat("#4fd06a", glow=.8))
        # the bedroom: the detector on the ceiling, a bed with a sleeper, a thing that smokes
        q = P_("de", (-.10, Y - .30, 2.50)); q.add(cyl(.30, .07, "z", 48, at=(0, 0, .06)), white); q.add(cyl(.23, .08, "z", 48), mat("#e9e4d8")); [q.add(box(.05, .02, .035, 0, at=(.215 * math.sin(a), -.215 * math.cos(a), 0), ), dark) for a in (-.9, -.45, .45, .9)]; two(q.e, "dl", (ball(.032, (0, -.225, 0), sub=3), gm), (ball(.032, (0, -.225, 0), sub=3), red)); q.add(cyl(.05, .03, "z", 24, at=(0, -.06, -.05)), mat("#4f9be8")); S["dw"] = []
        for r in (.36, .45): o = Part(q.e, (0, -.10, 0)); [o.add(tube([Vector((s * r * math.cos(a), 0, r * math.sin(a))) for a in [-.75 + 1.0 * i / 12 for i in range(13)]], .018, 8), red, smooth=True) for s in (-1, 1)]; S["dw"].append(o)
        q = P_("bed", (.55, Y - .34, 1.18)); q.add(box(1.16, .46, .16, .02, at=(0, 0, .16)), c["wood3"]); q.add(box(.07, .48, .46, .01, at=(.58, 0, .25)), c["wood2"]); q.add(box(1.08, .44, .12, .03, at=(0, 0, .30)), white); q.add(box(.28, .36, .10, .04, at=(.38, 0, .40)), mat("#8fd3ff")); q.add(ball(.13, (.36, -.04, .50), sub=3), mat("#f0b48c")); q.add(ball(.135, (.385, -.02, .535), (1, 1, .8), sub=3), mat("#4a2f22")); q.add(box(.72, .45, .16, .06, at=(-.16, 0, .42)), mat("#d9584a"))
        q = P_("fi", (-.86, Y - .34, 1.18)); q.add(box(.42, .36, .30, .02, at=(0, 0, .15)), c["wood3"]); q.add(cyl(.12, .05, "z", 28, at=(0, 0, .33)), steel); q.add(box(.20, .07, .035, .01, at=(.02, -.02, .375)), mat("#5a2f22")); q.add(ball(.035, (-.08, -.03, .385), sub=3), mat("#ff7a2c", glow=1.4))
        q = P_("fg", (-.10, Y - .40, 2.05)); q.add(cyl(.028, 1.25, "z", 20, at=(0, 0, -.40)), c["wood3"]); q.add(ball(.034, (0, 0, .225), sub=3), mat("#d9584a"))
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F
        s0, fa, co, sm, am, tr, sa, te, end, fin = (w(k) - .12 for k in "start face corner smoke amp trick save test end end2".split()); room = t < s0 or te <= t < fin; last = t >= fin; self.day = 1
        names = "bx la se tb tr si w1 fly ch bt de bed fi fg".split(); [S[k].show(0) for k in names]; subs = ["ll", "sl", "dl", "k0", "k1", "k2"]; [S[k + z].show(0) for k in subs for z in "01"]; [o.show(0) for o in S["wv"] + S["dw"]]; S["lv"].show(1); [o.show(1) for o in S["wg"]]
        S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, te, end, fin)]
        def ray(a, b, g, sp=1.3, n=None, k=1, pl="dot"):
            """dots from a to b; g(s) = is the lamp on at the moment s"""
            d = math.dist(a, b); n = n or max(2, int(d / .12))
            for i in range(n):
                v = (t * sp / d + i / n) % 1; q = g(t - v * d / sp)
                if q > .05: F[pl].append(((lerp(a[0], b[0], v), FY - .08, lerp(a[1], b[1], v)), q * k, (0, 0, 0)))
        def grains(a, b, k=1):
            """smoke that falls in through the slots and floats in the box; a = it comes, b = it leaves"""
            p, o = ramp(t, a, a + 1.3), ramp(t, b, b + .6)
            if p <= 0 or o >= 1: return
            for i in range(26): x = -1.05 + 1.15 * ((i * .7549 + .2) % 1) + .03 * math.sin(t * 1.3 + i); z = 1.50 + .82 * ((i * .5698 + .1) % 1) + .03 * math.cos(t * 1.1 + i * 2); F["gr"].append(((x, FY - .02, lerp(2.62, z, p) + .5 * o), (.6 + .5 * ((i * .27) % 1)) * k * (1 - o), (0, 0, 0)))
            for i, (x, z) in enumerate(GR): F["gr"].append(((x + .012 * math.sin(t * 2 + i), FY - .06, lerp(2.62, z, p) + .5 * o), 1.25 * (1 - o), (0, 0, 0)))
        if room:
            [S[k].show(1) for k in ("de", "bed")]; fire = not te <= t < end; S["fi"].show(1 if fire else 0)
            if fire:
                F["smoke"] += [((-.86 + .76 * max(0, v - .25) / .75 + .05 * math.sin(t * 2 + i * 1.7), Y - .40, 1.62 + .78 * min(1, v * 1.25)), (.17 + .20 * v) * min(1, 8 * v) * min(1, 6 * (1 - v)), (0, 0, i)) for i in range(16) for v in [(t * .32 + i / 16) % 1]]; on = t > w("come", "sleep") - .2 if t < s0 else True
            else:
                p = w("test", "press") - .1; S["fg"].show(1); u = ramp(t, p - .4, p) * (1 - .25 * ramp(t, p + 1.2, p + 1.6)); S["fg"].e.location.z = 1.90 + .30 * u; on = p + .1 < t < p + 1.3 or w("test", "works") - .3 < t
            S["dl1" if on else "dl0"].show(1); on and [o.show(1 if math.sin(t * 20 - i * 1.6) > -.2 else 0) for i, o in enumerate(S["dw"])]
        elif last: S["la"].pop(t, w("end2", "lamp") - .35); S["se"].pop(t, w("end2", "sensor") - .35); S["se"].e.location = (SA[0], Y - .24, SA[1]); S["se"].e.rotation_euler.y = 0; g = lambda s: 1 if s > w("end2", "sensor") + .1 else 0; S["ll1" if g(t) else "ll0"].show(1); S["sl1" if g(t - .8) else "sl0"].show(1); ray((LX + .14, LZ), (SA[0] - .04, SA[1]), g, 1.6)
        else:
            new = lambda k, a, s: S[k].pop(t, a) if t < s else S[k].show(1)
            new("la", w("start", "lamp") - .35, fa); new("se", w("start", "sensor") - .35, fa); new("bx", w("start", "box") - .4, fa)
            tn = w("corner", "turn") - .15; m = ramp(t, tn, tn + .9); S["se"].e.location = (lerp(SA[0], SB[0], m) + .10 * math.sin(P * m), Y - .24, lerp(SA[1], SB[1], m)); S["se"].e.rotation_euler.y = P / 2 * m       # the eye looks up after the turn
            lon = fa + .1; fl = w("save", "flashes") - .2
            def g(s):
                if s < lon: return 0
                if s < fl: return 1
                return 1 if (s - fl) % 1.5 < .22 else 0
            S["ll1" if g(t) else "ll0"].show(1); new("tb", fa + .3, co)
            f0, f9 = w("face", "smoke") - .3, tn - .1; g0 = w("smoke", "smoke") - .3; g9 = tr; h0 = w("trick", "chip") + .2; h9 = sa - .1; direct = t < tn
            e1 = SA[0] - .05 if direct else .24; thin = ramp(t, f0 + .7, f0 + 1.5) if direct else 0
            ray((LX + .14, LZ), (e1, LZ), g, 1.6, k=1 - .25 * thin)
            grains(f0, f9, .7); grains(g0, g9); grains(h0, h9); hit = 0
            bug0, bug1 = w("trick", "insect") - .4, w("trick", "chip") - .1
            if bug0 < t < bug1 + .5: k = ramp(t, bug0, bug0 + .5); o = ramp(t, bug1, bug1 + .5); S["fly"].show(1); S["fly"].e.location = (lerp(-.8, -.30, k) + .7 * o + .03 * math.sin(t * 9), Y - .36, lerp(2.60, 1.98, k) + .62 * o + .02 * math.sin(t * 13)); S["fly"].e.rotation_euler.y = .2 * math.sin(t * 7); [setattr(o_.e, "rotation_euler", (0, s * (.5 + .5 * math.sin(t * 60)), 0)) for s, o_ in zip((-1, 1), S["wg"])]
            tq = (SB[0], SB[1] + .06)
            for a, b, src in ((w("smoke", "throw") - .3, g9, GR), (bug0 + .5, bug1, [(-.30, 1.98)]), (h0 + .9, h9, GR)):
                if a < t < b:
                    hit = max(hit, ramp(t, a + .4, a + .9) * (1 if len(src) > 1 else .8)); G = lambda s, a=a: g(s) if s > a else 0
                    for j, (x, z) in enumerate(src):
                        for i in range(6): an = TAU * (i + .17 * j) / 6 + .3; d = min(.42, .46); ray((x, z), (x + d * math.cos(an), z + d * math.sin(an)), G, 1.1, 2, .75)
                        ray((x, z), tq, G, 1.1, 4, 1.05)
            lev = (1 - .12 * thin) * ramp(t, fa + .5, fa + .9) if direct else max(0, 1 - 2.2 * m) if m < 1 else .62 * hit * (1 if t < fl else max(g(t - .15), .15))
            S["lv"].e.scale = (1, 1, max(.015, lev)); S["sl1" if lev > .2 else "sl0"].show(1)
            S["tb"].show(0) if t >= am else None
            if t >= am:
                a1, a2, a3 = w("amp", "current") - .2, w("amp", "transistor") - .35, w("amp", "big") - .1; S["w1"].show(1 if t > a1 - .1 else 0); new("si", w("amp", "siren") - .5, tr); cz = w("trick", "chip") - .35
                S["tr"].pop(t, a2, cz - .1) if t < cz + .3 else None
                if t >= cz: S["ch"].pop(t, cz)
                P1 = [(SB[0], 1.24), (.66, 1.24), (.66, 1.66), (.74, 1.66)]; L = [0, .86, 1.28, 1.36]
                if hit > .1 and t > a1 and t < fl:
                    for i in range(9): u = (t * .9 + i * 1.36 / 9) % 1.36; j = 0 if u < .86 else 1 if u < 1.28 else 2; v = (u - L[j]) / (L[j + 1] - L[j]); F["red"].append(((lerp(P1[j][0], P1[j + 1][0], v), FY - .01, lerp(P1[j][1], P1[j + 1][1], v)), .75, (0, 0, 0)))
                n = 0
                if t >= cz:
                    q0 = w("trick", "again") - .15; n = 0 if t < q0 else min(3, 1 + int((t - q0) / .35)); n = n if t < fl else 0; [S[f"k{i}{1 if i < n else 0}"].show(1 if t > cz + .25 else 0) for i in range(3)]
                cry = (a3 + .25 < t < tr and hit > .1) or (t >= cz and n == 3 and w("trick", "screams") - .3 < t < sa)
                if cry: F["red"] += [((1.02, FY - .01, lerp(1.70, 2.04, v)), 1.7, (0, 0, 0)) for v in [(t * 2 + i / 4) % 1 for i in range(4)]]; [o.show(1 if math.sin(t * 20 - i * 1.6) > -.2 else 0) for i, o in enumerate(S["wv"])]
                if t >= sa: S["bt"].pop(t, w("save", "battery") - .35)
        m_ = S["man"].e; m_.location = S["mpos"]; m_.rotation_euler.z = -.75
        self.moods(t, (.6, w("smoke", "lands"), w("amp", "screams"), w("save", "years"), w("test", "works")), (w("face", "notices") - .1, w("corner", "nothing") - .1, w("trick", "insect") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, fa, co, sm, am, tr, sa, te, end, fin = (w(k) - .12 for k in "start face corner smoke amp trick save test end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.6)), (s0, *mid(0, -8.0)), (s0 + .04, *mid(-.3, -8.5)), (w("start", "box"), *mid(.1, -7.8)), (fa, *mid(.2, -8.1)), (w("face", "notices"), *mid(0, -7.6)), (co, *mid(-.2, -8.1)), (w("corner", "nothing"), *mid(-.1, -7.6)), (sm, *mid(.2, -8.0)), (w("smoke", "lands"), *mid(0, -7.5)), (am, *mid(.2, -8.1)), (w("amp", "screams"), *mid(0, -7.7)), (tr, *mid(-.1, -8.1)), (w("trick", "chip"), *mid(.1, -7.6)),
                (sa, *mid(-.2, -8.1)), (w("save", "years"), *mid(0, -7.7)), (te, *mid(.1, -8.1)), (te + .04, *mid(.3, -8.4)), (end, *mid(0, -7.8)), (end + .04, *mid(.2, -8.4)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.4)), (self.end + 2, *mid(.2, -7.7))]
