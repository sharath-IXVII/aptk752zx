"""Second batch of families across every subject. All numbers computed here."""
import math
from .core import add, eng, num

C0 = 3e8


def S(lines):
    """Formula visual: list of (text, step[, box])."""
    return {"kind": "steps", "lines": [{"t": t, "at": a, **({"box": True} if len(x) > 2 else {})} for t, a, *x in lines]}


def run():
    # ---------------- analog
    for r1, r2, c in [(1e3, 10e3, 10e-6), (10e3, 47e3, 100e-9), (4.7e3, 4.7e3, 1e-6), (1e3, 1e3, 1e-9), (100e3, 100e3, 10e-6), (2.2e3, 68e3, 10e-9)]:
        f = 1.44 / ((r1 + 2 * r2) * c); dty = (r1 + r2) / (r1 + 2 * r2)
        add(f"x_555a_{r1:.0f}_{r2:.0f}_{c:.0e}", "analog", "y2", "555 astable", f"555 astable: R1 = {eng(r1, 'Ω')}, R2 = {eng(r2, 'Ω')}, C = {eng(c, 'F')}. Frequency?",
            {"kind": "plot", "x": [0, 3], "y": [-0.2, 1.3], "curves": [{"fn": "pulse", "freq": 1, "duty": dty, "at": 1}], "xl": "time", "yl": "output"},
            [("C charges through R1 + R2, discharges through R2", "The capacitor charges through R one plus R two, and discharges through R two only."),
             ("f = 1.44 / ((R1 + 2R2) C)", "That gives f equals 1.44 over R one plus two R two, times C.")],
            f"f ≈ {eng(f, 'Hz')}, duty {num(dty * 100)}%", "Why can't the duty cycle go below 50% here?", question="f = ?")
    for r, c in [(100e3, 10e-6), (10e3, 100e-6), (1e6, 1e-6), (47e3, 22e-6), (1e3, 1e-6)]:
        t = 1.1 * r * c
        add(f"x_555m_{r:.0f}_{c:.0e}", "analog", "y2", "555 monostable", f"555 monostable, R = {eng(r, 'Ω')}, C = {eng(c, 'F')}. Pulse width?",
            S([("T = 1.1 R C", 1), (f"= 1.1 × {eng(r, 'Ω')} × {eng(c, 'F')}", 1), (f"T ≈ {eng(t, 's')}", 2, 1)]),
            [("Trigger starts one pulse", "A trigger starts one output pulse while C charges to two thirds of V C C."), ("T = 1.1 R C", "That takes 1.1 R C.")],
            f"T ≈ {eng(t, 's')}", "Name a gadget that uses a monostable.", question="T = ?")
    for k, vgs, vt in [(2e-3, 3, 1), (1e-3, 5, 2), (4e-3, 2, 0.7), (0.5e-3, 4, 1), (10e-3, 1.5, 0.5), (1e-3, 1, 1.2)]:
        idd = 0.5 * k * max(0, vgs - vt) ** 2
        add(f"x_mos_{k:.0e}_{vgs}_{vt}", "analog", "y3", "MOSFET drain current", f"NMOS in saturation, k = {eng(k, 'A/V²')}, V GS = {vgs} V, V T = {vt} V. I D?",
            S([("I D = ½ k (V GS − V T)²", 1), (f"V ov = {num(vgs - vt)} V", 2), (f"I D = {eng(idd, 'A')}" if vgs > vt else "V GS < V T → OFF", 3, 1)]),
            [("Square law in saturation", "In saturation, drain current is half k times overdrive squared."), (f"Overdrive = {num(vgs - vt)} V", "Overdrive is V G S minus V T." + (" It's negative, so the channel never forms." if vgs <= vt else ""))],
            f"I D = {eng(idd, 'A')}" if vgs > vt else "I D = 0 (cut-off)", "What if V GS doubles?", question="I D = ?")
    for ie, rc in [(1e-3, 4.7e3), (2e-3, 2.2e3), (0.5e-3, 10e3), (1.3e-3, 3.3e3), (5e-3, 1e3)]:
        re = 0.026 / ie; av = rc / re
        add(f"x_ce_{ie:.0e}_{rc:.0f}", "analog", "gate", "CE amplifier gain", f"CE amp, I E = {eng(ie, 'A')}, R C = {eng(rc, 'Ω')}, emitter bypassed. Voltage gain?",
            S([("r e = 26 mV / I E", 1), (f"r e = {num(re)} Ω", 1), ("A v = −R C / r e", 2), (f"A v ≈ −{num(av)}", 3, 1)]),
            [("Small-signal r e = V T / I E", "The emitter's small-signal resistance is 26 millivolts over I E."), ("A v = −R C / r e", "With the emitter bypassed, gain is minus R C over r e.")],
            f"A v ≈ −{num(av)}", "What happens to gain if the bypass capacitor is removed?", question="A v = ?")
    for i, f, c in [(1, 100, 4700e-6), (0.5, 100, 1000e-6), (2, 100, 2200e-6), (0.1, 50, 470e-6), (3, 100, 10000e-6)]:
        vr = i / (f * c)
        add(f"x_ripple_{i}_{f}_{c:.0e}", "analog", "y3", "Filter capacitor ripple", f"Rectifier gives {i} A, ripple frequency {f} Hz, C = {eng(c, 'F')}. Ripple voltage?",
            {"kind": "plot", "x": [0, 3], "y": [0, 1.2], "curves": [{"fn": "full", "freq": 0.5, "at": 0, "dash": True, "color": "#93a0b8"}, {"fn": "saw", "freq": 1, "amp": -0.05, "offset": 0.95, "at": 1, "w": 8}], "xl": "time", "yl": "V"},
            [("Capacitor discharges between peaks", "Between peaks, the capacitor alone feeds the load and its voltage sags."), ("V r ≈ I / (f C)", "Ripple is about load current over f times C.")],
            f"V r ≈ {num(vr)} V", "Why is the ripple 100 Hz for a full-wave rectifier on 50 Hz?", question="V r = ?")
    for ad, ac in [(1000, 0.1), (5000, 0.5), (200, 0.02), (1e5, 1)]:
        cm = 20 * math.log10(ad / ac)
        add(f"x_cmrr_{ad:.0f}_{ac}", "analog", "gate", "CMRR", f"Differential gain {num(ad)}, common-mode gain {ac}. CMRR in dB?",
            S([("CMRR = A d / A c", 1), (f"= {num(ad / ac)}", 1), (f"= {num(cm)} dB", 2, 1)]),
            [("Amplify the difference, reject the common part", "A differential amplifier should amplify the difference and reject noise common to both inputs."), ("CMRR = 20 log(A d / A c)", "CMRR in dB is twenty log of the ratio.")],
            f"{num(cm)} dB", "Why do ECG machines need huge CMRR?", question="CMRR = ?")
    # ---------------- network
    for v, r in [(12, 6), (230, 52.9), (5, 100), (9, 3), (24, 48), (3.7, 10)]:
        p = v * v / r
        add(f"x_pow_{v}_{r}", "network", "y1", "Power in a resistor", f"{v} V across {num(r)} Ω. Power dissipated?",
            S([("P = V² / R", 1), (f"= {v}² / {num(r)}", 1), (f"P = {eng(p, 'W')}", 2, 1)]),
            [("P = V I = V² / R", "Power is V times I, which is V squared over R."), ("Pick the right resistor wattage!", "Always choose a resistor rated above this.")],
            f"P = {eng(p, 'W')}", "Double V: what happens to P?", question="P = ?")
    for c, v in [(1000e-6, 12), (1, 2.7), (100e-6, 400), (10e-6, 50), (4700e-6, 25)]:
        e = 0.5 * c * v * v
        add(f"x_capE_{c:.0e}_{v}", "network", "y1", "Energy in a capacitor", f"{eng(c, 'F')} capacitor charged to {v} V. Stored energy?",
            S([("E = ½ C V²", 1), (f"= ½ × {eng(c, 'F')} × {v}²", 1), (f"E = {eng(e, 'J')}", 2, 1)]),
            [("Energy is in the electric field", "The energy sits in the electric field between the plates."), ("E = ½ C V²", "It's one half C V squared.")],
            f"E = {eng(e, 'J')}", "Why is a charged camera-flash capacitor dangerous?", question="E = ?")
    for kind, val, f in [("C", 1e-6, 50), ("C", 100e-9, 1e3), ("L", 10e-3, 1e3), ("L", 1e-6, 100e6), ("C", 10e-12, 1e9), ("L", 0.1, 50), ("C", 1e-6, 1e6), ("L", 1, 50)]:
        x = 1 / (2 * math.pi * f * val) if kind == "C" else 2 * math.pi * f * val
        add(f"x_react_{kind}_{val:.0e}_{f:.0e}", "network", "y1", "Reactance", f"Reactance of a {eng(val, 'F' if kind == 'C' else 'H')} {'capacitor' if kind == 'C' else 'inductor'} at {eng(f, 'Hz')}?",
            {"kind": "plot", "x": [0, 4], "y": [0, 4], "curves": [{"fn": "pts", "pts": [[k / 20, (1 / max(0.05, k / 20)) if kind == "C" else k / 20] for k in range(1, 81)], "at": 1, "label": "X C" if kind == "C" else "X L"}], "xl": "frequency", "yl": "reactance"},
            [("X C = 1/(2πfC)" if kind == "C" else "X L = 2πfL", "A capacitor's reactance falls with frequency." if kind == "C" else "An inductor's reactance rises with frequency."), ("Plug in", "Plug in the values.")],
            f"X = {eng(x, 'Ω')}", "At what frequency does it equal 1 kΩ?", question="X = ?")
    for r, xl in [(3, 4), (6, 8), (5, 12), (8, 15), (1, 1)]:
        z = math.hypot(r, xl); ph = math.degrees(math.atan2(xl, r))
        add(f"x_imp_{r}_{xl}", "network", "y2", "Impedance", f"R = {r} Ω in series with X L = {xl} Ω. Impedance and phase angle?",
            {"kind": "plot", "x": [0, max(r, xl) * 1.3], "y": [0, max(r, xl) * 1.3], "curves": [{"fn": "pts", "pts": [[0, 0], [r, 0], [r, xl], [0, 0]], "at": 1, "label": "Z", "lx": r * 0.45, "ly": xl * 0.5}], "xl": "R", "yl": "jX"},
            [("Z = R + jX", "Impedance is R plus j X, a vector."), ("|Z| = √(R² + X²)", "Its size is root of R squared plus X squared, the angle is arctan X over R.")],
            f"|Z| = {num(z)} Ω, θ = {num(ph)}°", "Is the current leading or lagging?", question="Z = ?")
    # ---------------- digital
    for m in [4, 8, 11, 16, 26, 32, 57]:
        p = 0
        while 2 ** p < m + p + 1:
            p += 1
        add(f"x_hamm_{m}", "digital", "gate", "Hamming code", f"How many parity bits to correct 1-bit errors in {m} data bits?",
            S([("2^p ≥ m + p + 1", 1), (f"p = {p}: 2^{p} = {2 ** p} ≥ {m + p + 1}", 2), (f"{p} parity bits", 3, 1)]),
            [("p bits must point at every position", "The p parity bits form a code that must name every bit position, plus no error."), ("2^p ≥ m + p + 1", "So two to the p must be at least m plus p plus one.")],
            f"{p} parity bits ({m + p} total)", "What is the code rate?", question="p = ?")
    for n in [3, 4, 6, 8]:
        add(f"x_flash_{n}", "digital", "gate", "Flash ADC", f"How many comparators does a {n}-bit flash ADC need?",
            S([(f"{n} bits → 2^{n} levels", 1), (f"2^{n} − 1 thresholds", 2), (f"{2 ** n - 1} comparators", 3, 1)]),
            [("Every threshold needs one comparator", "A flash ADC compares the input with every threshold at once."), (f"2^{n} levels → 2^{n} − 1 boundaries", "There are one fewer thresholds than levels.")],
            f"{2 ** n - 1} comparators", "Why is flash the fastest ADC type?", question="Comparators = ?")
    for n in [1, 2, 3, 4]:
        add(f"x_nfunc_{n}", "digital", "gate", "Number of Boolean functions", f"How many different Boolean functions of {n} variable{'s' if n > 1 else ''} exist?",
            S([(f"truth table rows = 2^{n} = {2 ** n}", 1), ("each row: output 0 or 1", 2), (f"2^{2 ** n} = {2 ** (2 ** n):,}", 3, 1)]),
            [(f"{2 ** n} rows", f"A truth table with {n} inputs has {2 ** n} rows."), ("Each row is a free choice", "Each output can be zero or one independently.")],
            f"{2 ** (2 ** n):,}", "How many of the 2-variable ones are 'useful' gates?", question="Count = ?")
    for n, tc in [(4, 2), (16, 1), (32, 0.5), (8, 3)]:
        add(f"x_rca_{n}_{tc}", "digital", "gate", "Ripple-carry adder delay", f"{n}-bit ripple-carry adder, carry delay {tc} ns per stage. Worst-case delay?",
            {"kind": "blocks", "dir": "across", "items": [{"label": "FA0", "at": 0}, {"label": "FA1", "at": 1}, {"label": "…", "at": 1}, {"label": f"FA{n - 1}", "at": 2}]},
            [("Carry ripples stage to stage", "Each full adder waits for the carry from the one before."), (f"Worst case: {n} × {tc} ns", "Worst case, the carry ripples through every stage.")],
            f"{num(n * tc)} ns", "How does carry-lookahead fix this?", question="Delay = ?")
    # ---------------- comm
    for fs, n, ch in [(8e3, 8, 1), (44.1e3, 16, 2), (48e3, 24, 2), (16e3, 12, 1), (8e3, 8, 24), (96e3, 24, 6)]:
        r = fs * n * ch
        add(f"x_pcm_{fs:.0f}_{n}_{ch}", "comm", "y3", "PCM bit rate", f"{eng(fs, 'Hz')} sampling, {n} bits, {ch} channel{'s' if ch > 1 else ''}. Bit rate?",
            S([("R = f s × n × channels", 1), (f"= {eng(fs, '')} × {n} × {ch}", 1), (f"R = {eng(r, 'bps')}", 2, 1)]),
            [("Each sample is n bits", "Every sample becomes n bits."), ("Multiply everything", "Bit rate is samples per second, times bits, times channels.")],
            f"R = {eng(r, 'bps')}", "How many minutes fit in 700 MB?", question="R = ?")
    for n in [8, 10, 12, 16, 24, 4]:
        snr = 6.02 * n + 1.76
        add(f"x_qsnr_{n}", "comm", "gate", "Quantization SNR", f"An ideal {n}-bit ADC on a full-scale sine. SNR?",
            S([("SNR = 6.02 n + 1.76 dB", 1), (f"= 6.02 × {n} + 1.76", 1), (f"SNR ≈ {num(snr)} dB", 2, 1)]),
            [("Each extra bit halves the step", "Each extra bit halves the quantization step."), ("≈ 6 dB per bit", "That's about six dB per bit.")],
            f"≈ {num(snr)} dB", "Why is 16-bit audio 'CD quality'?", question="SNR = ?")
    for b in [1e6, 20e6, 1e3, 200e3, 100e6]:
        n = -174 + 10 * math.log10(b)
        add(f"x_noise_{b:.0e}", "comm", "gate", "Thermal noise floor", f"Thermal noise power in {eng(b, 'Hz')} bandwidth at room temperature?",
            S([("N = kTB → −174 dBm/Hz", 1), (f"+ 10 log({eng(b, 'Hz')}) = {num(10 * math.log10(b))}", 2), (f"N ≈ {num(n)} dBm", 3, 1)]),
            [("Thermal noise = kTB", "Every resistor makes thermal noise: k T B."), ("−174 dBm per hertz at 290 K", "At room temperature that's minus 174 dBm per hertz. Add ten log of bandwidth.")],
            f"≈ {num(n)} dBm", "Why is a narrow bandwidth better for weak signals?", question="N = ?")
    for d_km, f_mhz in [(1, 2400), (10, 900), (0.1, 5800), (36000, 4000), (5, 100)]:
        l = 20 * math.log10(d_km) + 20 * math.log10(f_mhz) + 32.44
        add(f"x_fspl_{d_km}_{f_mhz}", "comm", "gate", "Free-space path loss", f"Free-space path loss at {eng(f_mhz * 1e6, 'Hz')} over {num(d_km)} km?",
            S([("FSPL = 20log d(km) + 20log f(MHz) + 32.44", 1), (f"= {num(20 * math.log10(d_km))} + {num(20 * math.log10(f_mhz))} + 32.44", 2), (f"≈ {num(l)} dB", 3, 1)]),
            [("Spreading over a sphere", "The wave spreads over a growing sphere, so power falls with distance squared."), ("Formula in dB", "In dB: twenty log d plus twenty log f plus 32.44.")],
            f"≈ {num(l)} dB", "Double the distance: how many dB more?", question="FSPL = ?")
    # ---------------- micro
    for ic, cpi, f in [(1e9, 1.5, 2e9), (5e8, 2, 1e9), (2e6, 4, 16e6), (1e10, 1.2, 3e9), (1e6, 12, 12e6), (3e8, 0.8, 2.4e9)]:
        t = ic * cpi / f
        add(f"x_cpi_{ic:.0e}_{cpi}_{f:.0e}", "micro", "gate", "CPU execution time", f"{num(ic / 1e6)} million instructions, CPI {cpi}, clock {eng(f, 'Hz')}. Execution time?",
            S([("T = IC × CPI / f", 1), (f"= {num(ic / 1e6)}M × {cpi} / {eng(f, 'Hz')}", 1), (f"T = {eng(t, 's')}", 2, 1)]),
            [("Iron law of performance", "The iron law: time equals instruction count times cycles per instruction, divided by clock rate."), ("Plug in", "Plug in.")],
            f"T = {eng(t, 's')}", "Which is better: halve CPI or double f?", question="T = ?")
    for p, n in [(0.9, 4), (0.5, 100), (0.95, 8), (0.8, 2), (0.99, 64), (0.75, 1000)]:
        s = 1 / ((1 - p) + p / n)
        add(f"x_amdahl_{p}_{n}", "micro", "gate", "Amdahl's law", f"{num(p * 100)}% of a program runs in parallel on {n} cores. Speed-up?",
            S([("S = 1 / ((1 − p) + p/n)", 1), (f"= 1 / ({num(1 - p)} + {num(p)}/{n})", 2), (f"S ≈ {num(s)}×", 3, 1)]),
            [("The serial part never speeds up", "The serial part runs at the same speed no matter how many cores."), ("Amdahl's law", "So speed-up is one over serial fraction plus parallel fraction over n.")],
            f"≈ {num(s)}×", "What's the limit with infinite cores?", question="S = ?")
    for baud in [9600, 115200, 300, 57600, 1200, 1e6]:
        t = 10 / baud
        add(f"x_uart_{baud:.0f}", "micro", "y3", "UART byte time", f"UART at {num(baud, 6)} baud, 8N1. Time to send one byte? Bytes per second?",
            {"kind": "table", "head": ["Start", "8 data bits", "Stop"], "rows": [["1 bit", "8 bits", "1 bit"]], "row_at": [1]},
            [("8N1 = 10 bits per byte", "8 N 1 means a start bit, 8 data bits, no parity, one stop bit: ten bits."), (f"t = 10 / {num(baud, 6)}", "Divide by the baud rate.")],
            f"{eng(t, 's')} per byte, {num(baud / 10, 6)} bytes/s", "Why do both sides need the same baud rate?", question="t = ?")
    for n, vref in [(8, 5), (10, 3.3), (12, 5), (16, 2.5), (10, 5), (12, 3.3)]:
        q = vref / 2 ** n
        add(f"x_adc_{n}_{vref}", "micro", "y2", "ADC resolution", f"A {n}-bit ADC with {vref} V reference. Smallest voltage step?",
            S([("step = V ref / 2ⁿ", 1), (f"= {vref} / {2 ** n}", 1), (f"≈ {eng(q, 'V')}", 2, 1)]),
            [(f"{n} bits → {2 ** n} levels", f"{n} bits split the range into {2 ** n} levels."), ("Step = V ref / 2ⁿ", "One step is the reference divided by that.")],
            f"≈ {eng(q, 'V')}", f"What code does {vref / 2} V give?", question="Step = ?")
    # ---------------- memory
    for cache_kb, block, addr in [(32, 64, 32), (16, 32, 32), (64, 64, 48), (8, 16, 16), (256, 128, 32), (4, 4, 16)]:
        lines = cache_kb * 1024 // block; off = int(math.log2(block)); idx = int(math.log2(lines)); tag = addr - idx - off
        add(f"x_dmap_{cache_kb}_{block}_{addr}", "memory", "gate", "Direct-mapped cache bits", f"{cache_kb} KB direct-mapped cache, {block}-byte blocks, {addr}-bit address. Tag, index, offset bits?",
            {"kind": "table", "head": ["Tag", "Index", "Offset"], "rows": [[f"{tag} bits", f"{idx} bits", f"{off} bits"]], "row_at": [2], "hl_row": 0, "hl_at": 3},
            [(f"Offset = log₂({block}) = {off}", f"Offset picks a byte in the block: log two of {block}, {off} bits."), (f"Lines = {cache_kb} KB / {block} = {lines} → index {idx}", f"The cache has {lines} lines, so index is {idx} bits."),
             (f"Tag = {addr} − {idx} − {off}", "The rest is the tag.")],
            f"Tag {tag}, index {idx}, offset {off}", "Make it 4-way set associative: new index bits?", question="Bits = ?")
    for va, page_kb, pte in [(32, 4, 4), (32, 8, 4), (48, 4, 8), (16, 1, 2), (40, 16, 4)]:
        entries = 2 ** (va - int(math.log2(page_kb * 1024))); size = entries * pte
        add(f"x_ptab_{va}_{page_kb}_{pte}", "memory", "gate", "Page table size", f"{va}-bit virtual address, {page_kb} KB pages, {pte}-byte entries. Single-level page table size?",
            S([(f"offset = log₂({page_kb} KB) = {int(math.log2(page_kb * 1024))} bits", 1), (f"entries = 2^{va - int(math.log2(page_kb * 1024))}", 2), (f"size = {entries:,} × {pte} B", 3, 1)]),
            [("Page offset bits", "The low bits are the offset inside a page."), ("One entry per virtual page", "Every virtual page needs one entry.")],
            f"{size:,} bytes", "Why do real systems use multi-level page tables?", question="Size = ?")
    for mts, width in [(3200, 64), (4800, 64), (6400, 64), (2400, 64), (1600, 32)]:
        bw = mts * 1e6 * width / 8
        add(f"x_ddr_{mts}_{width}", "memory", "y3", "DDR bandwidth", f"DDR at {mts} MT/s on a {width}-bit bus. Peak bandwidth?",
            S([("BW = transfers/s × bytes", 1), (f"= {mts}M × {width // 8} B", 1), (f"= {num(bw / 1e9)} GB/s", 2, 1)]),
            [("Double data rate", "DDR transfers on both clock edges, so MT per second is twice the clock."), (f"{width} bits = {width // 8} bytes", "Multiply by bytes per transfer.")],
            f"{num(bw / 1e9)} GB/s", "Dual channel: what changes?", question="BW = ?")
    # ---------------- vlsi
    for years in [10, 20, 6, 4]:
        g = 2 ** (years / 2)
        add(f"x_moore_{years}", "vlsi", "y1", "Moore's law", f"Transistor count doubles every 2 years. How much growth in {years} years?",
            S([(f"{years} / 2 = {years // 2} doublings", 1), (f"2^{years // 2}", 2), (f"= {num(g, 6)}×", 3, 1)]),
            [("Exponential growth", "Doubling every two years is exponential."), (f"{years // 2} doublings", f"{years} years is {years // 2} doublings.")],
            f"{num(g, 6)}×", "Is Moore's law still alive?", question="Growth = ?")
    for d, a_mm2 in [(0.1, 100), (0.2, 50), (0.05, 600), (0.5, 10), (0.1, 400)]:
        y = math.exp(-d * a_mm2 / 100)
        add(f"x_yield_{d}_{a_mm2}", "vlsi", "gate", "Die yield", f"Defect density {d}/cm², die area {a_mm2} mm². Poisson yield?",
            S([("Y = e^(−D·A)", 1), (f"D·A = {d} × {num(a_mm2 / 100)} cm² = {num(d * a_mm2 / 100)}", 2), (f"Y ≈ {num(y * 100)}%", 3, 1)]),
            [("Defects land randomly", "Defects land randomly on the wafer. One defect kills a die."), ("Bigger die → more likely to be hit", "Yield is e to the minus defect density times area.")],
            f"≈ {num(y * 100)}%", "Why do companies use chiplets?", question="Yield = ?")
    for tcq, tl, th in [(0.1, 0.05, 0.2), (0.2, 0.3, 0.1), (0.05, 0.02, 0.1), (0.15, 0.1, 0.2)]:
        s = tcq + tl - th
        add(f"x_hold_{tcq}_{tl}_{th}", "vlsi", "gate", "Hold time check", f"t clk-q {tcq} ns, shortest logic {tl} ns, hold {th} ns. Hold slack?",
            S([("hold slack = t cq + t logic,min − t hold", 1), (f"= {tcq} + {tl} − {th}", 2), (f"= {num(s)} ns → {'PASS' if s >= 0 else 'VIOLATION'}", 3, 1)]),
            [("New data must not arrive too early", "Hold checks that new data doesn't overwrite the old value too soon."), ("Clock frequency doesn't matter", "Unlike setup, hold doesn't depend on the clock period.")],
            f"{num(s)} ns ({'pass' if s >= 0 else 'violation'})", "How do tools fix a hold violation?", question="Slack = ?")
    # ---------------- signals
    for a, t in [(2, 3), (5, 1), (1, 10), (3, 0.5)]:
        add(f"x_energy_{a}_{t}", "signals", "y3", "Signal energy", f"Rectangular pulse, amplitude {a}, width {t} s. Energy?",
            {"kind": "plot", "x": [-1, t + 1], "y": [0, a * 1.3], "curves": [{"fn": "pts", "pts": [[-1, 0], [0, 0], [0.001, a], [t, a], [t + 0.001, 0], [t + 1, 0]], "at": 0}], "xl": "t", "yl": "x(t)"},
            [("E = ∫ |x(t)|² dt", "Energy is the integral of x squared."), (f"= {a}² × {t}", "A constant squared, times the width.")],
            f"E = {num(a * a * t)} J", "Is a sine wave an energy or power signal?", question="E = ?")
    for k, a in [(10, 2), (5, 5), (12, 4), (1, 0.5), (20, 10)]:
        add(f"x_fvt_{k}_{a}", "signals", "gate", "Final value theorem", f"X(s) = {k} / (s(s + {a})). Final value of x(t)?",
            S([("x(∞) = lim s→0 s·X(s)", 1), (f"= {k} / (0 + {a})", 2), (f"= {num(k / a)}", 3, 1)]),
            [("Final value theorem", "Multiply by s and let s go to zero, if the system is stable."), ("Poles in left half-plane ✓", f"The pole at minus {a} is stable, so it's valid.")],
            f"x(∞) = {num(k / a)}", "When does the theorem fail?", question="x(∞) = ?")
    for a in [0.5, 1.2, -0.9, 2, 0.99]:
        st = abs(a) < 1
        add(f"x_zstab_{a}", "signals", "gate", "Z-domain stability", f"H(z) = 1 / (1 − {a} z⁻¹), causal. Stable?",
            S([(f"pole at z = {a}", 1), ("causal: stable if |pole| < 1", 2), ("STABLE" if st else "UNSTABLE", 3, 1)]),
            [(f"Pole at z = {a}", f"The pole is at z equals {a}."), ("Inside the unit circle?", "A causal system is stable if every pole is inside the unit circle.")],
            "Stable" if st else "Unstable", f"What is h(n)?", question="Stable?")
    for t0, fn, val in [(2, "t²", 4), (1, "cos(πt)", -1), (0, "e^(3t)", 1), (3, "t + 5", 8)]:
        add(f"x_sift_{t0}_{val}", "signals", "y3", "Impulse sifting", f"∫ {fn} · δ(t − {t0}) dt = ?",
            S([("δ picks the value at t₀", 1), (f"= f({t0})", 2), (f"= {val}", 3, 1)]),
            [("Impulse is zero except at t₀", "The impulse is zero everywhere except t equals t naught."), ("Sifting property", "So the integral just picks out f at that point.")],
            f"{val}", "What is ∫ δ(2t) dt?", question="Value = ?")
    # ---------------- control
    for a in [2, 5, 0.5, 10, 0.1]:
        add(f"x_first_{a}", "control", "y3", "First-order settling", f"G(s) = 1/(s + {a}). Time constant and 2% settling time?",
            {"kind": "plot", "x": [0, 5], "y": [0, 1.1], "curves": [{"fn": "charge", "tau": 1, "amp": 1, "at": 1}], "marks": [{"x": 4, "label": "4τ (98%)", "y": 0.98, "at": 2}], "xl": "time in τ", "yl": "step response"},
            [(f"τ = 1/{a}", f"The pole is at minus {a}, so tau is one over {a}."), ("2% settling ≈ 4τ", "It reaches 98 percent after four time constants.")],
            f"τ = {eng(1 / a, 's')}, t s ≈ {eng(4 / a, 's')}", "Move the pole further left: faster or slower?", question="t s = ?")
    for k, a in [(10, 10), (100, 10), (1, 1), (50, 5)]:
        db = 20 * math.log10(k / a) - 3.0103
        add(f"x_bode_{k}_{a}", "control", "gate", "Bode magnitude", f"G(jω) = {k}/(jω + {a}). Magnitude in dB at ω = {a}?",
            {"kind": "plot", "x": [math.log10(a) - 2, math.log10(a) + 2], "y": [0, 1.1], "curves": [{"fn": "lpf", "fc": a, "at": 1}], "marks": [{"x": math.log10(a), "label": "corner", "y": 0.707, "at": 2}], "xl": "ω (log)", "yl": "|G|"},
            [(f"DC gain = {k}/{a}", f"At low frequency the gain is {k} over {a}."), ("At the corner: −3 dB", "At the corner frequency it is three dB lower.")],
            f"{num(db)} dB", "Slope above the corner?", question="|G| dB = ?")
    # ---------------- power
    for vm, a in [(325, 0), (325, 60), (325, 90), (170, 30), (325, 120)]:
        vdc = vm / (2 * math.pi) * (1 + math.cos(math.radians(a)))
        add(f"x_scr_{vm}_{a}", "power", "gate", "Controlled rectifier", f"Half-wave SCR rectifier, V m = {vm} V, firing angle {a}°. Average output?",
            {"kind": "plot", "x": [0, 2], "y": [-1.2, 1.2], "curves": [{"fn": "sin", "freq": 1, "at": 0, "dash": True, "color": "#93a0b8"}, {"fn": "pts", "pts": [[k / 200, (math.sin(2 * math.pi * k / 200) if ((k % 200) / 200 * 360 >= a and (k % 200) < 100) else 0)] for k in range(401)], "at": 1, "w": 9}], "xl": "time", "yl": "V"},
            [("SCR turns on at angle α", "The thyristor only conducts after it's fired at angle alpha."), ("V dc = V m/2π (1 + cos α)", "Average output is V m over two pi, times one plus cos alpha.")],
            f"V dc ≈ {num(vdc)} V", "This is how a fan regulator works. Why?", question="V dc = ?")
    for n, t in [(1500, 10), (3000, 2), (1440, 50), (100, 500), (6000, 0.5)]:
        p = 2 * math.pi * n * t / 60
        add(f"x_mpow_{n}_{t}", "power", "y2", "Motor power from torque", f"A motor gives {t} N·m at {n} rpm. Output power?",
            S([("P = 2π N T / 60", 1), (f"= 2π × {n} × {t} / 60", 1), (f"P ≈ {eng(p, 'W')}", 2, 1)]),
            [("Power = torque × angular speed", "Mechanical power is torque times angular speed."), ("ω = 2πN/60", "Convert R P M to radians per second.")],
            f"P ≈ {eng(p, 'W')}", "How many HP is that?", question="P = ?")
    for ah, v, w in [(150, 12, 300), (5, 3.7, 2), (100, 12, 60), (4, 3.85, 1.5), (200, 24, 1000)]:
        hrs = ah * v / w
        add(f"x_batt_{ah}_{v}_{w}", "power", "y1", "Battery backup time", f"{ah} Ah, {v} V battery runs a {w} W load. How long (ideal)?",
            S([("Energy = Ah × V", 1), (f"= {num(ah * v)} Wh", 1), (f"t = {num(ah * v)} / {w} = {num(hrs)} h", 2, 1)]),
            [("Ah × V = watt-hours", "Amp hours times voltage gives stored energy in watt hours."), ("Divide by load power", "Divide by the load. Real life: lower, due to efficiency.")],
            f"≈ {num(hrs)} hours", "Why shouldn't lead-acid batteries go below 50%?", question="t = ?")
    # ---------------- em
    for er in [4, 2.25, 9, 81]:
        eta = 377 / math.sqrt(er); v = C0 / math.sqrt(er)
        add(f"x_eta_{er}", "em", "gate", "Wave in a dielectric", f"A wave enters a medium with εr = {er}. Speed and intrinsic impedance?",
            S([("v = c / √εr", 1), (f"v = {eng(v, 'm/s')}", 1), ("η = 377 / √εr", 2), (f"η ≈ {num(eta)} Ω", 3, 1)]),
            [("Slower in a dielectric", "In a dielectric the wave slows down by root epsilon r."), ("Impedance drops too", "Its intrinsic impedance drops from 377 ohms by the same factor.")],
            f"v = {eng(v, 'm/s')}, η ≈ {num(eta)} Ω", "Why do coax cables have a 'velocity factor'?", question="v, η = ?")
    for q1, q2, r in [(1e-6, 1e-6, 0.1), (2e-6, -3e-6, 0.3), (1e-9, 1e-9, 0.01), (5e-6, 5e-6, 1)]:
        fo = 8.99e9 * q1 * q2 / r ** 2
        add(f"x_coul_{q1:.0e}_{q2:.0e}_{r}", "em", "y1", "Coulomb's law", f"Charges {eng(q1, 'C')} and {eng(q2, 'C')}, {num(r)} m apart. Force?",
            S([("F = k q₁ q₂ / r²", 1), (f"k = 9×10⁹", 1), (f"F ≈ {eng(abs(fo), 'N')} ({'repel' if fo > 0 else 'attract'})", 2, 1)]),
            [("Inverse-square law", "Force falls as one over distance squared."), ("Sign tells direction", "Like charges repel, unlike attract.")],
            f"{eng(abs(fo), 'N')}, {'repulsive' if fo > 0 else 'attractive'}", "Halve the distance: new force?", question="F = ?")
    for f in [100e6, 2.4e9, 433e6, 1.5e9]:
        add(f"x_dipole_{f:.0f}", "em", "y3", "Half-wave dipole", f"Length of a half-wave dipole for {eng(f, 'Hz')}? Its input impedance?",
            S([("λ = c / f", 1), (f"λ/2 = {eng(C0 / f / 2, 'm')}", 2), ("Z in ≈ 73 Ω", 3, 1)]),
            [("Half a wavelength resonates", "A half-wave dipole is resonant: half a wavelength end to end."), ("≈ 73 Ω radiation resistance", "Its input impedance is about 73 ohms, close to 75 ohm cable.")],
            f"≈ {eng(C0 / f / 2, 'm')}, 73 Ω", "Why is the actual length ~5% shorter?", question="Length = ?")
