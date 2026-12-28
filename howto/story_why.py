"""Why we need electronics: a lamp that switches itself on in the dark, built from a battery and a lamp. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's make a lamp that thinks!", .35),
 ("start", "Take a battery and a lamp, and join them. It lights up! That is electricity.", .3),
 ("ask", "But it burns all day too. So add a switch. Now somebody must press it, every morning and every evening.", .35),
 ("city", "And a city has thousands of lamps! Who can run to all of them?", .35),
 ("eye", "So give the lamp an eye. This little part feels light. In the day, current passes. In the dark, almost nothing.", .3),
 ("weak", "But what passes is far too weak for the lamp.", .35),
 ("tran", "So add a transistor. A tiny current on this leg switches the big current on. No finger needed!", .35),
 ("day", "In the day, the eye pulls the tiny current away. So the lamp stays off.", .35),
 ("night", "Now the sun goes down. The eye lets go, the tiny current reaches the transistor, and the lamp turns on by itself!", .45),
 ("is", "That is electronics! Electricity does the work. Electronics decides when.", .4),
 ("ear", "Change the eye for an ear, and it answers your clap. With a heat sensor, your fridge keeps itself cold.", .35),
 ("comp", "And billions of these little switches together make a phone, and a computer!", .4),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a battery and a lamp.", .9),
]
YELLOW = set("thinks battery lights electricity all switch somebody press morning evening thousands run eye light day passes dark nothing weak transistor tiny big finger away off down itself electronics work decides ear clap heat fridge cold billions phone computer lamp".split())
MODEL = "why"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    soft = lambda x, s: x * np.minimum(1, e.T(s) * 4) * np.minimum(1, (s - e.T(s)) * 4); span = lambda a, b: max(.6, b - a); buzz = lambda s, g=.10: soft(g * (np.sin(2 * np.pi * 100 * e.T(s)) + .5 * np.sin(2 * np.pi * 200 * e.T(s))), s)
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def clap(): t = e.T(.25); return .9 * e.bp(e.noise(.25), 700, 3500) * np.exp(-t * 26)
    def cricket(s): t = e.T(s); return soft(.035 * np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 15 * t) > 0) * (np.sin(2 * np.pi * 1.1 * t) > .1), s)
    return [(w("come", "thinks") - .1, e.ding(), .9), (w("start") - .1, e.whoosh(.5), .8), (w("start", "battery") - .2, e.clank(), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "join") - .1, e.zap(), .5), (w("start", "lights") - .1, e.ding(), .9),
            (w("start", "lights"), buzz(span(w("start", "lights"), w("ask", "switch") - .3)), .7), (w("ask", "switch") - .3, e.pop(), 1), (w("ask", "press") - .05, tick(), 1.4), (w("ask", "press"), e.thud(), .5), (w("ask", "evening") - .2, tick(), 1.4),
            (w("city") - .1, e.whoosh(.6), .9), *[(w("city", "run") - .3 + .17 * i, tick(), .7) for i in range(10)], (w("eye") - .1, e.whoosh(.5), .8), (w("eye", "eye") - .2, e.pop(), 1), (w("eye", "passes") - .2, e.zap(), .4), (w("eye", "dark") - .2, e.thud(), .7),
            (w("weak", "weak") - .1, e.sweep(500, 160, .5, 4) * .3, .8), (w("tran") - .1, e.whoosh(.5), .7), (w("tran", "transistor") - .2, e.clank(), 1), (w("tran", "leg") - .1, tick(), 1.2), (w("tran", "big") - .1, e.ding(), .8), (w("tran", "big"), buzz(span(w("tran", "big"), w("day") - .2)), .9),
            (w("day", "away") - .3, e.whoosh(.5), .7), (w("day", "off") - .1, e.thud(), .5), (w("night", "sun") - .1, e.sweep(620, 200, 1.4, 1.6) * .25, .8), (w("night", "down"), cricket(span(w("night", "down"), w("ear") - .2)), 1), (w("night", "reaches") - .1, tick(), 1.2), (w("night", "turns") - .1, e.ding(), 1),
            (w("is", "electronics") - .1, e.ding(), .7), (w("ear") - .1, e.whoosh(.5), .8), (w("ear", "ear") - .2, e.pop(), 1), (w("ear", "clap") - .05, clap(), 1), (w("ear", "clap") + .3, clap(), .9), (w("ear", "fridge") - .3, e.thud(), .8), (w("ear", "cold") - .2, e.hiss(.9), .6),
            (w("comp") - .1, e.whoosh(.5), .8), *[(w("comp", "billions") + .09 * i, tick(), .5) for i in range(14)], (w("comp", "phone") - .2, e.pop(), 1), (w("comp", "computer") - .2, e.pop(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "battery") - .1, e.pop(), .9), (w("end2", "lamp") - .1, e.ding(), .9)]
