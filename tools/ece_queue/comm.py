import math
from .core import add, eng, num
from .sc import scene, I, sig, scope, radio, flow, txt, arrow, line, box, sub, noise


def _bits(k, b):
    return format((k * 2654435761) % (2 ** b), f"0{b}b")


def link(lbl_tx="Wi-Fi router", lbl_rx="laptop", tx="router", rx="laptop", y=200):
    """transmitter on the left, receiver on the right, radio waves between."""
    return [I(tx, 140, y, label=lbl_tx, ly=95, s=0.9), I(rx, 860, y, label=lbl_rx, ly=95, s=0.9), radio(220, y - 40, r=560, n=6, speed=4)]


def run():
    # 1. M-QAM bits/symbol
    for m in [4, 16, 64, 256, 1024, 4096]:
        b = int(math.log2(m))
        v = scene(link(),
                  flow([(250, 330), (750, 330)], labels=[_bits(k, b) for k in range(3)], n=3 if b <= 6 else 2, speed=4, line=False),
                  txt(500, 400, "each packet = ONE symbol", s=34, color="dim", until=0),
                  sub({"kind": "qam", "m": m, "pick": 5, "pick_at": 1}, 170, 380, 660, 520, at=1))
        add(f"com_qam_bits_{m}", "comm", "y3", "QAM bits per symbol", f"Wi-Fi uses {m}-QAM. How many bits does ONE symbol carry?", v,
            [("Each dot = one amplitude + phase", f"Look at the constellation: {m} dots. Each dot is one amplitude and phase the radio can send."),
             ("Pick 1 of M dots = log₂M bits", f"Sending one symbol means picking one dot out of {m}. That choice carries log base two of {m} bits."),
             (f"2^{b} = {m}", f"Two to the {b} is {m}.")],
            f"{b} bits per symbol", f"Why does {m}-QAM need a stronger signal?", question=f"{m}-QAM → bits?")
    for m, rs in [(16, 10e6), (64, 20e6), (256, 5e6), (4, 1e6), (1024, 2e6)]:
        b = int(math.log2(m)); r = b * rs
        v = scene(link(),
                  flow([(250, 330), (750, 330)], labels=[_bits(k + 3, b) for k in range(3)], n=3 if b <= 6 else 2, speed=6, line=False),
                  sub({"kind": "qam", "m": m, "pick": 9, "pick_at": 0}, 40, 400, 520, 420, at=1, until=1),
                  I("clock", 760, 560, at=2, s=1.3, label=f"{num(rs / 1e6)} million symbols / s", ly=105),
                  txt(500, 800, f"{b} bits  ×  {num(rs / 1e6)} M symbols/s", at=2, s=44, color="hi"))
        add(f"com_qam_rate_{m}_{rs:.0e}", "comm", "gate", "Symbol rate to bit rate", f"{m}-QAM at {num(rs / 1e6)} million symbols per second. Bit rate?", v,
            [(f"{m}-QAM → {b} bits/symbol", f"Each packet flying across is one symbol: one of {m} dots, so {b} bits."),
             (f"R b = {b} × {num(rs / 1e6)} M", f"The clock sends {num(rs / 1e6)} million of those symbols every second. Multiply.")],
            f"R b = {eng(r, 'bps')}", "What limits how high M can go?", question="R b = ?")
    add("com_wifi_ofdm", "comm", "real", "How Wi-Fi sends data", "How does Wi-Fi push 1 Gbps through the air? QAM + OFDM.",
        scene(link(), sub({"kind": "qam", "mode": "ofdm", "n": 8}, 80, 300, 840, 600, at=1),
              flow([(250, 330), (750, 330)], labels=["QAM"] * 4, n=4, speed=6, line=False, until=0)),
        [("Split the channel into many subcarriers", "Wi-Fi splits its channel into hundreds of narrow subcarriers. Watch them appear: that's OFDM."),
         ("They overlap but stay orthogonal", "They overlap, but each one's peak sits on the others' zero crossings, the dashed lines, so they don't interfere."),
         ("Each subcarrier carries QAM symbols", "Each subcarrier carries its own QAM symbol, up to 1024-QAM in Wi-Fi 6. Many slow streams add up to gigabits.")],
        "OFDM subcarriers, each with QAM", "Why does OFDM survive echoes in a room?", puzzle=False)
    # 2. Shannon capacity: a pipe whose width is bandwidth, noise inside it
    for bw, snr_db in [(1e6, 30), (20e6, 20), (3e3, 30), (100e6, 10), (5e6, 0), (40e6, 25)]:
        snr = 10 ** (snr_db / 10); c = bw * math.log2(1 + snr); nz = min(0.9, 1 / math.sqrt(snr) * 1.5)
        v = scene(I("tower", 90, 420, label="transmitter", ly=120), I("phone", 910, 420, label="receiver", ly=120),
                  box(170, 250, 660, 340, fill="#eef5fc", color="cyan", sw=5),
                  txt(500, 215, f"channel: bandwidth B = {eng(bw, 'Hz')}", s=36, color="cyan"),
                  sig((190, 420), (810, 420), wave="bits", bits="1011001101", cyc=1, amp=90, color="green", speed=0.01, until=1),
                  sig((190, 420), (810, 420), wave="bits", bits="1011001101", cyc=1, amp=90, noise=nz, color="green", speed=0.01, at=2),
                  noise(190, 270, 620, 300, n=int(10 + 60 * nz), at=2),
                  txt(500, 640, f"signal {num(snr)}× stronger than noise", s=38, color="red", at=2),
                  txt(500, 760, f"C = {eng(bw, 'Hz')} × log₂(1 + {num(snr)})", s=40, color="hi", at=3, mono=True))
        add(f"com_shannon_{bw:.0e}_{snr_db}", "comm", "gate", "Shannon capacity", f"Bandwidth {eng(bw, 'Hz')}, SNR {snr_db} dB. Max error-free data rate?", v,
            [("Shannon: C = B log₂(1+SNR)", "Think of the channel as a pipe. Its width is the bandwidth. Shannon: capacity is B times log two of one plus SNR."),
             (f"{snr_db} dB → SNR = {num(snr)}", f"Now noise gets in. {snr_db} dB means the signal is {num(snr)} times stronger than the noise."),
             (f"log₂({num(1 + snr)}) = {num(math.log2(1 + snr))}", "Take log base two and multiply by the bandwidth.")],
            f"C ≈ {eng(c, 'bps')}", "Doubling bandwidth or doubling SNR: which helps more?", question="C = ?")
    # 3. Nyquist: sample a wave on a scope
    for fmax in [4e3, 20e3, 3.4e3, 1e6, 22.05e3]:
        v = scene(I("mic", 120, 190, s=0.9), sig((190, 190), (420, 190), wave="voice", cyc=3, amp=50, color="cyan"), I("adc", 520, 190, text="sampler"),
                  scope(150, 380, w=700, h=200, wave="sin", cyc=3, title=f"highest frequency: {eng(fmax, 'Hz')}", still=True, until=0),
                  scope(150, 380, w=700, h=200, wave="sin", cyc=3, samples=6, still=True, at=1, title="2 samples every cycle"),
                  scope(150, 660, w=700, h=160, wave="sin", cyc=3, samples=4, still=True, at=1, color="red", title="fewer: the wave is lost"),
                  txt(500, 870, f"f s = 2 × {eng(fmax, 'Hz')}", s=44, color="hi", at=2))
        add(f"com_nyq_{fmax:.0f}", "comm", "y2", "Nyquist sampling", f"A signal has frequencies up to {eng(fmax, 'Hz')}. Minimum sampling rate?", v,
            [("At least 2 samples per cycle", "Watch the dots. With two samples in every cycle the wave can be rebuilt. With fewer, it's lost."),
             ("f s ≥ 2 f max", "So sample at least twice the highest frequency. That's the Nyquist rate.")],
            f"f s = {eng(2 * fmax, 'Hz')}", "Why does audio use 44.1 kHz, not exactly 40 kHz?", question="f s = ?")
    for f, fs in [(7e3, 10e3), (9e3, 8e3), (60, 50), (15e3, 20e3), (900, 1000)]:
        k = round(f / fs); fa = abs(f - k * fs)
        cyc = 9; ns = max(3, round(cyc * fs / f))
        v = scene(I("wheel", 500, 190, spin=37, s=1.1, label="a fast wheel, filmed by a slow camera", ly=110),
                  scope(150, 400, w=700, h=240, wave="sin", cyc=cyc, still=True, title=f"real tone: {eng(f, 'Hz')}", color="#93a0b8", until=0),
                  scope(150, 400, w=700, h=240, wave="sin", cyc=cyc, still=True, color="#93a0b8", at=1),
                  scope(150, 400, w=700, h=240, wave="sin", cyc=cyc, samples=ns, still=True, trace=False, at=1, bg=False, title=f"samples at {eng(fs, 'Hz')}"),
                  txt(500, 690, "the dots trace a SLOW wave", s=38, color="red", at=2),
                  scope(150, 400, w=700, h=240, wave="sin", cyc=cyc * fa / f, ph0=0.5 if f < k * fs else 0, still=True, color="red", at=2, trace=True, bg=False),
                  txt(500, 760, f"|{eng(f, 'Hz')} − {k} × {eng(fs, 'Hz')}|", s=44, color="hi", at=3, mono=True))
        add(f"com_alias_{f:.0f}_{fs:.0f}", "comm", "gate", "Aliasing", f"A {eng(f, 'Hz')} tone is sampled at {eng(fs, 'Hz')}. What frequency do you hear?", v,
            [(f"f s/2 = {eng(fs / 2, 'Hz')} < {eng(f, 'Hz')}", "The sampler only grabs a few dots per cycle. The tone is above half the sampling rate."),
             ("It folds: |f − k·f s|", "Join the dots: they trace a much slower wave. The tone folds back."),
             (f"|{eng(f, '')} − {k}×{eng(fs, '')}|", "Its frequency is the distance to the nearest multiple of the sampling rate.")],
            f"You hear {eng(fa, 'Hz')}", "This is why wagon wheels spin backwards on video. Why?", question="f heard = ?")
    # 4. AM / FM: voice + carrier -> modulated wave on the antenna
    for m, pc in [(0.5, 100), (1.0, 50), (0.8, 1000), (0.3, 10)]:
        pt = pc * (1 + m * m / 2); ps = pt - pc; sbh = 260 * (m * m / 4)
        v = scene(I("mic", 90, 130, s=0.8), scope(170, 60, w=260, h=140, wave="sin", cyc=1, title="voice"),
                  I("osc", 90, 330), scope(170, 260, w=260, h=140, wave="sin", cyc=10, title="carrier"),
                  I("mixer", 540, 230), line((430, 130), (540, 130), (540, 185)), line((430, 330), (540, 330), (540, 275)),
                  scope(610, 160, w=300, h=150, wave="am", cyc=14, fm=1, m=m, title=f"AM, m = {m}"), I("antenna", 950, 140, len=100, s=0.7),
                  box(150, 470, 700, 330, fill="#f7fafc", at=1), line((180, 760), (820, 760), at=1),
                  box(480, 760 - 260, 40, 260, fill="#0077b6", color="cyan", at=1), txt(500, 785, "carrier", s=28, color="dim", at=1),
                  box(380, 760 - sbh, 40, sbh, fill="#0a9b55", color="green", at=3, hl=3), box(580, 760 - sbh, 40, sbh, fill="#0a9b55", color="green", at=3, hl=3),
                  txt(500, 830, "sidebands carry the voice", s=32, color="green", at=3),
                  txt(500, 880, f"P t = {pc} × (1 + {num(m * m)}/2)", s=38, color="hi", at=2, mono=True))
        add(f"com_am_{m}_{pc}", "comm", "y3", "AM power", f"AM: carrier {pc} W, modulation index {m}. Total power? How much carries the message?", v,
            [("P t = P c (1 + m²/2)", "Your voice shapes the height of the fast carrier. That's AM. The power splits into the carrier and two sidebands."),
             (f"= {pc} × (1 + {num(m * m / 2)})", "Total power is carrier power times one plus m squared over two."),
             ("Sidebands = the message", "Look at the spectrum: only the green sidebands carry the voice. The big carrier carries nothing.")],
            f"P t = {num(pt)} W, sidebands {num(ps)} W", "Why is DSB-SC more efficient?", question="P t = ?")
    for df, fm in [(75e3, 15e3), (5e3, 3e3), (50e3, 10e3), (2.5e3, 5e3)]:
        bw = 2 * (df + fm)
        v = scene(I("mic", 90, 140, s=0.8), scope(170, 70, w=300, h=150, wave="sin", cyc=1, title=f"voice up to {eng(fm, 'Hz')}"),
                  arrow((480, 145), (560, 145)), scope(570, 70, w=330, h=150, wave="fm", cyc=12, fm=1, beta=5, title="FM: the spacing changes"),
                  box(150, 360, 700, 380, fill="#f7fafc", at=1), line((180, 680), (820, 680), at=1),
                  [box(500 + k * 46 - 14, 680 - h, 28, h, fill="#0077b6", color="cyan", at=1) for k, h in [(-5, 40), (-4, 80), (-3, 130), (-2, 170), (-1, 120), (0, 90), (1, 120), (2, 170), (3, 130), (4, 80), (5, 40)]],
                  arrow((500, 620), (500 - 3 * 46, 620), label=f"Δf = {eng(df, 'Hz')}", ls=28, at=1, color="violet"),
                  arrow((270, 400), (730, 400), at=2, color="hi"), arrow((730, 400), (270, 400), at=2, color="hi"),
                  txt(500, 800, f"B ≈ 2 × ({eng(df, '')} + {eng(fm, '')})", s=42, color="hi", at=2, mono=True))
        add(f"com_fm_{df:.0f}_{fm:.0f}", "comm", "y3", "FM bandwidth (Carson)", f"FM: deviation {eng(df, 'Hz')}, audio up to {eng(fm, 'Hz')}. Bandwidth?", v,
            [("Carson's rule", "In FM the voice squeezes and stretches the wave. The frequency swings by the deviation, and the spectrum spreads."),
             (f"2 × ({eng(df, '')} + {eng(fm, '')})", "Carson's rule: total width is about two times deviation plus the highest audio frequency.")],
            f"B ≈ {eng(bw, 'Hz')}", "What is the modulation index β here?", question="B = ?")
    # 5. dB: a small amplifier, small wave in, big wave out
    for x, kind in [(2, "p"), (10, "v"), (100, "p"), (0.5, "p"), (1000, "v"), (1e6, "p")]:
        db = 10 * math.log10(x) if kind == "p" else 20 * math.log10(x)
        vr = math.sqrt(x) if kind == "p" else x
        vin = 30 if vr >= 1 else 80; vout = max(10, min(150, vin * vr))
        v = scene(I("amp", 500, 260, s=1.4), sig((70, 260), (410, 260), cyc=2, amp=vin, color="cyan", label="in"),
                  sig((600, 260), (950, 260), cyc=2, amp=vout, color="green", label="out"),
                  txt(500, 470, f"{'power' if kind == 'p' else 'voltage'} ratio = {num(x)}", s=46, color="text"),
                  txt(500, 600, "dB = 10 log₁₀(P ratio)" if kind == "p" else "dB = 20 log₁₀(V ratio)", s=46, color="cyan", at=1, mono=True),
                  txt(500, 720, f"log₁₀({num(x)}) = {num(math.log10(x))}", s=44, color="hi", at=2, mono=True))
        add(f"com_db_{x}_{kind}", "comm", "y1", "Decibels", f"A {'power' if kind == 'p' else 'voltage'} ratio of {num(x)}. How many dB?", v,
            [("Power: 10 log, voltage: 20 log", "Decibels compare output to input. For power use ten log. For voltage, twenty log, because power goes as voltage squared."),
             (f"log₁₀({num(x)}) = {num(math.log10(x))}", "Take the log.")],
            f"{num(db)} dB", "What's −3 dB as a power ratio?", question="dB = ?")
    # 6. real world comm
    stations = [("cyan", 0), ("violet", 1), ("green", 2), ("red", 3)]
    sats = [(150, 130), (400, 70), (650, 90), (880, 170)]
    rw = [("com_rw_fm", "FM radio", "How does your FM radio pick ONE station out of 50?",
           scene([I("tower", 80 + k * 70, 150, s=0.55, color=c) for c, k in stations], [radio(110 + k * 70, 110, r=480, n=3, speed=3, color=c, dir=20) for c, k in stations],
                 I("radioset", 840, 200, label="your radio", ly=90),
                 scope(60, 380, w=270, h=150, wave="am", cyc=30, fm=4, m=0.9, title="all stations", at=1),
                 I("mixer", 420, 455, at=1), I("osc", 420, 610, at=1, label="tuning knob", ly=80), line((420, 565), (420, 500), at=1),
                 I("filter", 600, 455, band=True, at=2, hl=2), scope(700, 380, w=250, h=150, wave="fm", cyc=8, fm=1, beta=3, title="one station", at=2),
                 I("speaker", 830, 720, on=True, at=3), sig((560, 720), (780, 720), wave="voice", cyc=3, amp=40, at=3)),
           [("Superheterodyne", "The antenna catches every station at once. The tuning knob changes a local oscillator."), ("Every station is shifted to 10.7 MHz", "The mixer shifts the station you want to a fixed 10.7 megahertz."),
            ("A fixed sharp filter keeps only it", "A fixed, sharp filter there passes only that one station, and the speaker plays it.")],
           "Superhet: mix to IF, filter, demodulate", "LO frequency to receive 98.3 MHz?"),
          ("com_rw_gps", "GPS", "How does your phone know where you are using GPS?",
           scene(I("earth", 500, 800), [I("satellite", x, y, s=0.7, bob=6) for x, y in sats], I("phone", 500, 470, s=0.7, label="you", ly=95),
                 [flow([(x, y + 30), (500, 410)], n=2, speed=8, labels=["t"], color="violet", at=1) for x, y in sats],
                 txt(500, 640, "distance = delay × 3×10⁸ m/s", s=40, color="hi", at=2),
                 txt(500, 710, "4 distances → x, y, z, clock", s=40, color="green", at=3)),
           [("Satellites broadcast exact time", "Each satellite broadcasts its atomic clock time and position."), ("Distance = delay × c", "Your phone measures how late each time stamp arrives. One microsecond is 300 metres!"),
            ("4 unknowns → 4 satellites", "Four distances pin down x, y, z, and the phone's own clock error.")],
           "Timing + trilateration with 4 satellites", "Why must GPS correct for relativity?"),
          ("com_rw_bt", "Bluetooth hopping", "Bluetooth and Wi-Fi share 2.4 GHz. Why don't they jam each other?",
           scene(I("phone", 120, 170, s=0.8, label="phone", ly=100), I("ear", 880, 170, s=1.1, label="earbuds", ly=100), radio(180, 150, r=640, n=5, speed=5, color="cyan"),
                 line((80, 700), (920, 700)), txt(500, 760, "2.400 GHz  →  2.480 GHz", s=32, color="dim"),
                 box(300, 420, 250, 280, fill="#fde2e2", color="red"), txt(425, 400, "Wi-Fi busy", s=30, color="red"),
                 flow([(110, 640), (640, 640), (210, 640), (830, 640), (160, 640), (700, 640), (880, 640)], n=1, r=22, speed=14, color="cyan", line=False, at=1),
                 txt(500, 860, "1600 hops / s, skipping the red zone", s=36, color="hi", at=2)),
           [("Frequency hopping", "Bluetooth hops between 79 channels, 1600 times a second. Watch the blue dot jump."), ("Adaptive: avoid busy channels", "Adaptive hopping marks the channels Wi-Fi is using, the red zone, and skips them.")],
           "Adaptive frequency hopping spread spectrum", "How long does Bluetooth stay on one channel?"),
          ("com_rw_fiber", "Optical fibre", "How does light stay inside a bent glass fibre?",
           scene(I("fibre", 80, 400, len=840), txt(500, 310, "cladding  n = 1.46", s=34, color="dim"), txt(500, 480, "core  n = 1.48", s=34, color="cyan"),
                 line((80, 400), (200, 375), (330, 425), (460, 375), (590, 425), (720, 375), (850, 425), (920, 410), color="red", w=4, at=1),
                 flow([(80, 400), (200, 375), (330, 425), (460, 375), (590, 425), (720, 375), (850, 425), (920, 410)], n=4, r=12, speed=10, color="red", line=False, at=1),
                 txt(500, 620, "shallow angle at the wall → bounces back", s=36, color="hi", at=2), txt(500, 700, "loss ≈ 0.2 dB per km", s=36, color="green", at=2)),
           [("Core is denser than cladding", "The glass core has a slightly higher refractive index than the cladding around it."), ("Hits the wall at a shallow angle → reflects totally", "Light hitting the boundary beyond the critical angle reflects totally, again and again. Loss is only about 0.2 dB per kilometre.")],
           "Total internal reflection", "Critical angle for n = 1.48 / 1.46?"),
          ("com_rw_handoff", "Mobile handoff", "You're on a call in a moving train. How does the call not drop?",
           scene(I("tower", 140, 220, label="tower A", ly=120), I("tower", 860, 220, label="tower B", ly=120), radio(140, 150, r=420, n=4, speed=3, dir=60), radio(860, 150, r=420, n=4, speed=3, dir=120, color="green"),
                 line((60, 640), (940, 640)), I("train", 300, 590, move=[400, 0], mdur=160, s=0.9),
                 box(330, 720, 60, 120, fill="#0077b6", at=1), box(610, 720, 60, 120, fill="#0a9b55", at=1), txt(360, 870, "A", s=30, at=1), txt(640, 870, "B", s=30, at=1),
                 arrow((420, 420), (580, 420), label="switch!", color="hi", at=2)),
           [("Phone keeps measuring neighbour cells", "As the train moves, your phone keeps measuring both towers: A getting weaker, B getting stronger."), ("Network switches before A gets too weak", "When tower B is stronger by a margin, the network hands the call over in milliseconds.")],
           "Handover between cells", "Why are cells hexagons in textbooks?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "comm", "real", topic, hook, v, ex, ans, cta, puzzle=False)
    # 7. antenna length: the antenna grows to a quarter of the wave
    for f in [100e6, 2.4e9, 900e6, 27e6, 433e6]:
        lam = 3e8 / f
        v = scene(I("tower", 90, 300), sig((160, 300), (900, 300), cyc=2, amp=90, color="violet"),
                  arrow((160, 450), (530, 450), at=1, color="violet", label=f"λ = {eng(lam, 'm')}"), arrow((530, 450), (160, 450), at=1, color="violet"),
                  I("antenna", 500, 700, len=92, at=2, hl=2),
                  arrow((600, 760), (600, 668), at=2, color="hi", label="λ/4", ls=34),
                  txt(500, 860, f"λ = 3×10⁸ / {eng(f, 'Hz')}", s=40, color="hi", at=1, mono=True))
        add(f"com_ant_{f:.0e}", "comm", "y2", "Antenna length", f"How long should a quarter-wave antenna be for {eng(f, 'Hz')}?", v,
            [("λ = c / f", f"One full wave stretches c over f: {eng(lam, 'metres')}."), ("Quarter wave resonates", "An antenna a quarter of that wave long resonates, like a guitar string of the right length.")],
            f"≈ {eng(lam / 4, 'm')}", "Why are 5G phone antennas so tiny?", question="λ/4 = ?")
