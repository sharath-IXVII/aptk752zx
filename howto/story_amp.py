"""How a whisper gets loud: battery and speaker, a microphone with a skin, a coil and a magnet, a current that is too weak, a tap in a pipe, a transistor. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build something that makes a whisper loud!", .4),
 ("start", "Take a battery and a speaker. Touch them together, and it clicks! The current moves its cone.", .35),
 ("mic", "Now whisper into a microphone. A thin skin shakes, and shakes a coil at a magnet. Out comes a current that shakes the same way.", .35),
 ("weak", "But it's tiny! The speaker stays silent.", .4),
 ("tap", "So don't push with it. Let it turn a tap! A small hand can rule a big river.", .4),
 ("tran", "For electricity, that tap is a transistor. The battery sends a big current to this leg. The tiny one goes to the middle, and opens it.", .35),
 ("same", "The whisper goes up, and the big current goes up. It goes down, and the big one follows. The same wave, but a hundred times stronger!", .4),
 ("loud", "And now, everybody in the last row can hear you!", .45),
 ("truth", "The power comes from the battery. The whisper only steers.", .4),
 ("more", "The same trick sits in every radio, and in your phone.", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a battery and a speaker.", .9),
]
YELLOW = set("whisper loud battery speaker clicks cone microphone skin coil magnet tiny silent tap small big river transistor middle opens up down same hundred everybody hear power steers radio phone".split())
MODEL = "amp"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def tick(): t = e.T(.05); return .5 * e.bp(e.noise(.05), 1500, 6000) * np.exp(-t * 90)
    def whis(s): t = e.T(s); return .30 * e.bp(e.noise(s), 1800, 6000) * (.5 + .5 * np.sin(2 * np.pi * 3.1 * t)) * np.minimum(1, t * 6) * np.minimum(1, (s - t) * 6)
    def note(f, s=.4): t = e.T(s); return .22 * (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .25 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 5)
    tune = lambda t0, g, k=.17: [(t0 + k * i, note(f), g) for i, f in enumerate((523, 659, 784, 1046, 784, 1046))]
    return [(w("come", "whisper") - .3, whis(.7), .7), *tune(w("come", "loud") - .1, .8, .13), (w("start") - .1, e.whoosh(.5), .8), (w("start", "battery") - .2, e.clank(), .8), (w("start", "speaker") - .2, e.pop(), 1), (w("start", "clicks") - .12, tick(), 1.6), (w("start", "clicks") - .10, e.thud(), .8),
            (w("mic") - .1, e.whoosh(.5), .7), (w("mic", "microphone") - .2, e.pop(), 1), (w("mic", "whisper"), whis(1.0), .7), (w("mic", "skin") - .1, whis(1.4), .6), (w("mic", "coil") - .2, e.pop(), .9), (w("mic", "magnet") - .2, e.clank(), .8), (w("mic", "current") - .1, e.zap(), .4),
            (w("weak", "tiny") - .1, e.sweep(500, 220, .4, 4) * .3, .9), (w("weak", "speaker") - .2, e.pop(), .9), (w("tap") - .1, e.whoosh(.5), .7), (w("tap", "tap") - .3, e.clank(), .9), (w("tap", "hand") - .2, tick(), 1.2), (w("tap", "river") - .5, e.hiss(1.4), .9),
            (w("tran", "transistor") - .3, e.ding(), 1), (w("tran", "transistor") - .35, e.pop(), 1), (w("tran", "battery") - .2, e.clank(), .8), (w("tran", "tiny") - .2, tick(), 1.2), (w("tran", "opens") - .1, e.zap(), .6), (w("tran", "opens"), note(659), 1),
            (w("same", "up") - .1, e.sweep(300, 700, .4, 2) * .3, .9), (w("same", "down") - .1, e.sweep(700, 300, .4, 2) * .3, .9), *tune(w("same", "hundred") - .1, .9), *tune(w("loud") + .1, 1.2), *tune(w("loud", "last"), 1.2), (w("loud", "hear"), e.ding(), 1),
            (w("truth", "battery") - .1, e.clank(), 1), (w("truth", "whisper") - .1, whis(.8), .7), (w("more") - .1, e.whoosh(.5), .8), (w("more", "radio") - .3, e.pop(), 1), *tune(w("more", "radio"), .7, .13), (w("more", "phone") - .3, e.pop(), 1), (w("more", "phone"), e.ding(), .9),
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "battery") - .1, e.pop(), .9), (w("end2", "speaker") - .1, tick(), 1.5)]
