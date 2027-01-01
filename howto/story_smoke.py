"""How a smoke detector sees smoke: a lamp and a light sensor in a dark box, face to face (hardly notices), around the corner (sees nothing), grains of smoke throw the light to the sensor, the transistor and the siren, an insect and a chip that looks again, short flashes that save the battery, the test button. LINES: id, spoken text, silence after it."""
LINES = [
 ("come", "Come, let's build a nose that smells smoke while you sleep!", .4),
 ("start", "Take a small lamp and a light sensor, and put them in a dark box.", .4),
 ("face", "Point them at each other. Smoke comes in, but it blocks only a little light. The sensor hardly notices!", .4),
 ("corner", "So turn the sensor away, around the corner. Now the light flies past, and the sensor sees nothing at all.", .4),
 ("smoke", "Smoke comes in again. Its tiny grains throw the light in every direction, and some of it lands on the sensor!", .4),
 ("amp", "That makes a tiny current. A transistor turns it into a big one, and the siren screams!", .4),
 ("trick", "But steam or an insect can trick it. So a chip looks again and again, before it screams.", .4),
 ("save", "And the lamp flashes only for a moment, every few seconds. So one small battery lasts for years.", .4),
 ("test", "Press the button once a month. Then you know that it still works!", .5),
 ("end", "And what did we start with?", .1),
 ("end2", "Just a lamp and a light sensor.", .9),
]
YELLOW = set("nose smoke sleep lamp light sensor dark box blocks little hardly corner past nothing grains every direction lands tiny current transistor big siren screams steam insect trick chip again flashes moment battery years button month works".split())
MODEL = "smoke"


def sounds(tl):
    import effects as e
    L = {l["id"]: l for l in tl["lines"]}; np = e.np
    def w(i, x=None, n=0): return L[i]["t0"] if x is None else [q for q in L[i]["words"] if q[3] == x][n][1]
    def note(f): t = e.T(.4); return .2 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8)
    def siren(s): t = e.T(s); return .11 * np.sign(np.sin(2 * np.pi * 900 * t)) * (np.sin(2 * np.pi * 3.2 * t) > -.2) * np.minimum(1, t * 30) * np.minimum(1, (s - t) * 10)
    def tick(): t = e.T(.06); return .8 * e.bp(e.noise(.06), 1200, 6000) * np.exp(-t * 80)
    return [(w("come", "smoke") - .1, e.hiss(.8), .7), (w("come", "sleep") - .1, siren(1.0), .6), (w("start") - .1, e.whoosh(.5), .8), (w("start", "lamp") - .2, e.pop(), 1), (w("start", "sensor") - .2, e.pop(), 1), (w("start", "box") - .2, e.clank(), .8), (w("face", "smoke") - .1, e.hiss(.9), .7), (w("face", "notices") - .1, note(220), 1),
            (w("corner", "turn") - .1, e.whoosh(.5), .8), (w("corner", "nothing") - .1, note(262), 1), (w("smoke", "smoke") - .1, e.hiss(.9), .7), (w("smoke", "throw") - .1, e.sweep(400, 1100, .7, 2) * .3, .9), (w("smoke", "lands") - .1, e.ding(), 1), (w("amp", "current") - .1, e.zap(), .5), (w("amp", "transistor") - .2, e.pop(), 1), (w("amp", "big") - .1, e.sweep(250, 800, .5, 2) * .3, .8), (w("amp", "screams") - .1, siren(1.0), .9),
            (w("trick", "insect") - .2, e.squeal(.5), .35), (w("trick", "chip") - .2, e.pop(), 1), (w("trick", "again") - .1, tick(), 1.2), (w("trick", "again") + .3, tick(), 1.2), (w("trick", "screams") - .1, siren(.7), .7), (w("save", "flashes") - .1, tick(), 1.2), (w("save", "battery") - .2, e.clank(), .9), (w("save", "years") - .1, e.ding(), .9),
            (w("test") - .1, e.whoosh(.5), .8), (w("test", "press") - .1, tick(), 1.2), (w("test", "works") - .3, siren(.8), .7), (w("end") - .1, e.whoosh(.5), .8), (w("end2") - .1, e.whoosh(.5), .9), (w("end2", "lamp") - .1, e.pop(), 1), (w("end2", "sensor") - .1, e.pop(), 1)]
