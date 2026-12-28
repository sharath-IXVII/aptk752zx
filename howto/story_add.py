"""How a computer adds with only 0 and 1: two lamps, two switches in a row (carry) and the staircase circuit (sum), then boxes side by side. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a machine that adds!", .35),
 ("lamp", "Take one lamp and one switch. Off means zero, on means one. A computer has nothing else!", .3),
 ("two", "Then how does it write two? Add a second lamp, and this one counts as two.", .35),
 ("carry", "So what is one plus one? The right lamp goes off, and the left lamp comes on. Just like nine plus one, you carry one over.", .35),
 ("who", "But who decides that? Two switches in a row! The left lamp lights only when both are pressed.", .35),
 ("stair", "And the right lamp? That is the staircase trick. One switch turns it on, and the other turns it off.", .35),
 ("try", "Try it! One plus zero is one. Zero plus one is one. And one plus one is two!", .4),
 ("big", "For big numbers, put these boxes side by side. Five plus three! Each box hands its carry to the next, and out comes eight!", .4),
 ("chip", "In your phone, every switch is a tiny transistor. So it adds billions of times in one second!", .4),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a lamp and a switch.", .9),
]
YELLOW = set("adds lamp switch zero one nothing two second right off left carry decides both staircase trick on boxes five three hands eight transistor billions".split())
MODEL = "add"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def tick(): t = e.T(.06); return .55 * e.bp(e.noise(.06), 1200, 5000) * np.exp(-t * 80)
    def note(f): t = e.T(.5); return .22 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)
    p = [w("try", "plus", n) for n in range(3)]
    return [(w("come", "adds") - .1, e.ding(), .8), (w("lamp") - .1, e.whoosh(.5), .8), (w("lamp", "lamp") - .2, e.pop(), 1), (w("lamp", "switch") - .2, e.clank(), .7), (w("lamp", "on") - .1, tick(), 1.2), (w("lamp", "on") - .05, note(880), .9),
            (w("two", "second") - .2, e.pop(), 1), (w("two", "counts") - .1, note(660), .9), (w("carry", "off") - .1, tick(), 1.2), (w("carry", "left") - .1, note(660), .9), (w("carry", "nine") - .2, e.pop(), .8), (w("who", "decides") - .2, e.whoosh(.6), 1), (w("who", "row") - .3, e.clank(), .8), (w("who", "both") - .3, tick(), 1.2), (w("who", "both") - .05, tick(), 1.2), (w("who", "both"), note(660), .9),
            (w("stair", "staircase") - .3, e.clank(), .8), (w("stair", "on") - .1, tick(), 1.2), (w("stair", "on") - .05, note(880), .9), (w("stair", "other") - .05, tick(), 1.2), (p[0] - .3, note(880), .8), (p[1] - .3, note(880), .8), (p[2] - .3, note(660), 1), (w("try", "two") - .1, e.ding(), .7),
            (w("big") - .1, e.whoosh(.6), .9), (w("big", "boxes") - .3, e.pop(), 1), (w("big", "five") - .1, e.pop(), .9), (w("big", "three") - .1, e.pop(), .9), *[(w("big", "hands") + .30 * i, note(520 * 1.12 ** i), .8) for i in range(3)], (w("big", "eight") - .1, e.ding(), 1),
            (w("chip") - .1, e.whoosh(.5), .8), (w("chip", "phone") - .2, e.pop(), 1), *[(w("chip", "billions") + .07 * i, tick(), .5) for i in range(16)], (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "lamp") - .1, e.pop(), .9), (w("end2", "switch") - .1, tick(), 1.2)]
