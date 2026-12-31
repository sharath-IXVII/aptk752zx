"""How a touch screen feels a finger: two metal strips with glass between them, electrons that gather, a finger that pulls some of it away, a chip that notices, a grid of strips, a swipe, a glove, a phone. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's make a glass that feels your finger!", .4),
 ("start", "Take two metal strips, with thin glass between them. They never touch.", .35),
 ("fill", "Add a battery. Electrons gather on one strip. They want to get to the other one, but they can't.", .35),
 ("fing", "Now bring your finger close. Your body is full of salty water, so it conducts too! It pulls some of that electricity to itself.", .35),
 ("chip", "A chip counts what is left. Suddenly, some is missing. So somebody is here!", .4),
 ("grid", "But where? Lay many strips across, and many strips down. Every crossing can feel.", .35),
 ("scan", "The chip asks them all, one by one, a hundred times every second. This one is weak. Here is the finger!", .4),
 ("swipe", "Move the finger, and the weak spot moves along. That is a swipe!", .4),
 ("glove", "And with a thick glove? Too far away. Nothing happens.", .4),
 ("phone", "Now make the strips so thin that nobody can see them, and put a picture behind. That is your phone!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just two metal strips.", .9),
]
YELLOW = set("glass feels finger metal strips never battery electrons gather body salty water conducts pulls chip counts missing across down crossing hundred weak swipe glove nothing thin picture phone here two".split())
MODEL = "touch"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    a = w("scan", "asks") - .1; b = w("scan", "weak") - .3
    return [(w("come", "feels") - .1, note(784), 1), (w("come", "finger") - .1, note(1046), 1.1), (w("start") - .1, e.whoosh(.5), .8), (w("start", "metal") - .3, e.clank(), .9), (w("start", "glass") - .2, e.ding(), .7), (w("fill", "battery") - .2, e.clank(), .8), (w("fill", "electrons") - .1, e.zap(), .5), (w("fill", "electrons") + .2, e.sweep(300, 800, .7, 2) * .3, .8),
            (w("fing", "finger") - .3, e.whoosh(.5), .7), (w("fing", "finger") + .1, e.pop(), 1), (w("fing", "conducts") - .1, e.zap(), .4), (w("fing", "pulls") - .1, e.sweep(400, 900, .5, 3) * .3, .9), (w("chip", "chip") - .2, e.clank(), .8), (w("chip", "missing") - .1, note(392), 1.2), (w("chip", "here") - .1, note(1046), 1.2), (w("chip", "here"), e.ding(), .7),
            (w("grid") - .1, e.whoosh(.5), .8), *[(w("grid", "across") - .3 + .07 * i, note(523 + 60 * i), .7) for i in range(7)], *[(w("grid", "down") - .3 + .07 * i, note(659 + 60 * i), .7) for i in range(6)], (w("grid", "crossing") - .1, e.ding(), .8),
            *[(a + i * .11, tick(), .7) for i in range(int((b - a) / .11))], (w("scan", "weak") - .1, note(392), 1.2), (w("scan", "here") - .1, e.ding(), 1.1), (w("swipe", "move") - .1, e.sweep(400, 1100, .9, 1.2) * .3, .9), (w("swipe", "swipe") - .1, e.whoosh(.4), 1), (w("glove", "glove") - .3, e.thud(), .7), (w("glove", "nothing") - .1, e.sweep(500, 200, .5, 4) * .3, .9),
            (w("phone") - .1, e.whoosh(.5), .7), (w("phone", "thin") - .1, e.hiss(.6), .6), (w("phone", "picture") - .2, e.pop(), 1), (w("phone", "phone") - .1, e.ding(), 1.1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "metal") - .1, e.clank(), 1)]
