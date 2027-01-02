"""The heartbeat in a watch: a cut through the skin with a blood vessel and a heart that pumps, a green lamp and a light sensor on top, a screen that shows how much light comes back, an amplifier, the sun, a chip and the number.
Green dots = light of the lamp. Yellow dots = light of the sun. The line on the screen: high = much light arrives, a dip = a beat."""
from kit import *

Y = -7.5; FY = Y - .24
LX, SX, UZ = -.92, -.20, 1.80                # lamp, sensor, the height of their faces
VZ = 1.41                                    # the middle of the blood vessel
PX0, PX1, PZ0, PZ1 = -.84, .50, 2.06, 2.58   # the screen
BEAT, WIN = .8, 2.5                          # one beat (75 a minute), seconds on the screen
NUM = "75"
SEG = {"7": "abc", "5": "afgcd"}
POOLS["grn"] = lambda: pool(110, ball(.030, sub=2), mat("#5dff8a", glow=1.3))
POOLS["sunl"] = lambda: pool(70, ball(.028, sub=2), mat("#ffd83d", glow=1.3))
POOLS["cell"] = lambda: pool(44, ball(.046, sq=(1, .7, .62), sub=2), mat("#ff5347", glow=.7))
POOLS["ln"] = lambda: pool(100, box(1, .012, 1, 0), mat("#8dffb0", glow=1.3), False)


def push(t):
    """How much more blood is in the vessel, 0..1: a quick rise and a slow fall."""
    u = (t / BEAT) % 1; return max(0, min(1, math.exp(-((u - .16) / .075) ** 2) + .42 * math.exp(-((u - .42) / .12) ** 2)))


