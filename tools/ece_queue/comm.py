import math
from .core import add, eng, num


def run():
    # 1. M-QAM bits/symbol and data rate
    for m in [4, 16, 64, 256, 1024, 4096]:
        b = int(math.log2(m))
        add(f"com_qam_bits_{m}", "comm", "y3", "QAM bits per symbol", f"Wi-Fi uses {m}-QAM. How many bits does ONE symbol carry?",
            {"kind": "qam", "m": min(m, 64), "pick": 5, "pick_at": 2},
            [("Each dot = one amplitude + phase", "Each dot in the constellation is one combination of amplitude and phase."),
             ("Pick 1 of M dots = log₂M bits", f"Picking one dot out of {m} carries log base two of {m} bits."),
             (f"2^{b} = {m}", f"Two to the {b} is {m}.")],
            f"{b} bits per symbol", f"Why does {m}-QAM need a stronger signal?", question=f"{m}-QAM → bits?")
    for m, rs in [(16, 10e6), (64, 20e6), (256, 5e6), (4, 1e6), (1024, 2e6)]:
        b = int(math.log2(m)); r = b * rs
        add(f"com_qam_rate_{m}_{rs:.0e}", "comm", "gate", "Symbol rate to bit rate", f"{m}-QAM at {num(rs / 1e6)} million symbols per second. Bit rate?",
            {"kind": "qam", "m": min(m, 64), "pick": 9, "pick_at": 1},
            [(f"{m}-QAM → {b} bits/symbol", f"{m}-QAM carries {b} bits per symbol."), (f"R b = {b} × {num(rs / 1e6)} M", "Bit rate is bits per symbol times symbols per second.")],
            f"R b = {eng(r, 'bps')}", "What limits how high M can go?", question="R b = ?")
    add("com_wifi_ofdm", "comm", "real", "How Wi-Fi sends data", "How does Wi-Fi push 1 Gbps through the air? QAM + OFDM.",
        {"kind": "qam", "mode": "ofdm", "n": 8},
        [("Split the channel into many subcarriers", "Wi-Fi splits its channel into hundreds of narrow subcarriers. That's OFDM."),
         ("They overlap but stay orthogonal", "They overlap, but each one's peak sits on the others' zero crossings, so they don't interfere."),
         ("Each subcarrier carries QAM symbols", "Each subcarrier carries its own QAM symbol, up to 1024-QAM in Wi-Fi 6. Many slow streams add up to gigabits.")],
        "OFDM subcarriers, each with QAM", "Why does OFDM survive echoes in a room?", puzzle=False)
    # 2. Shannon capacity
    for bw, snr_db in [(1e6, 30), (20e6, 20), (3e3, 30), (100e6, 10), (5e6, 0), (40e6, 25)]:
        snr = 10 ** (snr_db / 10); c = bw * math.log2(1 + snr)
        add(f"com_shannon_{bw:.0e}_{snr_db}", "comm", "gate", "Shannon capacity", f"Bandwidth {eng(bw, 'Hz')}, SNR {snr_db} dB. Max error-free data rate?",
            {"kind": "steps", "lines": [{"t": "C = B log₂(1 + SNR)", "at": 1}, {"t": f"SNR = 10^({snr_db}/10) = {num(snr)}", "at": 2}, {"t": f"log₂({num(1 + snr)}) = {num(math.log2(1 + snr))}", "at": 3}, {"t": f"C ≈ {eng(c, 'bps')}", "at": 4, "box": True}]},
            [("Shannon: C = B log₂(1+SNR)", "Shannon's law sets the absolute speed limit of any channel."), (f"{snr_db} dB → SNR = {num(snr)}", f"Convert dB to a ratio: {num(snr)}."),
             (f"log₂({num(1 + snr)}) = {num(math.log2(1 + snr))}", "Take log base two.")],
            f"C ≈ {eng(c, 'bps')}", "Doubling bandwidth or doubling SNR: which helps more?", question="C = ?")
    # 3. Nyquist
    for fmax in [4e3, 20e3, 3.4e3, 1e6, 22.05e3]:
        add(f"com_nyq_{fmax:.0f}", "comm", "y2", "Nyquist sampling", f"A signal has frequencies up to {eng(fmax, 'Hz')}. Minimum sampling rate?",
            {"kind": "plot", "x": [0, 2], "y": [-1.3, 1.3], "curves": [{"fn": "sin", "freq": 2, "at": 0}, {"fn": "pulse", "freq": 4, "duty": 0.04, "amp": 1.2, "offset": -0.6, "at": 1, "color": "#ffc857"}], "xl": "time", "yl": "x(t)"},
            [("At least 2 samples per cycle", "You need at least two samples per cycle of the highest frequency, or it can't be rebuilt."), ("f s ≥ 2 f max", "That's the Nyquist rate: twice f max.")],
            f"f s = {eng(2 * fmax, 'Hz')}", "Why does audio use 44.1 kHz, not exactly 40 kHz?", question="f s = ?")
    for f, fs in [(7e3, 10e3), (9e3, 8e3), (60, 50), (15e3, 20e3), (900, 1000)]:
        k = round(f / fs); fa = abs(f - k * fs)
        add(f"com_alias_{f:.0f}_{fs:.0f}", "comm", "gate", "Aliasing", f"A {eng(f, 'Hz')} tone is sampled at {eng(fs, 'Hz')}. What frequency do you hear?",
            {"kind": "plot", "x": [0, 1], "y": [-1.3, 1.3], "curves": [{"fn": "sin", "freq": 9, "at": 0, "color": "#93a0b8"}, {"fn": "sin", "freq": 1, "phase": 180, "at": 2, "color": "#ff5d5d", "w": 9}], "xl": "time", "yl": "signal"},
            [(f"f s/2 = {eng(fs / 2, 'Hz')} < {eng(f, 'Hz')}", "The tone is above half the sampling rate, so it's undersampled."), ("It folds: |f − k·f s|", "It folds back to the nearest multiple of f s."),
             (f"|{eng(f, '')} − {k}×{eng(fs, '')}|", "Subtract.")],
            f"You hear {eng(fa, 'Hz')}", "This is why wagon wheels spin backwards on video. Why?", question="f heard = ?")
    # 4. AM / FM
    for m, pc in [(0.5, 100), (1.0, 50), (0.8, 1000), (0.3, 10)]:
        pt = pc * (1 + m * m / 2); ps = pt - pc
        add(f"com_am_{m}_{pc}", "comm", "y3", "AM power", f"AM: carrier {pc} W, modulation index {m}. Total power? How much carries the message?",
            {"kind": "plot", "x": [0, 2], "y": [-2.1, 2.1], "curves": [{"fn": "am", "freq": 12, "fm": 1, "m": m, "at": 0}], "xl": "time", "yl": "AM"},
            [("P t = P c (1 + m²/2)", "Total AM power is carrier power times one plus m squared over two."), (f"= {pc} × (1 + {num(m * m / 2)})", "Plug in."),
             ("Sidebands = the message", "Only the sidebands carry information.")],
            f"P t = {num(pt)} W, sidebands {num(ps)} W", "Why is DSB-SC more efficient?", question="P t = ?")
    for df, fm in [(75e3, 15e3), (5e3, 3e3), (50e3, 10e3), (2.5e3, 5e3)]:
        bw = 2 * (df + fm)
        add(f"com_fm_{df:.0f}_{fm:.0f}", "comm", "y3", "FM bandwidth (Carson)", f"FM: deviation {eng(df, 'Hz')}, audio up to {eng(fm, 'Hz')}. Bandwidth?",
            {"kind": "plot", "x": [0, 2], "y": [-1.3, 1.3], "curves": [{"fn": "fm", "freq": 8, "fm": 1, "beta": 6, "at": 0}], "xl": "time", "yl": "FM"},
            [("Carson's rule", "Carson's rule: bandwidth is about two times deviation plus message frequency."), (f"2 × ({eng(df, '')} + {eng(fm, '')})", "Plug in.")],
            f"B ≈ {eng(bw, 'Hz')}", f"What is the modulation index β here?", question="B = ?")
    # 5. dB
    for x, kind in [(2, "p"), (10, "v"), (100, "p"), (0.5, "p"), (1000, "v"), (1e6, "p")]:
        db = 10 * math.log10(x) if kind == "p" else 20 * math.log10(x)
        add(f"com_db_{x}_{kind}", "comm", "y1", "Decibels", f"A {'power' if kind == 'p' else 'voltage'} ratio of {num(x)}. How many dB?",
            {"kind": "steps", "lines": [{"t": "dB = 10 log₁₀(P ratio)" if kind == "p" else "dB = 20 log₁₀(V ratio)", "at": 1}, {"t": f"log₁₀({num(x)}) = {num(math.log10(x))}", "at": 2}, {"t": f"{num(db)} dB", "at": 3, "box": True}]},
            [("Power: 10 log, voltage: 20 log" , "For power ratios use ten log. For voltage, twenty log, because power goes as voltage squared."), (f"log₁₀({num(x)}) = {num(math.log10(x))}", "Take the log.")],
            f"{num(db)} dB", "What's −3 dB as a power ratio?", question="dB = ?")
    # 6. real world comm
    rw = [("com_rw_fm", "FM radio", "How does your FM radio pick ONE station out of 50?",
           {"kind": "blocks", "items": [{"label": "Antenna", "sub": "all stations", "at": 0}, {"label": "Mixer + local oscillator", "sub": "shift to 10.7 MHz", "at": 1}, {"label": "IF filter", "sub": "only 1 station", "at": 2}, {"label": "FM demodulator", "sub": "audio", "at": 3}]},
           [("Superheterodyne", "It's a superheterodyne receiver. The tuning knob changes a local oscillator."), ("Every station is shifted to 10.7 MHz", "The mixer shifts the station you want to a fixed 10.7 megahertz."), ("A fixed sharp filter keeps only it", "A fixed, sharp filter there passes only that one station.")],
           "Superhet: mix to IF, filter, demodulate", "LO frequency to receive 98.3 MHz?"),
          ("com_rw_gps", "GPS", "How does your phone know where you are using GPS?",
           {"kind": "blocks", "items": [{"label": "4+ satellites", "sub": "send time stamps", "at": 0}, {"label": "Delay × speed of light", "sub": "distance to each", "at": 1}, {"label": "Trilateration", "sub": "x, y, z + clock error", "at": 2}]},
           [("Satellites broadcast exact time", "Each satellite broadcasts its atomic clock time and position."), ("Distance = delay × c", "Your phone measures the delay. One microsecond error is 300 metres!"), ("4 unknowns → 4 satellites", "Solve for x, y, z, and the phone's own clock error: four satellites.")],
           "Timing + trilateration with 4 satellites", "Why must GPS correct for relativity?"),
          ("com_rw_bt", "Bluetooth hopping", "Bluetooth and Wi-Fi share 2.4 GHz. Why don't they jam each other?",
           {"kind": "bars", "items": [{"label": "hop 1", "v": 12, "txt": "2.412 GHz", "at": 0}, {"label": "hop 2", "v": 55, "txt": "2.455 GHz", "at": 1}, {"label": "hop 3", "v": 31, "txt": "2.431 GHz", "at": 1}, {"label": "hop 4", "v": 70, "txt": "2.470 GHz", "at": 2}]},
           [("Frequency hopping", "Bluetooth hops between 79 channels, 1600 times a second."), ("Adaptive: avoid busy channels", "Adaptive hopping marks the channels Wi-Fi is using and skips them.")],
           "Adaptive frequency hopping spread spectrum", "How long does Bluetooth stay on one channel?"),
          ("com_rw_fiber", "Optical fibre", "How does light stay inside a bent glass fibre?",
           {"kind": "blocks", "items": [{"label": "Core n = 1.48", "at": 0}, {"label": "Cladding n = 1.46", "at": 1}, {"label": "Total internal reflection", "sub": "angle > critical", "at": 2}]},
           [("Core is denser than cladding", "The core has a slightly higher refractive index than the cladding."), ("Hits the wall at a shallow angle → reflects totally", "Light hitting the boundary beyond the critical angle reflects totally. Loss is only about 0.2 dB per kilometre.")],
           "Total internal reflection", "Critical angle for n = 1.48 / 1.46?"),
          ("com_rw_handoff", "Mobile handoff", "You're on a call in a moving train. How does the call not drop?",
           {"kind": "blocks", "dir": "across", "items": [{"label": "Tower A", "sub": "signal falling", "at": 0}, {"label": "Phone", "sub": "measures both", "at": 1}, {"label": "Tower B", "sub": "signal rising", "at": 2}]},
           [("Phone keeps measuring neighbour cells", "Your phone constantly measures nearby towers and reports them."), ("Network switches before A gets too weak", "When tower B is stronger by a margin, the network hands the call over in milliseconds.")],
           "Handover between cells", "Why are cells hexagons in textbooks?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "comm", "real", topic, hook, v, ex, ans, cta, puzzle=False)
    # 7. antenna length
    for f in [100e6, 2.4e9, 900e6, 27e6, 433e6]:
        lam = 3e8 / f
        add(f"com_ant_{f:.0e}", "comm", "y2", "Antenna length", f"How long should a quarter-wave antenna be for {eng(f, 'Hz')}?",
            {"kind": "steps", "lines": [{"t": "λ = c / f", "at": 1}, {"t": f"λ = 3×10⁸ / {eng(f, 'Hz')} = {eng(lam, 'm')}", "at": 1}, {"t": f"λ/4 = {eng(lam / 4, 'm')}", "at": 2, "box": True}]},
            [("λ = c / f", f"Wavelength is the speed of light over frequency: {eng(lam, 'metres')}."), ("Quarter wave resonates", "A quarter wavelength antenna resonates nicely with a ground plane.")],
            f"≈ {eng(lam / 4, 'm')}", "Why are 5G phone antennas so tiny?", question="λ/4 = ?")
