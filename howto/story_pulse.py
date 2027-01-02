"""How a watch counts the heartbeat: a green lamp and a light sensor on the skin, blood that swallows green light, a dip with every beat, the amplifier, the sun that leaks in and the blinking lamp, the chip that measures from dip to dip, the loose strap. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a watch that counts your heartbeat!", .4),
 ("start", "Take a green lamp and a light sensor, and lay them on your skin.", .4),
 ("back", "The light goes in, and a little of it comes back out to the sensor.", .4),
 ("blood", "Now your heart pumps. More blood rushes in, and blood swallows green light. So less comes back!", .4),
 ("wave", "Every beat makes a dip. But it is tiny, only about one part in a hundred!", .4),
 ("amp", "So an amplifier removes the steady part, and makes the small dips big.", .4),
 ("sun", "But sunlight leaks in and spoils everything! So the lamp blinks very fast. In the dark moments, a chip sees only the sun, and subtracts it.", .4),
 ("count", "Now the chip measures the time from dip to dip, and it knows how often your heart beats in a minute!", .4),
 ("loose", "Is the strap loose? Then the watch slips, and the dips get lost. So wear it snug!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a green lamp and a light sensor.", .9),
]
YELLOW = set("watch counts heartbeat green lamp light sensor skin back heart pumps blood swallows less dip dips tiny hundred amplifier steady big sunlight leaks spoils blinks dark chip subtracts time minute strap loose slips lost snug".split())
MODEL = "pulse"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def beat(k=1.0): t = e.T(.5); return k * .55 * (np.sin(2 * np.pi * 62 * t) * np.exp(-t * 16) + .7 * np.sin(2 * np.pi * 55 * np.maximum(0, t - .2)) * np.exp(-np.maximum(0, t - .2) * 20))
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def tick(): t = e.T(.06); return .8 * e.bp(e.noise(.06), 1200, 6000) * np.exp(-t * 80)
    b0 = w("blood", "pumps") - .15
    return [(w("come", "watch") + .2, beat(), .8), (w("come", "watch") + 1.0, beat(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "sensor") - .2, e.pop(), 1), (w("start", "skin") - .1, e.thud(), .5), (w("back", "in") - .1, e.sweep(400, 1100, .7, 2) * .3, .8), (w("back", "sensor") - .1, e.ding(), .8),
            *[(b0 + .8 * i, beat(), .9) for i in range(7)], (w("blood", "less") - .1, note(262), 1), (w("wave", "dip") - .1, tick(), 1), (w("wave", "tiny") - .1, note(220), 1), (w("amp", "amplifier") - .2, e.pop(), 1), (w("amp", "big") - .1, e.sweep(250, 800, .6, 2) * .3, .9),
            (w("sun", "sunlight") - .1, e.sweep(500, 1400, .8, 2) * .25, .8), (w("sun", "spoils") - .1, note(196), 1), *[(w("sun", "blinks") + .2 * i, tick(), .9) for i in range(5)], (w("sun", "chip") - .2, e.pop(), 1), (w("sun", "subtracts") - .1, e.ding(), 1),
            (w("count", "dip") - .1, tick(), 1.3), (w("count", "dip", 1) - .05, tick(), 1.3), (w("count", "minute") - .3, e.ding(), 1), (w("loose", "slips") - .1, e.whoosh(.5), .8), (w("loose", "lost") - .1, note(196), 1), (w("loose", "snug") - .2, e.clank(), .7), (w("loose", "snug") + .2, e.ding(), .8),
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "lamp") - .1, e.pop(), 1), (w("end2", "sensor") - .1, e.pop(), 1)]
