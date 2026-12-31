"""How a circuit remembers one bit: a push button that forgets, a coil that becomes a magnet and pulls an iron switch, the switch feeds the coil itself (a self-holding relay), a second button cuts the wire; on = 1, off = 0; in a chip two inverters hold each other; eight bits keep the letter A. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build something that can remember!", .35),
 ("start", "Take a lamp and a push button. Press, it's on. Let go, it's off. It forgets at once!", .4),
 ("mag", "So add a coil of wire. When current flows, it's a magnet, and it pulls down an iron switch.", .35),
 ("hold", "Now the trick! This switch feeds the coil itself. Press once. Let go. The lamp stays on. It remembers!", .45),
 ("off", "And to forget? A second button cuts the wire. The magnet lets go. Off, and it stays off!", .4),
 ("bit", "On is one. Off is zero. That is one bit of memory!", .4),
 ("chip", "In a chip, two tiny parts hold each other the same way. And eight bits keep one letter!", .4),
 ("phone", "Millions of them sit inside your phone.", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a lamp and a push button.", .9),
]
YELLOW = set("remember lamp button on off forgets coil magnet switch trick once stays remembers second cuts one zero bit chip two eight letter millions phone".split())
MODEL = "memory"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def tick(): t = e.T(.06); return .55 * e.bp(e.noise(.06), 1200, 5000) * np.exp(-t * 80)
    def note(f): t = e.T(.5); return .22 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)
    return [(w("come", "remember") - .5, tick(), 1.2), (w("come", "remember") - .4, e.ding(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "button") - .2, e.clank(), .8), (w("start", "press") - .05, tick(), 1.3), (w("start", "press"), note(880), .9), (w("start", "go") - .05, tick(), 1.1), (w("start", "forgets") - .1, e.sweep(400, 160, .5, 4) * .35, .9),
            (w("mag") - .1, e.whoosh(.4), .7), (w("mag", "coil") - .2, e.pop(), 1), (w("mag", "flows") - .3, tick(), 1.2), (w("mag", "magnet") - .1, e.hum(.8) if hasattr(e, "hum") else note(110), .8), (w("mag", "pulls"), e.clank(), 1),
            (w("hold", "feeds") - .2, e.pop(), 1), (w("hold", "press") - .05, tick(), 1.3), (w("hold", "press") + .08, e.clank(), .9), (w("hold", "press"), note(880), .9), (w("hold", "go") - .05, tick(), 1.1), (w("hold", "stays") - .1, note(1175), 1), (w("hold", "remembers") - .1, e.ding(), 1.1),
            (w("off", "second") - .25, e.pop(), 1), (w("off", "cuts") - .05, tick(), 1.3), (w("off", "lets"), e.clank(), 1), (w("off", "stays") - .1, note(440), .9),
            (w("bit", "one") - .3, tick(), 1.2), (w("bit", "one") - .1, note(1046), 1), (w("bit", "zero") - .3, tick(), 1.2), (w("bit", "zero") - .1, note(523), 1), (w("bit", "bit") - .1, e.ding(), .9),
            (w("chip") - .1, e.whoosh(.5), .8), (w("chip", "two") - .2, e.pop(), 1), (w("chip", "hold"), note(784), .8), (w("chip", "hold") + .3, note(988), .8), *[(w("chip", "eight") - .2 + .08 * i, tick(), 1) for i in range(8)], (w("chip", "letter") - .1, e.ding(), 1),
            (w("phone") - .1, e.whoosh(.5), .8), (w("phone", "millions") - .1, e.pop(), 1), *[(w("phone", "millions") + .08 * i, tick(), .5) for i in range(16)], (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "lamp") - .1, e.pop(), .9), (w("end2", "button") - .05, tick(), 1.2)]
