"""How wireless charging works: one coil becomes a magnet, a second coil stays dark while the magnet stands still, turning the current around makes the lamp glow, diodes for the battery, distance, a key that gets hot, the phone that talks back. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a pad that charges your phone without a wire!", .4),
 ("start", "Take a coil of wire, and send a current through it. Now it is a magnet!", .4),
 ("two", "Hold a second coil above it. They don't touch. And the lamp stays dark, because the magnet just stands still.", .4),
 ("flip", "So turn the current around, again and again. The magnet flips, and every flip pushes the electrons in the upper coil. The lamp glows!", .4),
 ("fast", "A real pad flips it more than a hundred thousand times every second!", .4),
 ("diode", "But a battery wants current in only one direction. Four diodes turn every push the right way.", .4),
 ("far", "Lift the coil, and the lamp gets weak. Slide it away, and it's dark.", .4),
 ("key", "And a key on the pad? It would get hot! So the phone keeps sending a message: I'm here! No message, no power.", .4),
 ("phone", "One coil hides in the pad, the other one in the back of your phone.", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a coil of wire.", .9),
]
YELLOW = set("pad charges phone without wire coil current magnet second touch dark still around flips pushes glows hundred thousand battery one direction diodes right weak away key hot message here power hides back".split())
MODEL = "pad"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    return [(w("come", "charges") - .1, e.ding(), 1), (w("come", "without") - .1, e.whoosh(.4), .7), (w("start") - .1, e.whoosh(.5), .8), (w("start", "coil") - .3, e.clank(), .9), (w("start", "current") - .1, e.zap(), .6), (w("start", "magnet") - .1, e.sweep(300, 800, .6, 2) * .3, .9),
            (w("two", "second") - .3, e.clank(), .9), (w("two", "dark") - .1, note(262), 1), (w("two", "still") - .1, note(220), 1), (w("flip", "around") - .2, e.sweep(800, 300, .6, 2) * .3, .9), (w("flip", "flips") - .1, e.sweep(300, 900, .5, 3) * .3, .9), (w("flip", "pushes") - .1, e.zap(), .5), (w("flip", "glows") - .1, e.ding(), 1),
            (w("fast", "flips") - .1, e.sweep(300, 1400, 1.2, 3) * .28, .9), (w("fast", "thousand") - .1, e.ding(), .9), (w("diode", "battery") - .2, e.clank(), .9), (w("diode", "diodes") - .2, e.pop(), 1), (w("diode", "right") - .1, e.ding(), .9), (w("far", "lift") - .1, e.whoosh(.5), .7), (w("far", "weak") - .1, e.sweep(600, 250, .6, 2) * .3, .9), (w("far", "slide") - .1, e.whoosh(.5), .7), (w("far", "dark") - .1, note(220), 1),
            (w("key", "key") - .2, e.clank(), 1), (w("key", "hot") - .1, e.hiss(.8), .9), (w("key", "phone") - .2, e.pop(), .9), (w("key", "here") - .1, e.ding(), 1), (w("key", "here") + .1, note(880), 1), (w("key", "power") - .1, e.sweep(500, 200, .6, 2) * .3, .9), (w("phone") - .1, e.whoosh(.5), .8), (w("phone", "hides") - .2, e.pop(), .9), (w("phone", "back") - .2, e.pop(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "coil") - .1, e.clank(), 1)]
