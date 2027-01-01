"""How a router stays on in a power cut: an adapter and a router, the battery changed by hand (too slow), both connected at once (the battery gets hot), two diodes, the higher voltage wins, the cut that nobody notices, the charger chip, the laptop. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a box that keeps your internet alive in a power cut!", .4),
 ("start", "Take a router and its adapter. The power goes out, and the internet is gone.", .4),
 ("hand", "So take a battery, and change the cable by hand. But the router was off for a moment, and now it starts again. That takes minutes!", .4),
 ("both", "Then connect both at once? Now the adapter pushes current into the battery. Nobody controls it, and the battery gets hot!", .4),
 ("diode", "So put a diode in each way. A diode is a door that opens only forward. Nothing can flow back.", .4),
 ("win", "And who feeds the router? The one with the higher voltage. That's the adapter. The battery just waits.", .4),
 ("cut", "Now the power goes out. The battery takes over at once, and the router notices nothing!", .5),
 ("chip", "When the power is back, a small chip fills the battery slowly, and stops when it is full.", .4),
 ("lap", "Your laptop does the same. Pull the plug, and it just keeps running!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a router and its adapter.", .9),
]
YELLOW = set("box internet alive power cut router adapter gone battery cable hand off again minutes both pushes hot diode door forward back higher voltage waits out over nothing chip slowly stops full laptop plug running".split())
MODEL = "backup"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    down = lambda: e.sweep(600, 120, .7, 2) * .32
    return [(w("come", "box") - .1, e.pop(), .9), (w("come", "cut") - .1, down(), .9), (w("start") - .1, e.whoosh(.5), .8), (w("start", "router") - .2, e.pop(), 1), (w("start", "adapter") - .2, e.clank(), .9), (w("start", "out") - .1, down(), 1), (w("start", "gone") - .1, note(220), 1),
            (w("hand", "battery") - .2, e.pop(), 1), (w("hand", "hand") - .1, e.clank(), .9), (w("hand", "starts") - .1, note(330), .9), (w("hand", "starts") + .4, note(330), .9), (w("hand", "minutes") - .1, note(220), 1), (w("both", "both") - .2, e.clank(), .9), (w("both", "pushes") - .1, e.zap(), .6), (w("both", "hot") - .1, e.hiss(.8), 1),
            (w("diode", "diode") - .2, e.pop(), 1), (w("diode", "diode") + .1, e.pop(), 1), (w("diode", "forward") - .1, e.ding(), .9), (w("diode", "flow") - .1, e.thud(), .6), (w("win", "higher") - .2, e.sweep(300, 800, .6, 2) * .3, .9), (w("win", "waits") - .1, note(330), .9), (w("cut", "out") - .1, down(), 1), (w("cut", "battery") - .1, e.zap(), .5), (w("cut", "nothing") - .1, e.ding(), 1),
            (w("chip", "chip") - .2, e.pop(), 1), (w("chip", "fills") - .1, e.sweep(250, 900, 1.2, 2) * .28, .9), (w("chip", "stops") - .1, e.ding(), .9), (w("lap") - .1, e.whoosh(.5), .8), (w("lap", "pull") - .1, e.clank(), 1), (w("lap", "running") - .1, e.ding(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "router") - .1, e.pop(), 1), (w("end2", "adapter") - .1, e.clank(), .9)]
