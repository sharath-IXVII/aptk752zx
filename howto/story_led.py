"""How an LED makes light: a bulb with a hot wire that wastes nine parts of ten, two crystals, an electron that falls into a hole and flashes, a dome and two legs, small and big falls give red, green and blue, blue with yellow powder gives white. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's make light without a hot wire!", .35),
 ("start", "Take a battery and a lamp. Inside, a thin wire gets white hot, and glows.", .35),
 ("hot", "But it wastes so much! Nine of ten parts are only heat.", .4),
 ("sil", "So take two crystals. This one has extra electrons. That one has holes, empty seats for them.", .35),
 ("fall", "Join them, and add a battery. An electron falls into a hole. And each time, it throws out a flash of light!", .4),
 ("led", "Put a little dome on top, and two legs below. That is an LED!", .4),
 ("colour", "And the colour? A small fall gives red. A bigger fall, green. The biggest, blue!", .4),
 ("white", "And white? That's blue light, through a yellow powder. It's the lamp in your room!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a battery and a lamp.", .9),
]
YELLOW = set("light battery lamp white glows wastes nine heat crystals electrons holes join falls dome legs led colour red green blue yellow".split())
MODEL = "led"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def note(f): t = e.T(.5); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)
    a, b = w("fall", "each"), w("led") - .3; q = w("fall", "falls")
    return [(w("come", "light") - .1, e.ding(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "battery") - .2, e.clank(), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "inside") - .1, e.whoosh(.4), .5), (w("start", "glows") - .1, e.ding(), .9),
            (w("hot", "wastes") - .1, e.hiss(1.0), .7), *[(w("hot", "nine") - .2 + .1 * i, tick(), 1) for i in range(10)], (w("hot", "heat") - .1, e.sweep(300, 140, .5, 4) * .35, .9),
            (w("sil") - .1, e.whoosh(.5), .8), (w("sil", "crystals") - .3, e.pop(), 1), (w("sil", "electrons") - .2, tick(), 1.2), (w("sil", "holes") - .2, tick(), 1.2), (w("fall", "join"), e.thud(), .9), (w("fall", "battery") - .2, e.clank(), .9),
            (q - .35, e.sweep(700, 300, .4, 3) * .3, .9), (q + .1, note(988), 1.2), (q + .1, e.pop(), .8), *[(a + i * max(.12, (b - a) / 16), note((784, 988, 1175, 1318)[i % 4]), .45) for i in range(16)],
            (w("led", "dome") - .2, e.pop(), 1), (w("led", "legs") - .2, e.clank(), .8), (w("led", "led") - .1, e.ding(), 1), (w("colour") - .1, e.whoosh(.5), .8), (w("colour", "red") - .1, note(523), 1.3), (w("colour", "green") - .1, note(784), 1.3), (w("colour", "blue") - .1, note(1175), 1.3),
            (w("white") - .1, e.whoosh(.5), .7), (w("white", "blue") - .1, note(1175), 1), (w("white", "powder") - .1, e.hiss(.5), .6), (w("white", "powder") + .3, e.ding(), 1), (w("white", "lamp") - .2, e.pop(), 1), (w("white", "lamp") - .1, e.ding(), .8),
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "battery") - .1, e.pop(), .9), (w("end2", "lamp") - .1, e.ding(), .9)]
