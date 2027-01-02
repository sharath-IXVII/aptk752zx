"""How a traffic light notices a car: a coil under the road, a capacitor, electrons that swing in a steady rhythm, a small magnet, the metal floor of a car that pushes back, the swing gets faster, a chip that counts, a person, a bicycle on the cut line. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a road that feels when a car is waiting!", .4),
 ("start", "Take a coil of wire, and hide it under the road.", .4),
 ("swing", "Now add a capacitor. The electrons swing back and forth between the two, thousands of times a second, always in the same rhythm.", .4),
 ("mag", "With every swing, the coil becomes a small magnet, and it reaches up through the road.", .4),
 ("car", "Now a car rolls over it. In its metal floor, the electrons start to run in circles, and they push back!", .4),
 ("fast", "That makes the swing a little faster!", .4),
 ("count", "A chip counts the swings, again and again. More than before? Then a car is here, and the light turns green!", .4),
 ("man", "And a person? Nothing changes, because a person is not a big sheet of metal.", .4),
 ("bike", "A bicycle is hard to feel, too. But stop right on the cut line, where the wire is, and its metal rim is enough!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a coil of wire under a road.", .9),
]
YELLOW = set("road feels car waiting coil wire hide capacitor electrons swing thousands rhythm magnet up metal floor circles push faster chip counts more green person nothing sheet bicycle line rim enough".split())
MODEL = "road"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def tick(): t = e.T(.06); return .8 * e.bp(e.noise(.06), 1200, 6000) * np.exp(-t * 80)
    def motor(s): t = e.T(s); return .16 * e.lp(np.sign(np.sin(2 * np.pi * (58 * t + 6 * t * t))), 500) * np.minimum(1, t * 6) * np.minimum(1, (s - t) * 4)
    return [(w("come", "car") - .2, motor(1.2), .6), (w("come", "waiting") - .1, e.ding(), .9), (w("start") - .1, e.whoosh(.5), .8), (w("start", "coil") - .2, e.pop(), 1), (w("start", "under") - .1, e.thud(), .5), (w("swing", "capacitor") - .2, e.pop(), 1), (w("swing", "swing") - .1, e.zap(), .5), (w("swing", "rhythm") - .1, e.ding(), .8),
            (w("mag", "magnet") - .1, e.sweep(300, 800, .7, 2) * .3, .9), (w("mag", "up") - .1, e.sweep(500, 1100, .6, 2) * .3, .7), (w("car", "car") - .3, motor(1.4), .9), (w("car", "circles") - .1, e.zap(), .4), (w("car", "push") - .1, e.thud(), .6), (w("fast", "faster") - .2, e.sweep(400, 1000, .6, 2) * .3, .9),
            (w("count", "chip") - .2, e.pop(), 1), (w("count", "counts") - .1, tick(), 1.2), (w("count", "again") - .1, tick(), 1.2), (w("count", "more") - .1, note(523), 1), (w("count", "green") - .2, e.ding(), 1), (w("man", "person") - .2, e.pop(), 1), (w("man", "nothing") - .1, note(220), 1), (w("bike", "bicycle") - .2, e.pop(), 1),
            (w("bike", "hard") - .1, note(247), .8), (w("bike", "line") - .1, tick(), 1.2), (w("bike", "enough") - .2, e.ding(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "coil") - .1, e.pop(), 1), (w("end2", "road") - .1, e.thud(), .5)]
