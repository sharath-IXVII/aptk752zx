"""The capacitor, a bucket for electricity: a battery that is too weak for a flash, two metal plates that never touch, electrons that wait, a switch, two foils rolled into a can, a camera. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a bucket for electricity!", .35),
 ("start", "Take a battery and a lamp. It glows. Pull the battery out, and it's dark at once!", .35),
 ("need", "And a camera flash needs a huge push. This little battery can't do that!", .4),
 ("plate", "So let's collect it first. Take two metal plates, very close, but they never touch.", .35),
 ("fill", "Now the battery pushes electrons onto one plate, and pulls them off the other. They want to get across, but they can't!", .4),
 ("stay", "Take the battery away. They stay! That is a capacitor.", .4),
 ("fire", "Now close the switch. They all rush through the lamp, at once!", .5),
 ("big", "Want more? Bigger plates hold more.", .3),
 ("roll", "So take two long foils, with paper between them, and roll them up. Put them into a little can!", .4),
 ("cam", "In a camera, the battery takes seconds to fill it. Then, click! It's empty in a thousandth of a second.", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a battery and a lamp.", .9),
]
YELLOW = set("bucket electricity battery lamp glows dark flash huge collect metal plates never electrons across away stay capacitor switch rush bigger foils paper roll can camera fill click empty thousandth".split())
MODEL = "capacitor"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a)
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    a, b = w("fill", "electrons"), w("fill", "across"); f, c = w("cam", "takes"), w("cam", "click")
    return [(w("come", "bucket") - .1, e.ding(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "battery") - .2, e.clank(), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "glows") - .1, e.ding(), .9), (w("start", "pull") - .1, e.whoosh(.4), .8), (w("start", "dark") - .15, e.thud(), .7),
            (w("need", "flash") - .3, e.pop(), 1), (w("need", "huge") - .1, e.sweep(200, 90, .5, 5) * .4, 1), (w("need", "little") - .1, e.zap(), .25), (w("plate") - .1, e.whoosh(.5), .8), (w("plate", "metal") - .2, e.clank(), 1), (w("plate", "close") - .1, tick(), 1.3), (w("plate", "never") - .1, e.pop(), .7),
            *[(a - .1 + i * span(a, b) / 14, tick(), .75) for i in range(14)], (w("fill", "across") - .1, e.zap(), .3), (w("stay", "away") - .3, e.whoosh(.5), .9), (w("stay", "stay") - .1, e.ding(), .9), (w("stay", "capacitor") - .1, e.pop(), .8),
            (w("fire", "switch") - .1, e.clank(), .9), (w("fire", "rush") - .15, e.whoosh(.6), 1), (w("fire", "rush") + .15, e.zap(), .8), (w("fire", "rush") + .2, e.ding(), 1), (w("big", "bigger") - .1, e.sweep(160, 420, .5, 3) * .35, 1), *[(w("big", "hold") - .1 + .07 * i, tick(), .7) for i in range(9)],
            (w("roll") - .1, e.whoosh(.5), .8), (w("roll", "foils") - .2, e.clank(), .7), (w("roll", "paper") - .1, e.hiss(.35), .4), (w("roll", "roll") - .1, e.whoosh(1.1), .8), (w("roll", "can") - .2, e.thud(), 1), (w("roll", "can") - .1, e.ding(), .7),
            (w("cam", "camera") - .3, e.pop(), 1), *[(f + i * max(.2, (c - .2 - f) / 5), note(392 * 1.19 ** i), .7) for i in range(5)], (c - .05, tick(), 2), (c, e.thud(), .9), (c, e.zap(), 1), (c + .03, e.hiss(.7), .7),
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "battery") - .1, e.pop(), .9), (w("end2", "lamp") - .1, e.ding(), .9)]
