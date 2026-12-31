"""Headphones that make silence: a speaker that pushes and pulls the air, a second one that does the opposite, a noisy bus nobody can predict, a microphone outside, an amplifier that turns the wave upside down, noise + mirror wave = nothing, a clap gets through, the music stays. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build headphones that make silence!", .4),
 ("start", "Take one speaker. It pushes the air, and pulls it back. This shaking travels to your ear, and you hear a sound.", .35),
 ("two", "Now add a second speaker that does exactly the opposite. When one pushes, the other one pulls. So the air stays still. Silence!", .4),
 ("bus", "But a noisy bus? Nobody knows what its next sound will be!", .4),
 ("mic", "So put a tiny microphone on the outside of the headphones. It hears the noise first.", .35),
 ("flip", "An amplifier turns the wave upside down. Up becomes down, and down becomes up.", .35),
 ("fast", "It has to be quick! But electricity is much faster than sound, so it wins the race.", .35),
 ("sum", "Now the little speaker at your ear plays the upside down wave. Noise plus its mirror picture, and almost nothing is left!", .45),
 ("clap", "A sudden clap still gets through, it is too short. But the deep hum of a bus or a plane is gone.", .35),
 ("music", "And your music? It is simply added on top, so it stays.", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just one speaker.", .9),
]
YELLOW = set("headphones silence speaker pushes pulls air ear sound second opposite still noisy bus nobody next microphone outside first amplifier upside down up quick faster wins mirror nothing clap short deep hum gone music added stays one".split()) - {"one"}
MODEL = "quiet"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f, a=.2): t = e.T(.4); return a * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def hum(d, f=95, a=.16): t = e.T(d); k = np.minimum(1, np.minimum(t / .15, (d - t) / .15)); return a * k * (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.02 * t) + .3 * np.sin(2 * np.pi * f * .5 * t))
    def snap(): t = e.T(.12); return .7 * e.bp(e.noise(.12), 800, 5000) * np.exp(-t * 45)
    m = w("music", "added")
    return [(.05, hum(max(.4, w("come", "headphones") + .2)), .9), (w("come", "silence") - .1, e.ding(), .8), (w("start") - .1, e.whoosh(.5), .8), (w("start", "speaker") - .3, e.clank(), .8), (w("start", "pushes") - .1, hum(max(.6, w("start", "ear") - w("start", "pushes")), 170), .9), (w("start", "sound") - .1, note(587), 1),
            (w("two", "second") - .3, e.clank(), .8), (w("two", "opposite") - .1, note(392), .9), (w("two", "pushes") - .1, e.pop(), .7), (w("two", "pulls") - .1, e.pop(), .7), (w("two", "still") - .1, e.sweep(500, 150, .5, 4) * .3, .9), (w("two", "silence") - .1, e.ding(), .8),
            (w("bus") - .1, e.whoosh(.5), .7), (w("bus", "bus") - .3, hum(max(.8, L["bus"]["words"][-1][2] - w("bus", "bus")), 80), 1.1), (w("bus", "nobody") - .1, note(330), 1),
            (w("mic") - .1, e.whoosh(.5), .8), (w("mic", "microphone") - .3, e.pop(), 1), (w("mic", "first") - .1, note(784), 1), (w("flip", "amplifier") - .3, e.clank(), .9), (w("flip", "upside") - .1, e.sweep(400, 1000, .4, 3) * .3, .9), (w("flip", "up") - .1, note(784), .9), (w("flip", "down", -1) - .1, note(392), .9),
            (w("fast", "quick") - .1, e.whoosh(.4), .9), (w("fast", "faster") - .1, e.zap(), .6), (w("fast", "wins") - .1, e.ding(), .9), (w("sum", "plays") - .1, hum(max(.5, w("sum", "nothing") - w("sum", "plays")), 95), .8), (w("sum", "nothing") - .1, e.sweep(500, 120, .6, 4) * .3, 1),
            (w("clap", "clap") - .05, snap(), 1), (w("clap", "clap") + .1, snap(), .8), (w("clap", "gone") - .1, e.sweep(400, 150, .5, 4) * .3, .8), *[(m - .1 + .16 * i, note(f), .9) for i, f in enumerate((523, 659, 784, 1046, 784, 659, 784, 1046))],
            (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "speaker") - .1, e.clank(), 1)]
