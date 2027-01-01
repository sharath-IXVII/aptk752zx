"""How an induction stove works: a magnet under an iron pan, the magnet spins, electrons run in circles, they bump into atoms = heat, a coil instead of the spinning magnet, twenty thousand flips, a clay pot, a copper pan, the glass plate, the chip that notices the missing pan. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a stove that stays cool while the water boils!", .4),
 ("start", "Take a magnet and an iron pan. Hold the magnet under the pan. It pulls, but the pan stays cold!", .4),
 ("spin", "Now spin the magnet. Every turn pushes the electrons in the iron, and they run in circles.", .4),
 ("bump", "They bump into the atoms. The atoms shake, and that is heat! But only a little.", .4),
 ("coil", "You can't spin a magnet fast enough. So take a coil of wire. A current makes it a magnet, and turning the current around flips the magnet.", .4),
 ("fast", "Now flip it more than twenty thousand times every second. The water boils!", .4),
 ("clay", "And a clay pot? It has no free electrons. So it stays cold.", .4),
 ("copper", "A copper pan has plenty! But they run so easily that it hardly gets warm.", .4),
 ("glass", "Now slide a glass plate between them. The magnet goes right through, and only the pan gets hot.", .4),
 ("lift", "Lift the pan, and a chip notices that nobody takes the energy. It switches off!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a magnet and a pan.", .9),
]
YELLOW = set("stove cool water boils magnet iron pan pulls cold spin pushes electrons circles bump atoms shake heat little coil current flips twenty thousand clay free copper plenty easily hardly glass through hot lift chip energy off".split())
MODEL = "stove"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def boil(s): t = e.T(s); return .30 * e.bp(e.noise(s), 250, 900) * (.6 + .4 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, t * 5) * np.minimum(1, (s - t) * 5)
    return [(w("come", "cool") - .1, e.ding(), .9), (w("come", "boils") - .2, boil(1.2), 1), (w("start") - .1, e.whoosh(.5), .8), (w("start", "magnet") - .2, e.pop(), 1), (w("start", "iron") - .2, e.clank(), 1), (w("start", "pulls") - .1, note(330), .9), (w("start", "cold") - .1, note(220), 1),
            (w("spin", "spin") - .1, e.sweep(250, 700, .8, 2) * .3, .9), (w("spin", "pushes") - .1, e.zap(), .5), (w("spin", "circles") - .1, e.sweep(400, 900, .5, 3) * .3, .8), (w("bump", "bump") - .1, e.clank(), .7), (w("bump", "shake") - .1, e.grind(.6), .5), (w("bump", "heat") - .1, e.hiss(.6), .8), (w("bump", "little") - .1, note(262), 1),
            (w("coil", "enough") - .1, e.sweep(700, 250, .6, 2) * .3, .8), (w("coil", "coil") - .2, e.clank(), .9), (w("coil", "current") - .1, e.zap(), .6), (w("coil", "flips") - .1, e.sweep(300, 900, .5, 3) * .3, .9), (w("fast", "twenty") - .1, e.sweep(300, 1500, 1.2, 3) * .28, .9), (w("fast", "boils") - .3, boil(1.3), 1), (w("fast", "boils") - .1, e.ding(), .9),
            (w("clay", "clay") - .2, e.thud(), .7), (w("clay", "free") - .1, note(330), .9), (w("clay", "cold") - .1, note(220), 1), (w("copper", "copper") - .2, e.clank(), 1), (w("copper", "plenty") - .1, e.ding(), .8), (w("copper", "warm") - .1, note(262), 1), (w("glass", "slide") - .1, e.whoosh(.5), .8), (w("glass", "through") - .1, e.ding(), .8), (w("glass", "hot") - .1, e.hiss(.7), .9),
            (w("lift", "lift") - .1, e.whoosh(.5), .8), (w("lift", "chip") - .2, e.pop(), 1), (w("lift", "off") - .1, e.sweep(600, 200, .5, 2) * .3, 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "magnet") - .1, e.pop(), 1), (w("end2", "pan") - .1, e.clank(), .9)]
