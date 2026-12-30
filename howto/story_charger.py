"""How a phone charger works: the socket straight on the phone, two coils on an iron ring, a brick, a fast switch that shrinks the iron, a chip that watches. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a phone charger!", .35),
 ("start", "Here is an empty phone, and here is the socket. So connect them!", .3),
 ("boom", "Boom! The phone wants five volts. The socket pushes with two hundred thirty!", .4),
 ("coil", "So take an iron ring and two coils. Many turns here, only a few there. A big push goes in, a small push comes out!", .35),
 ("calm", "A diode lets it run one way, and a little can keeps it calm. Now the phone fills up!", .4),
 ("heavy", "But look at it! This charger is as heavy as a brick.", .35),
 ("why", "Why? The socket goes back and forth only fifty times a second. Such slow pushes need a lot of iron.", .35),
 ("chop", "So make it run one way first. Then a tiny switch chops it, a hundred thousand times a second!", .4),
 ("small", "Now each push is tiny, and the iron shrinks to a little cube!", .4),
 ("watch", "And a chip watches the output. Too much? It pushes less. Too little? It pushes more. Always five volts!", .45),
 ("end", "And what did we start with?", .1),
 ("end2", "Just an empty phone and a socket.", .9),
]
YELLOW = set("phone charger empty socket boom five thirty iron coils many few big small diode can calm fills heavy brick fifty slow chops switch thousand tiny shrinks cube chip watches less more always".split())
MODEL = "charger"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * np.minimum(1, e.T(s) * 4) * np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a)
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def note(f): t = e.T(.5); return .22 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)
    a, b = w("why", "back"), w("why", "slow"); c = w("chop", "chops")
    return [(w("come", "charger") - .1, e.ding(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "phone") - .2, e.pop(), 1), (w("start", "socket") - .2, e.clank(), .7), (w("start", "connect") - .1, tick(), 1.3),
            (w("boom", "boom") - .05, e.thud(), 1.3), (w("boom", "boom") - .05, e.zap(), 1.2), (w("boom", "boom") + .1, e.hiss(1.2), .9), (w("boom", "socket") - .1, tick(), .8), (w("coil") - .1, e.whoosh(.5), .8), (w("coil", "iron") - .2, e.clank(), 1), (w("coil", "coils") - .1, e.pop(), .8), *[(w("coil", "many") - .1 + .07 * i, tick(), .8) for i in range(9)], *[(w("coil", "few") - .1 + .12 * i, tick(), .9) for i in range(3)],
            (w("coil", "big") - .1, e.sweep(200, 90, .5, 5) * .4, 1), (w("coil", "small") - .1, note(880), .7), (w("calm", "diode") - .2, e.pop(), .9), (w("calm", "can") - .2, e.pop(), .9), *[(w("calm", "fills") - .1 + .3 * i, note(440 * 1.19 ** i), .8) for i in range(4)],
            (w("heavy", "look") - .1, e.whoosh(.5), .6), (w("heavy", "heavy") - .1, e.thud(), 1.4), (a, soft(e.hum(span(a, b), 100, 100), span(a, b)), .8), (w("why", "iron") - .1, e.clank(), .8), (w("chop") - .1, e.whoosh(.5), .7), (w("chop", "way") - .3, e.pop(), .9), (w("chop", "switch") - .2, e.pop(), 1), *[(c - .1 + .055 * i, tick(), .55) for i in range(int(span(c, L["small"]["t0"]) / .055))],
            (w("small", "shrinks") - .15, e.sweep(300, 1100, .5, 3) * .35, 1), (w("small", "cube") - .05, e.pop(), 1.1), (w("small", "cube"), e.ding(), .8), (w("watch", "chip") - .2, e.pop(), .9), (w("watch", "much") - .1, note(988), .9), (w("watch", "less") - .1, note(660), .8), (w("watch", "little") - .1, note(440), .9), (w("watch", "more") - .1, note(660), .8), (w("watch", "always") - .1, e.ding(), 1),
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "phone") - .1, e.pop(), .9), (w("end2", "socket") - .1, e.ding(), .9)]
