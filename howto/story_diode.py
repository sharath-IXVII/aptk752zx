"""The diode, a one-way road for electricity: a battery the wrong way round, two pieces of silicon and the wall between them, a saved radio, a charger. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a one-way road for electricity!", .35),
 ("start", "Take a battery and a lamp. Current runs, and it glows. Turn the battery around, it still glows!", .35),
 ("radio", "But a radio is not a lamp. Put the battery in backwards, and it burns!", .4),
 ("need", "So we need a gate that opens only one way.", .3),
 ("sil", "Take two pieces of silicon. This one has extra electrons. That one has holes, empty seats for them.", .35),
 ("join", "Push them together. At the border, the electrons fall into the holes, and an empty wall is left.", .35),
 ("fwd", "Now add a battery. Plus on this side, the wall gets thin, and the current runs through!", .4),
 ("rev", "Turn it around, the wall grows thick. Nothing gets through!", .4),
 ("dio", "Pack it into a little case. That is a diode! The ring shows where the wall is.", .35),
 ("safe", "Put it before the radio. Battery right, music! Battery wrong, silence, but nothing burns.", .45),
 ("more", "And the socket at home pushes back and forth, all the time. Four diodes in your charger turn that into one direction.", .4),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a battery and a lamp.", .9),
]
YELLOW = set("road one-way electricity battery lamp current glows around radio backwards burns gate opens silicon electrons holes empty border fall wall plus thin runs thick nothing diode ring music silence socket back forth four charger direction".split())
MODEL = "diode"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * np.minimum(1, e.T(s) * 4) * np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a)
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def tune(s):
        x = np.zeros(int(s * e.SR)); step = .19
        for i, f in enumerate((523, 659, 784, 659, 880, 784, 659, 587, 523, 659, 784, 1046)):
            a = int(i * step * e.SR); t = e.T(.30); n = .16 * np.sin(2 * np.pi * f * t) * np.exp(-t * 9)
            if a + len(n) <= len(x): x[a:a + len(n)] += n
        return x
    turn = lambda i, x: [(w(i, x) - .15, e.whoosh(.5), .8), (w(i, x) + .35, e.clank(), .5)]
    return [(w("come", "road") - .1, e.ding(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "battery") - .2, e.clank(), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "current") - .1, e.zap(), .4), (w("start", "glows") - .1, e.ding(), .9), *turn("start", "turn"), (w("start", "still") - .1, e.ding(), .8),
            (w("radio", "radio") - .3, e.pop(), 1), *turn("radio", "backwards"), (w("radio", "burns") - .2, e.zap(), 1), (w("radio", "burns") - .1, e.hiss(1.0), .9), (w("need", "gate") - .1, e.sweep(500, 240, .4, 4) * .3, .7),
            (w("sil") - .1, e.whoosh(.5), .8), (w("sil", "silicon") - .3, e.pop(), 1), (w("sil", "electrons") - .2, tick(), 1.2), (w("sil", "holes") - .2, tick(), 1.2), (w("join", "push") - .05, e.whoosh(.5), .7), (w("join", "together"), e.thud(), .9), *[(w("join", "fall") - .1 + .12 * i, tick(), .8) for i in range(6)], (w("join", "wall") - .1, e.ding(), .6),
            (w("fwd", "battery") - .2, e.clank(), .9), (w("fwd", "runs") - .1, e.zap(), .5), (w("fwd", "runs") - .05, e.ding(), .9), *turn("rev", "turn"), (w("rev", "thick") - .1, e.thud(), 1), (w("dio", "case") - .2, e.thud(), .9), (w("dio", "diode") - .1, e.ding(), .9), (w("dio", "ring") - .1, tick(), 1.3),
            (w("safe") - .1, e.whoosh(.5), .8), (w("safe", "radio") - .1, e.pop(), .9), (w("safe", "music") - .1, tune(span(w("safe", "music"), w("safe", "wrong") - .3)), 1.1), *turn("safe", "wrong"), (w("safe", "silence"), e.thud(), .4), (w("safe", "nothing") - .1, e.ding(), .7),
            (w("more") - .1, e.whoosh(.5), .8), (w("more", "socket") - .2, e.clank(), .7), (w("more", "pushes"), soft(e.hum(span(w("more", "pushes"), w("more", "four")), 100, 100), span(w("more", "pushes"), w("more", "four"))), .7), *[(w("more", "four") - .2 + .14 * i, e.pop(), .8) for i in range(4)], (w("more", "direction") - .1, e.ding(), 1),
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "battery") - .1, e.pop(), .9), (w("end2", "lamp") - .1, e.ding(), .9)]
