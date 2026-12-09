from .core import add, eng, num


def run():
    # 1. CMOS transistor counts
    for g, n, cnt, how in [("NAND", 2, 4, "2 PMOS in parallel, 2 NMOS in series"), ("NOR", 3, 6, "3 PMOS in series, 3 NMOS in parallel"), ("NAND", 4, 8, "4 PMOS parallel, 4 NMOS series"),
                           ("NOT", 1, 2, "1 PMOS + 1 NMOS"), ("AND", 2, 6, "NAND (4) + inverter (2)"), ("NOR", 2, 4, "2 PMOS series, 2 NMOS parallel"), ("OR", 3, 8, "NOR3 (6) + inverter (2)")]:
        add(f"vlsi_count_{g}{n}", "vlsi", "gate", "CMOS transistor count", f"How many transistors in a static CMOS {n}-input {g} gate?" if n > 1 else "How many transistors in a CMOS inverter?",
            {"kind": "blocks", "items": [{"label": "PMOS pull-up network", "sub": "connects to V DD", "at": 0}, {"label": "Output", "at": 1}, {"label": "NMOS pull-down network", "sub": "connects to ground", "at": 1}]},
            [("Every input drives 1 PMOS + 1 NMOS", "In static CMOS each input drives one PMOS and one NMOS."), (how, f"Here: {how.replace('+', 'plus')}.")],
            f"{cnt} transistors", "Why is NAND preferred over NOR in CMOS?", question="Count = ?")
    # 2. dynamic power
    for a, c, v, f in [(0.1, 1e-9, 1.0, 2e9), (0.2, 100e-12, 1.2, 1e9), (0.5, 10e-12, 3.3, 100e6), (0.15, 2e-9, 0.9, 3e9), (1.0, 1e-12, 1.8, 500e6), (0.1, 500e-12, 0.8, 4e9)]:
        p = a * c * v * v * f
        add(f"vlsi_pdyn_{a}_{c:.0e}_{v}_{f:.0e}", "vlsi", "gate", "Dynamic power", f"α = {a}, C = {eng(c, 'F')}, V DD = {v} V, f = {eng(f, 'Hz')}. Dynamic power?",
            {"kind": "steps", "lines": [{"t": "P = α C V² f", "at": 1}, {"t": f"= {a} × {eng(c, 'F')} × {v}² × {eng(f, 'Hz')}", "at": 2, "s": 44}, {"t": f"P = {eng(p, 'W')}", "at": 3, "box": True}]},
            [("Every switch charges a capacitor", "Each time a node switches, the chip charges and discharges its capacitance."), ("P = α C V² f", "Dynamic power is activity times C times V squared times f."), ("V is squared: biggest lever", "Voltage is squared, so lowering V DD saves the most.")],
            f"P = {eng(p, 'W')}", "Reduce V DD by 20%: how much power is saved?", question="P = ?")
    # 3. timing slack
    for t, tcq, tl, ts in [(1.0, 0.1, 0.7, 0.1), (2.0, 0.2, 1.9, 0.15), (0.5, 0.05, 0.35, 0.05), (1.25, 0.1, 1.0, 0.2), (0.8, 0.08, 0.62, 0.06), (3.0, 0.3, 2.2, 0.2)]:
        slack = t - (tcq + tl + ts); fmax = 1 / (tcq + tl + ts)
        add(f"vlsi_slack_{t}_{tl}", "vlsi", "gate", "Setup timing slack", f"Clock {t} ns. t clk-q {tcq}, logic {tl}, setup {ts} ns. Slack? Does it pass?",
            {"kind": "bars", "items": [{"label": "clk→Q", "v": tcq, "txt": f"{tcq} ns", "at": 1}, {"label": "logic", "v": tl, "txt": f"{tl} ns", "at": 1}, {"label": "setup", "v": ts, "txt": f"{ts} ns", "at": 1}, {"label": "period", "v": t, "txt": f"{t} ns", "at": 2, "color": "#0a9b55"}]},
            [("Data must arrive before setup time", "Data launched at one clock edge must arrive before the setup time of the next."), ("Slack = T − (t cq + t logic + t setup)", "Slack is the period minus all three delays."),
             (f"{t} − {num(tcq + tl + ts)}", "Subtract.")],
            f"Slack = {num(slack)} ns → {'PASS' if slack >= 0 else 'FAIL'}", f"Max frequency of this path?", question="Slack = ?", cta_say=f"What's the max frequency of this path?")
    # 4. scaling
    for s in [2, 1.4, 4]:
        add(f"vlsi_scale_{s}", "vlsi", "gate", "Dennard scaling", f"Shrink every dimension and voltage by {s}×. What happens to power density?",
            {"kind": "table", "head": ["Quantity", "Scales by"], "rows": [["Area", f"1/{num(s * s)}"], ["C, V", f"1/{s}"], ["f", f"×{s}"], ["Power/gate", f"1/{num(s * s)}"], ["Power density", "same"]], "row_at": [1, 1, 2, 2, 3], "hl_row": 4, "hl_at": 3},
            [(f"Area shrinks {num(s * s)}×", f"Area per transistor shrinks by {num(s * s)}."), ("P = C V² f → 1/s · 1/s² · s", "Power per gate: C drops by s, V squared by s squared, f rises by s."), ("Both drop by s²", "Power and area both drop by s squared.")],
            "Constant power density", "Why did this stop working around 2005?", question="Power density?")
    rw = [("vlsi_rw_pmos", "Why PMOS is wider", "In a CMOS inverter, why is the PMOS made 2–3× wider than the NMOS?",
           {"kind": "bars", "items": [{"label": "Electron μn", "v": 1400, "txt": "≈1400 cm²/Vs", "at": 0}, {"label": "Hole μp", "v": 450, "txt": "≈450 cm²/Vs", "at": 1, "color": "#d62828"}]},
           [("Holes are ~2–3× slower than electrons", "PMOS conducts with holes, which have two to three times lower mobility in silicon."), ("Wider PMOS → equal rise and fall", "A wider PMOS gives equal current, so rise and fall times match.")],
           "Lower hole mobility", "What is the switching threshold if they're equal size?"),
          ("vlsi_rw_fab", "How a chip is made", "How do they draw 10 billion transistors on a fingernail?",
           {"kind": "blocks", "items": [{"label": "Silicon wafer", "at": 0}, {"label": "Photoresist + EUV light", "sub": "13.5 nm wavelength", "at": 1}, {"label": "Etch / implant / deposit", "at": 2}, {"label": "Repeat ~80 layers", "at": 2}, {"label": "Test, cut, package", "at": 3}]},
           [("Photolithography", "It's photography. A mask pattern is projected with extreme ultraviolet light onto resist."), ("Etch, dope, deposit, repeat", "Exposed parts are etched, doped or coated. Repeat for dozens of layers."), ("Then dice and package", "Then the wafer is tested, cut into dies, and packaged.")],
           "Photolithography, layer by layer", "Why is a clean room 1000× cleaner than a hospital?"),
          ("vlsi_rw_finfet", "FinFET", "Why did chips switch from flat transistors to FinFETs?",
           {"kind": "blocks", "items": [{"label": "Planar MOSFET", "sub": "gate on 1 side: leaks", "at": 0}, {"label": "FinFET", "sub": "gate wraps 3 sides", "at": 1}, {"label": "GAA nanosheet", "sub": "gate on all 4 sides", "at": 2}]},
           [("Short channels leak", "Below about 20 nanometres, the gate can't fully switch off a flat channel. It leaks."), ("Wrap the gate around a fin", "A FinFET raises the channel into a fin and wraps the gate around three sides. Next: gate all around.")],
           "Better gate control, less leakage", "What does '3 nm' really measure?"),
          ("vlsi_rw_latchup", "Latch-up", "A CMOS chip suddenly shorts V DD to ground and burns. What happened?",
           {"kind": "blocks", "items": [{"label": "Parasitic PNP + NPN", "at": 0}, {"label": "Form an SCR", "at": 1}, {"label": "Triggered → short", "sub": "fix: guard rings, substrate contacts", "at": 2}]},
           [("Hidden thyristor in every CMOS", "The wells and substrate form a parasitic PNP and NPN, which together make a thyristor."), ("A spike can trigger it", "A voltage spike can turn it on, and it latches, shorting the supply. Guard rings prevent it.")],
           "Latch-up of the parasitic SCR", "Why does SOI technology avoid latch-up?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "vlsi", "real", topic, hook, v, ex, ans, cta, puzzle=False)
    # 5. inverter / gate delay chains
    for n, tp in [(5, 20), (11, 15), (21, 10)]:
        f = 1 / (2 * n * tp * 1e-12)
        add(f"vlsi_ro_{n}_{tp}", "vlsi", "gate", "Ring oscillator", f"{n} inverters in a ring, {tp} ps each. Oscillation frequency?",
            {"kind": "chain", "gate": "NOT", "n": min(n, 12), "input": 1, "run_at": 1},
            [("Odd number of inverters can't settle", "An odd loop of inverters has no stable state, so it oscillates."), (f"One period = 2 × n × t p", "A full period is the signal going round twice: two times n times t p.")],
            f"f = {eng(f, 'Hz')}", "Why must n be odd?", question="f = ?")
