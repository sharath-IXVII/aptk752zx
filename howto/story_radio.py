"""How a radio finds its station: electrons that swing between a capacitor and a coil, a real swing with small pushes, a wire that catches all stations, only the one with the same rhythm wins, the knob, the voice, the radio. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a radio that finds its station!", .4),
 ("start", "Take a capacitor, and fill one plate with electrons. Now join a coil to it.", .35),
 ("slosh", "The electrons rush through the coil. Too many arrive on the other side, so they come back again. Back and forth, like a swing!", .35),
 ("die", "But every time it gets smaller, and then it stops.", .4),
 ("push", "A real swing needs small pushes, always at the right moment. Then it goes higher and higher!", .35),
 ("ant", "So who pushes ours? Put up a long wire. The radio waves of every station push the electrons in it.", .35),
 ("mix", "But they all push together! Which one wins?", .4),
 ("match", "Only the one with the same rhythm. Its pushes always come at the right moment, so our swing grows. The others get nowhere.", .4),
 ("knob", "You want another station? Turn the knob. The plates slide apart, less fits in, and the swing gets faster. There is the next one!", .4),
 ("voice", "And the voice? It makes the swing bigger and smaller. A diode cuts off one half, an amplifier makes it loud, and the speaker talks.", .35),
 ("box", "Put it all in a box, and that is your radio!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a coil and a capacitor.", .9),
]
YELLOW = set("radio finds station capacitor electrons coil rush many swing smaller stops pushes right higher wire waves all wins same rhythm grows nowhere knob slide faster next voice bigger diode loud speaker box".split())
MODEL = "radio"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def sway(f): return e.whoosh(.45) * .55 if f else e.whoosh(.3) * .4
    r = w("slosh", "rush")
    return [(w("come", "radio") - .1, note(784), 1), (w("come", "station") - .1, note(1046), 1.1), (w("start") - .1, e.whoosh(.5), .8), (w("start", "capacitor") - .3, e.clank(), .9), (w("start", "electrons") - .1, e.zap(), .5), (w("start", "coil") - .3, e.clank(), .9),
            *[(r + i * .5, sway(1), .9 - .1 * i) for i in range(6)], (w("slosh", "swing") - .1, e.ding(), .8), (w("die", "smaller") - .1, e.sweep(700, 300, .6, 3) * .3, .9), (w("die", "stops") - .1, note(330), 1.1),
            (w("push") - .1, e.whoosh(.5), .8), (w("push", "pushes") - .1, e.pop(), .9), (w("push", "right") - .1, e.pop(), .9), (w("push", "higher") - .1, e.sweep(400, 1100, .9, 1.2) * .3, .9),
            (w("ant") - .1, e.whoosh(.5), .7), (w("ant", "wire") - .3, e.clank(), .8), *[(w("ant", "waves") - .2 + .25 * i, note(f), .9) for i, f in enumerate((440, 587, 784))], (w("ant", "electrons") - .1, e.zap(), .4),
            (w("mix", "all") - .1, e.hiss(.6), .6), (w("mix", "wins") - .1, note(392), 1.2), (w("match", "same") - .1, note(587), 1.2), (w("match", "grows") - .1, e.sweep(400, 1000, .9, 1.2) * .3, .9), (w("match", "others") - .1, note(330), .9),
            (w("knob", "knob") - .1, e.clank(), .7), (w("knob", "slide") - .1, e.hiss(.5), .6), (w("knob", "faster") - .1, e.sweep(500, 1200, .6, 2) * .3, .9), (w("knob", "next") - .1, e.ding(), 1.1),
            (w("voice") - .1, e.whoosh(.5), .8), (w("voice", "diode") - .1, e.clank(), .8), (w("voice", "loud") - .1, note(784), 1), (w("voice", "speaker") - .2, e.pop(), 1),
            (w("box", "box") - .1, e.thud(), .7), (w("box", "radio") - .1, e.ding(), 1.1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "coil") - .1, e.clank(), 1)]
