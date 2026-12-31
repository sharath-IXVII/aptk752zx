"""How a fan regulator works: a fan at the socket, a resistor that wastes the rest as heat, a capacitor that gives everything back, a small one, a bigger one, a plain wire, the knob that picks. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build the knob that slows down your fan!", .4),
 ("start", "Take a fan, and two wires from the socket. The current runs back and forth, and the fan spins at full speed.", .4),
 ("res", "Too fast? Put a resistor in the way. Now it is slower. But the resistor turns the rest into heat, all day long. It gets burning hot!", .4),
 ("cap", "So take a capacitor. Two plates that never touch. The current fills them, turns around, and gets everything back.", .35),
 ("cool", "The capacitor only holds the current back. It wastes almost nothing, and it stays cool.", .4),
 ("small", "A small capacitor fills up quickly, so only a little current runs. The fan turns slowly.", .35),
 ("big", "A bigger one lets more current run. The fan gets faster. And a plain wire? Full speed again!", .4),
 ("knob", "The knob just picks one of them. Click, click, click!", .9),
 ("wall", "That is what hides behind the wall in your room. And a slow fan really uses less electricity!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a fan and two wires.", .9),
]
YELLOW = set("knob slows fan socket back forth full speed resistor slower rest heat hot capacitor plates never fills everything wastes nothing cool small little slowly bigger more faster wire picks click hides wall less wires".split())
MODEL = "fan"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def tick(): t = e.T(.06); return .8 * e.bp(e.noise(.06), 1200, 6000) * np.exp(-t * 80)
    def wind(d, f=300): t = e.T(d); k = np.minimum(1, np.minimum(t / .3, (d - t) / .3)); return .16 * k * e.bp(e.noise(d), f * .5, f * 2)[:len(t)]
    n = w("knob", "click")
    return [(w("come", "knob") - .1, tick(), 1), (w("come", "slows") - .1, e.sweep(700, 250, .8, 2) * .3, .9), (w("start") - .1, e.whoosh(.5), .8), (w("start", "fan") - .3, e.clank(), .8), (w("start", "socket") - .2, e.clank(), .8), (w("start", "back") - .1, e.zap(), .5), (w("start", "spins") - .1, wind(max(1.0, L["start"]["words"][-1][2] - w("start", "spins")), 500), 1.2),
            (w("res", "resistor") - .3, e.clank(), .9), (w("res", "slower") - .1, e.sweep(600, 250, .6, 2) * .3, .9), (w("res", "heat") - .1, e.hiss(.8), .8), (w("res", "hot") - .1, note(330), 1.1), (w("cap", "capacitor") - .3, e.clank(), .9), (w("cap", "fills") - .1, e.sweep(300, 800, .6, 2) * .3, .8), (w("cap", "back") - .1, e.sweep(800, 300, .6, 2) * .3, .8),
            (w("cool", "nothing") - .1, note(784), 1), (w("cool", "cool") - .1, e.ding(), .9), (w("small") - .1, e.whoosh(.4), .6), (w("small", "small") - .2, e.pop(), .9), (w("small", "slowly") - .1, wind(1.0, 200), .9), (w("big", "bigger") - .2, e.pop(), 1), (w("big", "faster") - .1, e.sweep(300, 800, .6, 2) * .3, .9), (w("big", "wire") - .2, e.pop(), 1), (w("big", "full") - .1, wind(1.2, 500), 1.2),
            *[(n - .1 + .5 * i, tick(), 1.2) for i in range(3)], (w("wall") - .1, e.whoosh(.5), .8), (w("wall", "wall") - .2, e.pop(), .9), (w("wall", "less") - .1, e.ding(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "fan") - .1, e.clank(), 1)]
