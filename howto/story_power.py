"""Where electricity comes from, built from a magnet and a copper wire. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's make electricity!", .35),
 ("wire", "Take a copper wire, and wind it into a coil. Then connect a small bulb.", .3),
 ("mag", "Now bring a magnet close. Nothing happens! But move it, and look, the bulb lights up!", .35),
 ("why", "The moving magnet pushes tiny electrons in the wire, this way and that way. And that is electricity!", .35),
 ("hand", "So let us spin the magnet with a handle. It works, but my arm gets tired.", .35),
 ("water", "So let falling water do it. The big wheel spins our magnet, all day and all night.", .35),
 ("far", "But your home is far away. In a long wire, a lot of the energy turns into heat, and your bulb stays weak.", .35),
 ("trafo", "So add this: two coils on one iron ring, a transformer. Few turns here, many turns there. That gives more voltage, and less current.", .35),
 ("line", "Less current means less heat. Now the energy can travel for hundreds of kilometers!", .35),
 ("down", "Near your home, a second transformer makes the voltage small again.", .2),
 ("home", "And your light comes on!", .45),
 ("wind", "Wind can spin it too. Or steam, from burning coal. Almost every power plant just spins a magnet!", .4),
 ("end", "And what did we start with?", .1),
 ("end2", "A magnet and a copper wire.", .9),
]
YELLOW = set("electricity copper coil bulb magnet move lights moving electrons spin handle tired water wheel night far heat weak transformer few many voltage less current hundreds kilometers small light wind steam every".split())
MODEL = "power"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    span = lambda a, b: max(.6, b - a)
    def splash(s): t = e.T(s); return .16 * e.bp(e.noise(s), 700, 5200) * (.75 + .25 * e.np.sin(2 * e.np.pi * 3.1 * t)) * e.np.minimum(1, t * 3) * e.np.minimum(1, (s - t) * 3)
    def buzz(s): t = e.T(s); return .10 * (e.np.sin(2 * e.np.pi * 100 * t) + .5 * e.np.sin(2 * e.np.pi * 200 * t)) * e.np.minimum(1, t * 6) * e.np.minimum(1, (s - t) * 4)
    return [(w("come"), e.hum(1.6, 70, 150), 1), (w("come", "electricity"), e.ding(), .8), (w("wire") - .1, e.whoosh(.5), .8), (w("wire", "wind") - .1, e.grind(1.5), .5), (w("wire", "coil"), e.ding(), .6), (w("wire", "connect"), e.pop(), 1), (w("wire", "bulb") - .1, e.clank(), .7),
         (w("mag", "bring"), e.pop(), 1), (w("mag", "nothing"), e.thud(), .6), *[(w("mag", "move") + .55 * i, e.whoosh(.45), .7) for i in range(5)], (w("mag", "lights") - .1, e.zap(), 1), (w("mag", "lights"), e.ding(), .8), (w("why", "electrons"), e.pop(), .8), (w("why", "electricity") - .1, e.zap(), 1.1),
         (w("hand", "spin") - .1, e.clank(), 1), (w("hand", "spin"), e.hum(span(w("hand", "spin"), w("hand", "tired") + .3), 60, 130), 1), (w("hand", "tired"), e.thud(), .5), (w("water") - .1, e.whoosh(.6), .8), (w("water", "water") - .3, splash(span(w("water", "water"), w("far") - .1)), 1), (w("water", "wheel") - .1, e.thud(), 1), (w("water", "spins"), e.hum(span(w("water", "spins"), w("far")), 70, 150), .9),
         (w("far") - .1, e.whoosh(1.4), 1), (w("far", "wire") - .1, buzz(span(w("far", "wire"), w("trafo"))), 1), (w("far", "heat") - .1, e.hiss(1.2), .7), (w("far", "weak"), e.thud(), .6), (w("trafo") - .1, e.whoosh(.8), .9), (w("trafo", "coils") - .1, e.pop(), 1), (w("trafo", "ring") - .1, e.clank(), 1), (w("trafo", "few") - .1, e.pop(), .8), (w("trafo", "many") - .1, e.pop(), .8), (w("trafo", "voltage"), e.zap(), .8),
         (w("line", "travel") - .2, e.whoosh(2.2), 1.1), (w("down", "second") - .1, e.clank(), 1), (w("home", "light") - .05, e.ding(), 1), (w("home", "light"), e.zap(), .6), (w("wind") - .1, e.whoosh(1.5), 1.1), (w("wind", "steam") - .2, e.hiss(1.8), .9), (w("wind", "steam"), e.clank(), .8), (w("wind", "almost") - .1, e.hum(span(w("wind", "almost"), w("end")), 70, 140), 1),
         (w("end2", "magnet") - .15, e.whoosh(.5), 1), (w("end2", "wire"), e.clank(), .8)]
