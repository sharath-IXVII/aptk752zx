"""How a solar cell works: a slice of silicon in the dark, light that kicks electrons loose, guest atoms that make a one-way push, the way home through the wire, thin metal lines, the blue coat, sixty cells in a row, a shadow. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a panel that turns sunlight into electricity!", .4),
 ("start", "Take a thin slice of silicon. It's made from sand! Add two wires and a fan. It's dark, and nothing moves.", .4),
 ("light", "Now let the sun shine. The light kicks electrons loose! But they only wander around, and fall back into their holes.", .4),
 ("push", "They need a push. So mix a few guest atoms into the top, and different ones into the bottom. Where the two meet, a push appears, all by itself.", .4),
 ("run", "Now every loose electron gets pushed to the top, and it can't go back. Its only way home is through the wire. And the fan turns!", .4),
 ("metal", "Metal on top collects them. But a full plate blocks the light! So we use only thin lines.", .4),
 ("coat", "Bare silicon is shiny and throws light away. A very thin coat stops that. And it makes the panel look blue!", .4),
 ("row", "One cell gives only half a volt. So put sixty in a row, and you get thirty volts!", .4),
 ("leaf", "But be careful: a shadow on just one cell slows down the whole row!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a thin slice of silicon.", .9),
]
YELLOW = set("panel sunlight electricity slice silicon sand wires fan dark nothing sun light kicks loose fall holes push guest top bottom appears pushed home wire turns metal plate blocks thin lines shiny away coat blue half sixty thirty shadow one slows".split())
MODEL = "solar"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    up = lambda: e.sweep(300, 900, .6, 2) * .3; down = lambda: e.sweep(700, 250, .6, 2) * .3
    return [(w("come", "sunlight") - .1, e.ding(), 1), (w("come", "electricity") - .1, e.zap(), .5), (w("start") - .1, e.whoosh(.5), .8), (w("start", "slice") - .2, e.clank(), .9), (w("start", "wires") - .2, e.pop(), .9), (w("start", "fan") - .2, e.pop(), 1), (w("start", "nothing") - .1, note(220), 1),
            (w("light", "sun") - .2, e.ding(), 1), (w("light", "kicks") - .1, e.pop(), 1), (w("light", "kicks") + .3, e.pop(), .8), (w("light", "fall") - .1, down(), .9), (w("push", "push") - .1, note(330), .8), (w("push", "guest") - .2, e.clank(), .8), (w("push", "bottom") - .2, e.clank(), .8), (w("push", "appears") - .1, up(), .9),
            (w("run", "pushed") - .1, up(), .9), (w("run", "wire") - .1, e.zap(), .5), (w("run", "turns") - .1, e.whoosh(.8), 1), (w("run", "turns"), e.ding(), .9), (w("metal", "metal") - .2, e.clank(), 1), (w("metal", "blocks") - .1, down(), .9), (w("metal", "thin") - .2, e.pop(), 1), (w("metal", "lines") - .1, up(), .8),
            (w("coat", "away") - .1, e.whoosh(.4), .7), (w("coat", "coat") - .2, e.pop(), 1), (w("coat", "blue") - .1, e.ding(), 1), (w("row") - .1, e.whoosh(.5), .8), (w("row", "half") - .1, note(262), 1), *[(w("row", "sixty") - .2 + .1 * i, e.pop(), .7) for i in range(6)], (w("row", "thirty") - .1, e.ding(), 1),
            (w("leaf", "shadow") - .1, e.whoosh(.5), .8), (w("leaf", "slows") - .1, down(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "slice") - .1, e.clank(), 1)]