class Movie(Film):
    USE = ("puff", "grn", "sunl", "cell", "ln"); SUN = .55
    def heart(self, q, r, m, y=0):
        b = bmesh.new(); pts = [(16 * math.sin(a) ** 3, 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) for a in [TAU * i / 48 for i in range(48)]]; rings = [[b.verts.new((x * r / 13, y + d, z * r / 13)) for x, z in pts] for d in (-.05, .05)]
        b.faces.new(rings[0]); b.faces.new(rings[1][::-1]); [b.faces.new((rings[0][i], rings[1][i], rings[1][(i + 1) % 48], rings[0][(i + 1) % 48])) for i in range(48)]; bmesh.ops.recalc_face_normals(b, faces=b.faces); q.add(b, m)
    def digits(self, par, k, z, m):
        """The number in seven-segment strokes, centred."""
        for i, ch in enumerate(NUM):
            x = (-.74 + 1.48 * i) * k
            for g in SEG[ch]:
                dx, dz, v = dict(a=(0, 1, 0), g=(0, 0, 0), d=(0, -1, 0), b=(.42, .5, 1), c=(.42, -.5, 1), f=(-.42, .5, 1), e=(-.42, -.5, 1))[g]
                par.add(box((.27 if v else .84) * k, .02, (1.0 if v else .27) * k, 0, at=(x + dx * k, 0, z + dz * k)), m)
    def build(self):
        S, c = self.S, self.c; dark, white, steel = c["dark"], c["white"], c["steel"]; S["bench"] = self.bench((0, Y), 1.35); P_ = lambda k, at=(0, 0, 0), par=None: S.setdefault(k, Part(par, at)); cu, gm = mat("#e08a45"), mat("#8c99a6"); red = mat("#ff4a3e", glow=.9); black = mat("#1a1f26"); skin = mat("#f0b48c")
        q = P_("board", (0, Y + .06, 1.175)); q.add(box(2.62, .07, 1.46, .02, at=(0, 0, .73)), mat("#1f4d58")); [q.add(box(2.74, .11, .07, .01, at=(0, 0, z)), c["wood3"]) for z in (.03, 1.47)]; [q.add(box(.07, .11, 1.48, .01, at=(x, 0, .75)), c["wood3"]) for x in (-1.34, 1.34)]
        def two(par, k, a, b): S[k + "0"], S[k + "1"] = Part(par), Part(par); S[k + "0"].add(*a); S[k + "1"].add(*b)
        # the cut through the skin, the vessel, the heart
        q = P_("sk", (0, Y - .06, 0)); q.add(box(2.50, .10, .46, .03, at=(0, 0, 1.46)), mat("#e39a78")); q.add(box(2.50, .13, .07, .02, at=(0, 0, 1.705)), skin)
        q = P_("ve", (0, Y - .13, VZ)); q.add(rod((-1.24, 0, 0), (.86, 0, 0), .075, 20), mat("#a8322e"), smooth=True)
        q = P_("he", (.98, Y - .24, 1.47)); self.heart(q, .135, red)
        # lamp and sensor; later they sit in the watch
        q = P_("la", (LX, Y - .22, UZ + .07)); q.add(box(.20, .18, .13, .02, at=(0, 0, .02)), steel); two(q.e, "ll", (ball(.066, (0, 0, -.05), (1, 1, .8), sub=3), mat("#3d6b4c")), (ball(.066, (0, 0, -.05), (1, 1, .8), sub=3), mat("#5dff8a", glow=1.5)))
        q = P_("se", (SX, Y - .22, UZ + .07)); q.add(box(.28, .18, .11, .02, at=(0, 0, .03)), mat("#3f7fa8")); two(q.e, "sl", (box(.22, .14, .04, 0, at=(0, 0, -.045)), mat("#23405e")), (box(.22, .14, .04, 0, at=(0, 0, -.045)), mat("#aef7c0", glow=1)))
        # the screen
        q = P_("pa", ((PX0 + PX1) / 2, Y - .10, (PZ0 + PZ1) / 2)); q.add(box(PX1 - PX0 + .08, .06, PZ1 - PZ0 + .06, .02), dark); q.add(box(PX1 - PX0, .02, PZ1 - PZ0 - .03, 0, at=(0, -.035, 0)), mat("#0f2c33", glow=.5))
        q = P_("w1"); pts = [(SX + .14, 1.90), (.86, 1.90), (.86, 2.34), (PX1 + .04, 2.34)]; [q.add(rod((a[0], FY + .10, a[1]), (b[0], FY + .10, b[1]), .016, 8), cu) for a, b in zip(pts, pts[1:])]
        q = P_("am", (.86, Y - .24, 2.06)); q.add(lathe([(0, -.13), (.17, -.13), (0, .17)], "z", 3), c["orange"], rot=(0, 0, P / 2)); q.add(box(.05, .03, .13, .005, at=(0, -.10, -.03)), white); q.add(box(.13, .03, .05, .005, at=(0, -.10, -.03)), white)
        q = P_("ch", (.92, Y - .24, 2.42)); q.add(box(.40, .08, .26, .02), black); [q.add(box(.05, .05, .07, 0, at=(x, 0, z)), steel) for x in (-.14, 0, .14) for z in (-.15, .15)]; q.add(ball(.02, (-.15, -.05, .08), sub=2), white)
        q = P_("nu", (.92, Y - .34, 2.42)); q.add(box(.56, .06, .34, .02), dark); q.add(box(.50, .02, .28, 0, at=(0, -.035, 0)), mat("#123a33", glow=.5)); o = S["nd"] = Part(q.e, (0, -.06, 0)); self.digits(o, .10, 0, mat("#8dffb0", glow=1.3))
        for i in (0, 1): q = P_(f"mk{i}"); q.add(box(.022, .012, PZ1 - PZ0 - .07, 0), mat("#ffcf33", glow=1.2))
        q = P_("bar"); q.add(box(1, .012, .022, 0), mat("#ffcf33", glow=1.2))
        # the sun
        q = P_("sun", (-1.08, Y - .24, 2.36)); q.add(cyl(.13, .05, "y", 36), mat("#ffcf33", glow=1.4)); [q.add(box(.07, .04, .03, 0), mat("#ffcf33", glow=1.4), at=(.19 * math.cos(a), 0, .19 * math.sin(a)), rot=(0, -a, 0)) for a in [TAU * i / 10 for i in range(10)]]
        # the watch itself on an arm
        q = P_("wa", (0, Y - .34, 1.92)); q.add(cyl(.27, 2.55, "x", 36), skin, smooth=True); q.add(ringm(.315, .25, .40, "x", 48), dark); q.add(box(.74, .18, .74, .07, at=(0, -.33, 0)), steel); q.add(box(.64, .03, .64, .04, at=(0, -.42, 0)), black); q.add(cyl(.04, .07, "x", 20, at=(.40, -.33, .12)), steel)
        o = S["wh"] = Part(q.e, (0, -.44, .15)); self.heart(o, .070, red); o = S["wn"] = Part(q.e, (0, -.46, -.12)); self.digits(o, .115, 0, mat("#8dffb0", glow=1.3))
        S["mpos"] = (-1.75, Y + 1.0, 1.0); self.mechanic(S["mpos"]); S["man"].o[-1].name = "stool"

    def motion(self): self.day = 1

    def act(self, t):
        S, w, F = self.S, self.w, self.F; W = lambda *a: w(*a) - .12
        s0, ba, bl, wv, am, su, co, lo, end, fin = (W(k) for k in "start back blood wave amp sun count loose end end2".split()); show = t < s0 or end <= t < fin; last = t >= fin; self.day = 1
        names = "sk ve he la se pa w1 am ch nu mk0 mk1 bar sun wa".split(); [S[k].show(0) for k in names]; [S[k + z].show(0) for k in ("ll", "sl") for z in "01"]; [S[k].show(1) for k in ("nd", "wn")]
        S["bench"].show(1); S["board"].show(1); [self.puff((0, Y - .6, 2.0), x, 1.9, 18) for x in (s0, end, fin)]
        if show:
            S["wa"].show(1); S["wh"].show(.85 + .35 * push(t)); S["wn"].show(1 if t > W("come", "counts") or t > s0 else 0); return
        new = lambda k, a, s: S[k].pop(t, a) if t < s else S[k].show(1)
        if last:
            S["la"].pop(t, w("end2", "lamp") - .35); S["se"].pop(t, w("end2", "sensor") - .35); S["ll1" if t > w("end2", "lamp") + .1 else "ll0"].show(1); S["sl0"].show(1); return
        pump = W("blood", "pumps"); lay = w("start", "skin") - .25; sl0, sl1 = W("loose", "slips"), W("loose", "snug"); sun0, chip, sub = W("sun", "sunlight"), w("sun", "chip") - .35, W("sun", "subtracts"); bk = W("sun", "blinks")
        b = lambda s: push(s) * ramp(s, pump, pump + .1)
        slip = lambda s: ramp(s, sl0, sl0 + .3) * (1 - ramp(s, sl1, sl1 + .3))
        sunny = lambda s: ramp(s, sun0 + .5, sun0 + 1.1) * (1 - ramp(s, sub, sub + .35)) + .9 * slip(s)
        lit = lambda s: 0 if s < ba - .1 else 1 if not bk <= s < co else int((s - bk) / .17) % 2 == 0
        # the flesh, the blood, the heart
        new("sk", s0 + .1, s0 + .7)
        if t > pump - .6:
            new("ve", pump - .5, pump); new("he", pump - .4, pump + .1)
            if t > pump + .1: S["he"].show(.90 + .28 * b(t)); S["ve"].show(1); S["ve"].e.scale = (1, 1, .85 + .75 * b(t))
            far = lambda s: .30 * s + .24 * (math.floor(s / BEAT) + ramp(s % BEAT, .04, .30))      # the cells jump with every beat
            g = ramp(t, pump - .2, pump + .4); [F["cell"].append(((.82 - v * 2.04, Y - .24, VZ + .05 * (.8 + .9 * b(t)) * math.sin(i * 2.4)), g * (.85 + .3 * b(t)) * min(1, 9 * v) * min(1, 9 * (1 - v)), (0, i, 0))) for i in range(30) for v in [(i / 30 + far(t) / 2.04) % 1]]
        # lamp and sensor: first above, then on the skin; loose = up and shaking
        up = .16 * (1 - ramp(t, lay, lay + .3)); k = slip(t); off = k * (.07 + .025 * math.sin(t * 9)); dx = k * .05 * math.sin(t * 7); new("la", w("start", "lamp") - .35, ba); new("se", w("start", "sensor") - .35, ba)
        for q, x in (("la", LX), ("se", SX)): S[q].e.location = (x + dx, Y - .22, UZ + .07 + up + off)
        S["ll1" if lit(t) else "ll0"].show(1)
        def bow(x0, x1, deep, v): return (lerp(x0, x1, v), FY - .05, lerp(UZ + off, VZ - .02, math.sin(P * v) ** .8 * deep))
        sp = .9; back = 0
        for lane, deep in ((0, .78), (1, 1.0)):
            for i in range(20):
                v = (t / sp / 1.0 + (i + .5 * lane) / 20) % 1; mid = t - max(0, v - .5) * sp
                if not lit(t - v * sp): continue
                eat = .30 + .62 * b(mid); keep = ((i * 7 + lane * 3) % 20) / 20 >= eat * .9 or v < .48
                if keep: F["grn"].append((bow(LX + dx, SX + dx + .04 * (lane - .5), deep, v), 1.0 if v < .5 else 1.1, (0, 0, 0)))
        S["sl1" if lit(t - sp) and t > ba + .7 else "sl0"].show(1)
        # the sun
        if t > sun0 - .3:
            if t < co + .3: S["sun"].pop(t, sun0 - .2, co)
            if k > .3: S["sun"].show(1)
            a0, a1 = sun0 + .1, co
            for i in range(26):
                v = (t * .9 + i / 26) % 1; born = t - v / .9
                if (a0 < born < a1 and t < a1 + .3) or (k > .3 and born > sl0 - .3):
                    j = i % 3; A, B, C = (-1.06, 2.20), (-.56 + .05 * j, UZ - .06), (SX - .06 + .05 * j, UZ + .0 + off)
                    p, r = (A, B) if v < .72 else (B, C); u = v / .72 if v < .72 else (v - .72) / .28; F["sunl"].append(((lerp(p[0], r[0], u), FY - .16, lerp(p[1], r[1], u)), 1, (0, 0, 0)))
        # the screen and the line
        pa = ba + .5 if t < bl else 0; new("pa", W("back", "sensor") - .5, bl); new("w1", W("back", "sensor") - .3, bl)
        big = ramp(t, w("amp", "steady") - .1, w("amp", "steady") + .6); more = ramp(t, w("amp", "big") - .25, w("amp", "big") + .45)
        H, Z = PZ1 - PZ0 - .10, PZ0 + .05
        def val(s):
            """height of the line, 0..1, for the light at the moment s"""
            q = sunny(s); d = b(s) * (1 - .85 * slip(s)); raw = .80 - .065 * d; amped = .74 - .60 * d; mid_ = lerp(raw, .62 - .065 * d, big); z = lerp(mid_, amped, more)
            return max(.02, min(.99, z + q * (.10 * math.sin(s * 5.3) + .13 * math.sin(s * 8.7 + 1) + .07 * math.sin(s * 23)) - .2 * slip(s)))
        on0 = W("back", "sensor")
        if t > on0:
            n = 64; X = [PX0 + .02 + (PX1 - PX0 - .04) * i / n for i in range(n + 1)]; T_ = [t - WIN * (1 - i / n) for i in range(n + 1)]; V = [Z + H * val(s) for s in T_]
            for i in range(n):
                if T_[i] < on0: continue
                d, h = X[i + 1] - X[i], V[i + 1] - V[i]; l = math.hypot(d, h); F["ln"].append((((X[i] + X[i + 1]) / 2, Y - .155, (V[i] + V[i + 1]) / 2), (l * 1.15, 1, .022), (0, -math.atan2(h, d), 0)))
        # one part in a hundred: two lines close together around the tiny dips
        if w("wave", "tiny") - .1 < t < am:
            S["bar"].show(1); S["bar"].e.location = (((PX0 + PX1) / 2), Y - .165, Z + H * .68); S["bar"].e.scale = (PX1 - PX0 - .06, 1, 1)
        if t >= am: new("am", w("amp", "amplifier") - .35, su)
        if t >= chip: S["ch"].pop(t, chip, w("count", "minute") - .6)
        # from dip to dip
        c0, c1 = W("count", "dip"), W("count", "minute") - .2
        if c0 < t < lo:
            # the last two dips on the screen carry a yellow mark
            last_ = math.floor((t - .25) / BEAT - .16) + .16
            for i, a in ((0, c0), (1, w("count", "dip", 1) - .05)):
                s = (last_ - 1 + i) * BEAT; x = PX1 - .02 - (t - s) / WIN * (PX1 - PX0 - .04)
                if t > a and PX0 < x < PX1: S[f"mk{i}"].show(1); S[f"mk{i}"].e.location = (x, Y - .160, (PZ0 + PZ1) / 2)
        if t >= c1 - .3: S["nu"].pop(t, c1 - .2) if t < lo else S["nu"].show(1); S["nd"].show(0 if .25 < k or (t > lo and sl0 < t < sl1 + .5) else 1)
        m_ = S["man"].e; m_.location = S["mpos"]; m_.rotation_euler.z = -.75
        self.moods(t, (.6, w("back", "sensor"), w("amp", "big"), w("sun", "subtracts"), w("count", "minute"), w("loose", "snug")), (w("wave", "tiny") - .1, w("sun", "spoils") - .1, w("loose", "lost") - .1))

    def shots(self):
        w = self.w; g = lambda x, y, z: (x, Y + y, z); s0, ba, bl, wv, am, su, co, lo, end, fin = (w(k) - .12 for k in "start back blood wave amp sun count loose end end2".split()); mid = lambda x=0, d=-8.0, z=2.02: (g(x, d, 2.45), g(-.04, 0, z), 46)
        return [(-1, *mid(.3, -8.5)), (s0, *mid(0, -7.8)), (s0 + .04, *mid(-.3, -8.5)), (w("start", "skin"), *mid(.1, -7.8)), (ba, *mid(.2, -8.1)), (w("back", "sensor"), *mid(0, -7.6)), (bl, *mid(-.2, -8.1)), (w("blood", "less"), *mid(0, -7.5)), (wv, *mid(.2, -8.0)), (w("wave", "tiny"), *mid(0, -7.4)), (am, *mid(.2, -8.1)), (w("amp", "big"), *mid(0, -7.7)), (su, *mid(-.1, -8.1)), (w("sun", "chip"), *mid(.1, -7.7)),
                (co, *mid(-.2, -8.1)), (w("count", "minute"), *mid(0, -7.6)), (lo, *mid(.1, -8.1)), (w("loose", "snug"), *mid(.3, -7.8)), (end, *mid(0, -7.9)), (end + .04, *mid(.2, -8.4)), (fin, *mid(.3, -8.1)), (fin + .04, *mid(-.2, -8.4)), (self.end + 2, *mid(.2, -7.7))]
