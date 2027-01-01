"""How a TV remote works: a lamp, a button and a sensor, light that eyes can't see, the sun that disturbs, the fast blinking, pauses as zeros and ones, a pattern for every button, the bounce from the ceiling. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a remote that talks with invisible light!", .4),
 ("start", "Take a lamp and a button. On the TV, there's a sensor that feels light. Press, and the TV turns on!", .4),
 ("ir", "But a flashing lamp is annoying. So use an LED with light that your eyes can't see. Many phone cameras can! Try it at home.", .4),
 ("sun", "But the sun sends the same invisible light. Now the sensor is confused, all day long!", .4),
 ("blink", "So let the LED blink, thirty eight thousand times every second. The sensor listens only to this rhythm, and ignores the sun.", .4),
 ("code", "And how do you send different buttons? With pauses! A short pause is a zero, a long pause is a one.", .4),
 ("num", "So every button gets its own pattern. This one means louder. This one, next channel. And this one, off!", .9),
 ("wall", "And light bounces. So you can even point at the ceiling, and it still works!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a lamp and a button.", .9),
]
YELLOW = set("remote invisible light lamp button sensor press on annoying led eyes cameras sun confused blink thirty eight thousand rhythm ignores pauses short zero long one pattern louder next channel off bounces ceiling works".split())
MODEL = "remote"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def tick(): t = e.T(.06); return .8 * e.bp(e.noise(.06), 1200, 6000) * np.exp(-t * 80)
    return [(w("come", "remote") - .1, tick(), 1), (w("come", "remote") + .1, note(660), 1), (w("start") - .1, e.whoosh(.5), .8), (w("start", "lamp") - .2, e.clank(), .9), (w("start", "sensor") - .2, e.pop(), 1), (w("start", "press") - .1, tick(), 1.2), (w("start", "turns") - .1, e.ding(), 1),
            (w("ir", "flashing") - .1, tick(), .8), (w("ir", "annoying") - .1, note(262), 1), (w("ir", "led") - .2, e.pop(), 1), (w("ir", "cameras") - .2, e.clank(), .8), (w("ir", "can", 0) - .1, e.ding(), .8), (w("sun", "sun") - .2, e.ding(), .9), (w("sun", "confused") - .1, e.sweep(300, 900, .4, 4) * .3, .9), (w("sun", "confused") + .4, e.sweep(900, 300, .4, 4) * .3, .9),
            (w("blink", "blink") - .1, e.sweep(400, 1400, 1.0, 3) * .28, .9), (w("blink", "rhythm") - .2, e.pop(), 1), (w("blink", "ignores") - .1, e.ding(), 1), (w("code", "pauses") - .2, e.pop(), .9), (w("code", "zero") - .1, note(440), 1), (w("code", "one") - .1, note(660), 1),
            *[(w("num", x) - .15, tick(), 1.2) for x in ("louder", "next", "off")], (w("num", "louder"), note(523), 1), (w("num", "next"), note(659), 1), (w("num", "off"), e.sweep(600, 200, .5, 2) * .3, .9), (w("wall", "bounces") - .1, e.pop(), .9), (w("wall", "ceiling") - .1, e.whoosh(.5), .8), (w("wall", "works") - .1, e.ding(), 1), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "lamp") - .1, e.clank(), 1)]
