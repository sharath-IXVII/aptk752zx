import math
from .core import add, eng, num, loop_circuit


def par(*r):
    return 1 / sum(1 / x for x in r)


def run():
    # 1. series / parallel current
    for v, r1, r2, r3 in [(12, 4, 6, 3), (24, 10, 20, 20), (9, 2, 3, 6), (10, 5, 10, 10), (30, 6, 12, 4), (18, 1, 4, 4), (15, 3, 6, 6), (20, 8, 4, 4)]:
        rt = r1 + par(r2, r3); i = v / rt; i2 = i * r3 / (r2 + r3)
        add(f"net_sp_{v}_{r1}_{r2}_{r3}", "network", "y1", "Series-parallel circuit", f"{v} V source, {r1} Ω in series with ({r2} Ω ∥ {r3} Ω). Current from the source?",
            {"kind": "circuit", "els": [{"t": "V", "a": [1, 7], "b": [1, 2], "label": f"{v} V"}, {"t": "R", "a": [1, 2], "b": [4.5, 2], "label": f"{r1} Ω", "hl": 2},
                                        {"t": "W", "a": [4.5, 2], "b": [8.5, 2]}, {"t": "R", "a": [5.5, 2], "b": [5.5, 7], "label": f"{r2} Ω", "hl": 1}, {"t": "R", "a": [8.5, 2], "b": [8.5, 7], "label": f"{r3} Ω", "hl": 1},
                                        {"t": "W", "a": [8.5, 7], "b": [1, 7]}, {"t": "N", "a": [5.5, 2]}, {"t": "N", "a": [5.5, 7]}],
             "flow": [{"path": [[1, 7], [1, 2], [5.5, 2], [5.5, 7], [1, 7]], "at": 3}, {"path": [[5.5, 2], [8.5, 2], [8.5, 7], [5.5, 7]], "at": 3}]},
            [(f"{r2} ∥ {r3} = {num(par(r2, r3))} Ω", f"First the parallel pair: product over sum, {num(par(r2, r3))} ohms."),
             (f"Total = {r1} + {num(par(r2, r3))} = {num(rt)} Ω", f"Add the series {r1} ohms: {num(rt)} ohms total."),
             (f"I = {v} / {num(rt)}", "Ohm's law.")],
            f"I = {num(i)} A", f"How much flows through the {r2} Ω?", question="I = ?", cta_say=f"How much current flows through the {r2} ohm resistor?")
    # 2. voltage divider
    for v, r1, r2 in [(12, 10e3, 20e3), (5, 1e3, 1e3), (9, 4.7e3, 10e3), (15, 100e3, 47e3), (3.3, 2.2e3, 3.3e3), (24, 18e3, 6e3)]:
        vo = v * r2 / (r1 + r2)
        add(f"net_div_{v}_{r1:.0f}_{r2:.0f}", "network", "y1", "Voltage divider", f"{v} V across {eng(r1, 'Ω')} on top and {eng(r2, 'Ω')} at the bottom. V out?",
            {"kind": "circuit", "els": [{"t": "V", "a": [2, 7], "b": [2, 2], "label": f"{v} V"}, {"t": "W", "a": [2, 2], "b": [6, 2]}, {"t": "R", "a": [6, 2], "b": [6, 4.5], "label": eng(r1, "Ω")},
                                        {"t": "R", "a": [6, 4.5], "b": [6, 7], "label": eng(r2, "Ω"), "hl": 2}, {"t": "W", "a": [6, 7], "b": [2, 7]}, {"t": "W", "a": [6, 4.5], "b": [8.5, 4.5]}, {"t": "N", "a": [8.5, 4.5], "label": "V out", "hl": 3}]},
            [("Same current through both", "Both resistors carry the same current, so voltage splits in proportion to resistance."),
             ("V out = V × R₂ / (R₁ + R₂)", "Output equals V times R two over the total."),
             (f"{v} × {eng(r2, 'Ω')} / {eng(r1 + r2, 'Ω')}", "Plug in.")],
            f"V out = {num(vo)} V", "What happens to V out if you connect a load?", question="V out = ?")
    # 3. node voltage -> current (one unknown node)
    for v1, r1, r2, v2, r3 in [(10, 2, 4, 0, 4), (12, 3, 6, 6, 6), (20, 5, 10, 10, 10), (9, 1, 2, 3, 2), (15, 5, 5, 5, 10), (24, 4, 8, 12, 8)]:
        # node x connected: V1 via r1, ground via r2, V2 via r3
        vx = (v1 / r1 + v2 / r3) / (1 / r1 + 1 / r2 + 1 / r3); i2 = vx / r2
        add(f"net_nodal_{v1}_{r1}_{r2}_{v2}_{r3}", "network", "y2", "Nodal analysis", f"Find the current in the {r2} Ω resistor with ONE nodal equation.",
            {"kind": "circuit", "els": [{"t": "V", "a": [1, 7], "b": [1, 2], "label": f"{v1} V"}, {"t": "R", "a": [1, 2], "b": [5, 2], "label": f"{r1} Ω"},
                                        {"t": "R", "a": [5, 2], "b": [5, 7], "label": f"{r2} Ω", "hl": 3}, {"t": "R", "a": [5, 2], "b": [9, 2], "label": f"{r3} Ω"},
                                        {"t": "V", "a": [9, 7], "b": [9, 2], "label": f"{v2} V"}, {"t": "W", "a": [1, 7], "b": [9, 7]}, {"t": "N", "a": [5, 2], "label": "Vx", "hl": 1}, {"t": "GND", "a": [5, 7]}]},
            [("Call the top node Vx", "Call the middle node V x. Ground is the bottom."),
             (f"(Vx−{v1})/{r1} + Vx/{r2} + (Vx−{v2})/{r3} = 0", "KCL: currents leaving the node add up to zero."),
             (f"Vx = {num(vx)} V", f"Solve: V x is {num(vx)} volts.")],
            f"I = {num(vx)}/{r2} = {num(i2)} A", "Solve it again with mesh analysis!", question="I = ?", answer_say=f"The current is {num(i2)} amps.")
    # 4. Thevenin
    for v, r1, r2, rl in [(12, 6, 3, 2), (24, 4, 4, 8), (10, 10, 40, 2), (18, 3, 6, 4), (9, 2, 1, 1)]:
        vth = v * r2 / (r1 + r2); rth = par(r1, r2); il = vth / (rth + rl)
        add(f"net_thev_{v}_{r1}_{r2}_{rl}", "network", "y2", "Thevenin equivalent", f"{v} V, {r1} Ω, {r2} Ω, load {rl} Ω: use Thevenin. Load current?",
            {"kind": "circuit", "els": [{"t": "V", "a": [1, 7], "b": [1, 2], "label": f"{v} V"}, {"t": "R", "a": [1, 2], "b": [4.5, 2], "label": f"{r1} Ω"}, {"t": "W", "a": [4.5, 2], "b": [8.5, 2]},
                                        {"t": "R", "a": [5, 2], "b": [5, 7], "label": f"{r2} Ω"}, {"t": "R", "a": [8.5, 2], "b": [8.5, 7], "label": f"R L {rl} Ω", "hl": 3}, {"t": "W", "a": [8.5, 7], "b": [1, 7]}]},
            [(f"V th = open-circuit voltage = {num(vth)} V", f"Remove the load. The open circuit voltage is a divider: {num(vth)} volts."),
             (f"R th = {r1} ∥ {r2} = {num(rth)} Ω", f"Kill the source, look back: {r1} parallel {r2}, {num(rth)} ohms."),
             (f"I L = {num(vth)} / ({num(rth)} + {rl})", "Now it's just one loop.")],
            f"I L = {num(il)} A", "For which R L is the power maximum?", question="I L = ?")
    # 5. max power
    for vth, rth in [(12, 4), (10, 50), (24, 8), (5, 2), (100, 25)]:
        p = vth ** 2 / (4 * rth)
        add(f"net_mpt_{vth}_{rth}", "network", "y2", "Maximum power transfer", f"Source {vth} V with {rth} Ω inside. Max power you can get from it?",
            {"kind": "plot", "x": [0, 4], "y": [0, 1.15], "curves": [{"fn": "pts", "pts": [[k / 10, (4 * (k / 10) / (1 + k / 10) ** 2)] for k in range(0, 41)], "at": 1, "label": "P / P max"}],
             "marks": [{"x": 1, "label": "R L = R th", "y": 1, "at": 2}], "xl": "R L / R th", "yl": "power"},
            [("Power peaks when R L = R th", "Load power is zero for a short and zero for an open. It peaks when the load equals the internal resistance."),
             (f"P max = V² / 4R = {vth}² / {4 * rth}", "Then P max is V squared over four R."),
             ("Efficiency is only 50%", "But efficiency is only 50 percent there. Half is lost inside.")],
            f"P max = {num(p)} W", "Why don't power grids use matched loads?", question="P max = ?")
    # 6. RC / RL time constants
    for r, c, pct in [(10e3, 100e-6, 63), (1e3, 1e-3, 99), (100e3, 10e-6, 86), (4.7e3, 220e-6, 95), (2e3, 50e-6, 63)]:
        tau = r * c; n = {63: 1, 86: 2, 95: 3, 98: 4, 99: 5}[pct]
        add(f"net_tau_{r:.0f}_{c:.0e}_{pct}", "network", "y1", "RC time constant", f"R = {eng(r, 'Ω')}, C = {eng(c, 'F')}. Time to charge to {pct}%?",
            {"kind": "plot", "x": [0, 5], "y": [0, 1.1], "curves": [{"fn": "charge", "tau": 1, "amp": 1, "at": 1}], "xl": "time in τ", "yl": "V c / V",
             "marks": [{"x": n, "label": f"{n}τ = {pct}%", "y": 1 - math.exp(-n), "at": 2}]},
            [(f"τ = R C = {eng(tau, 's')}", f"Time constant tau is R times C: {eng(tau, 'seconds')}."),
             (f"{pct}% takes {n} τ", f"One tau gives 63 percent, two 86, three 95, five about 99."),
             (f"t = {n} × {eng(tau, 's')}", "Multiply.")],
            f"t ≈ {eng(n * tau, 's')}", "Why is 5τ called 'fully charged'?", question="t = ?")
    for r, l in [(10, 0.1), (100, 0.5), (4, 2)]:
        tau = l / r
        add(f"net_rl_{r}_{l}", "network", "y2", "RL time constant", f"{l} H coil with {r} Ω. How fast does current rise to 63%?",
            {"kind": "plot", "x": [0, 5], "y": [0, 1.1], "curves": [{"fn": "charge", "tau": 1, "amp": 1, "at": 1, "color": "#ffc857"}], "xl": "time in τ", "yl": "i / i final", "marks": [{"x": 1, "label": "τ", "y": 0.632, "at": 2}]},
            [("Inductors resist change in current", "An inductor fights any change in current, so current rises slowly."), ("τ = L / R", "The time constant is L over R.")],
            f"τ = {eng(tau, 's')}", "What happens when you open the switch suddenly?", question="τ = ?")
    # 7. resonance
    for l, c in [(10e-3, 100e-9), (1e-3, 1e-6), (100e-6, 100e-12), (0.5, 20e-6), (2.5e-6, 10e-12)]:
        f0 = 1 / (2 * math.pi * math.sqrt(l * c))
        add(f"net_res_{l:.0e}_{c:.0e}", "network", "y2", "LC resonance", f"L = {eng(l, 'H')}, C = {eng(c, 'F')}. Resonant frequency?",
            {"kind": "plot", "x": [math.log10(f0) - 1, math.log10(f0) + 1], "y": [0, 1.1], "curves": [{"fn": "bpf", "f0": f0, "q": 4, "at": 1}], "marks": [{"x": math.log10(f0), "label": "f₀", "y": 1, "at": 2}], "xl": "frequency (log)", "yl": "|I|"},
            [("X L = X C at resonance", "At resonance the inductor and capacitor reactances cancel."), ("f₀ = 1 / (2π √(LC))", "That happens at one over two pi root L C.")],
            f"f₀ ≈ {eng(f0, 'Hz')}", "This is how a radio tunes. What C tunes 100 MHz with that L?", question="f₀ = ?")
    # 8. identical resistor puzzles
    for n, r in [(10, 100), (5, 1000), (4, 40), (8, 1)]:
        add(f"net_npar_{n}_{r}", "network", "y1", "Identical resistors", f"{n} resistors of {eng(r, 'Ω')} in parallel. Equivalent?",
            {"kind": "steps", "lines": [{"t": " ∥ ".join([eng(r, "Ω")] * min(n, 4)) + (" ∥ …" if n > 4 else ""), "at": 0, "s": 42}, {"t": "1/R = n / r", "at": 1}, {"t": f"R = {eng(r, 'Ω')} / {n}", "at": 2}, {"t": f"= {eng(r / n, 'Ω')}", "at": 3, "box": True}]},
            [("Each one is another path", "Each extra resistor is another path for current, so resistance drops."), (f"n equal resistors → r / n", f"For {n} equal ones, just divide by {n}.")],
            f"{eng(r / n, 'Ω')}", f"And {n} in series?", question="R eq = ?")
    for r, cfg, ans in [(6, "triangle of 6 Ω → star", "2 Ω each"), (9, "star of 3 Ω → delta", "9 Ω each")]:
        pass
    add("net_wheatstone", "network", "y2", "Wheatstone bridge", "Bridge: 2 Ω, 4 Ω, 3 Ω, 6 Ω, galvanometer in the middle. Current in it?",
        {"kind": "steps", "lines": [{"t": "R1/R2 = 2/4 = 0.5", "at": 1}, {"t": "R3/R4 = 3/6 = 0.5", "at": 1}, {"t": "ratios equal → balanced", "at": 2}, {"t": "I g = 0", "at": 3, "box": True}]},
        [("Compare the ratios", "Compare the ratio of each side: two over four, and three over six."), ("Equal → both middle nodes at the same voltage", "Both are one half, so the two middle nodes sit at the same voltage.")],
        "Zero current", "This is how strain gauges and weighing scales work. Why?")
    # 9. house wiring and fuses (real)
    for app, p, v, fuse in [("kettle", 2000, 230, 5), ("iron box", 1000, 230, 5), ("heater", 3000, 230, 10), ("microwave", 1200, 230, 5), ("AC", 2300, 230, 10), ("geyser", 2000, 230, 13)]:
        i = p / v; blows = i > fuse
        add(f"net_fuse_{app.replace(' ', '_')}", "network", "real", "Why a fuse blows", f"A {p} W {app} on a {fuse} A fuse at {v} V. Will the fuse blow?",
            {"kind": "circuit", "els": [{"t": "AC", "a": [1.5, 7], "b": [1.5, 2], "label": f"{v} V"}, {"t": "FUSE", "a": [1.5, 2], "b": [5, 2], "label": f"{fuse} A", "blown_at": 4 if blows else None, "hl": 3},
                                        {"t": "W", "a": [5, 2], "b": [8.5, 2]}, {"t": "R", "a": [8.5, 2], "b": [8.5, 7], "label": app}, {"t": "W", "a": [8.5, 7], "b": [1.5, 7]}] + ([{"t": "TXT", "a": [3.25, 3.2], "label": "BLOWN!", "at": 4, "color": "#d62828", "ls": 56}] if blows else []),
             "flow": [{"path": [[1.5, 7], [1.5, 2], [8.5, 2], [8.5, 7], [1.5, 7]], "at": 1, "until": 4 if blows else None}]},
            [("A fuse is a thin wire that melts", "A fuse is a thin wire. Too much current heats it until it melts and breaks the circuit."),
             (f"I = P / V = {p} / {v}", f"The {app} draws P over V: {num(i)} amps."),
             (f"{num(i)} A {'>' if blows else '<'} {fuse} A", f"Compare with the fuse rating of {fuse} amps.")],
            f"{'Yes, it blows' if blows else 'No, it is safe'} ({num(i)} A)", "Why are home sockets wired in parallel, not series?", question="Blow or not?")
    rw = [("net_rw_bird", "Bird on a power line", "Why doesn't a bird on an 11 kV line get shocked?",
           {"kind": "circuit", "els": [{"t": "W", "a": [0.5, 3], "b": [9.5, 3], "label": "11 kV line"}, {"t": "R", "a": [3.5, 3], "b": [5.5, 3], "label": "bird", "hl": 1}, {"t": "TXT", "a": [4.5, 5], "label": "both feet ≈ same voltage"}]},
           [("Current needs a voltage DIFFERENCE", "Current needs a voltage difference. Both feet touch the same wire, a few centimetres apart."), ("Wire resistance there ≈ micro-ohms", "The voltage between them is a tiny fraction of a volt, so almost no current flows through the bird.")],
           "No potential difference across it", "What if its wing touches the pole?"),
          ("net_rw_parallel", "Home wiring", "Why are lights in your house wired in parallel?",
           {"kind": "circuit", "els": [{"t": "AC", "a": [1, 7], "b": [1, 2], "label": "230 V"}, {"t": "W", "a": [1, 2], "b": [9, 2]}, {"t": "LAMP", "a": [3.5, 2], "b": [3.5, 7], "on": True},
                                       {"t": "LAMP", "a": [6, 2], "b": [6, 7], "on": True}, {"t": "LAMP", "a": [8.5, 2], "b": [8.5, 7], "on": True}, {"t": "W", "a": [9, 7], "b": [1, 7]}]},
           [("Each load gets the full 230 V", "In parallel, every appliance gets the full 230 volts."), ("One fails, others keep working", "And if one bulb fails, the others stay on. In series, one break kills everything.")],
           "Full voltage + independence", "What gets bigger as you add more loads?"),
          ("net_rw_extension", "Overloaded extension board", "Why does a cheap extension board melt with a heater + iron?",
           {"kind": "bars", "items": [{"label": "Heater", "v": 8.7, "txt": "2000 W → 8.7 A", "at": 0}, {"label": "Iron", "v": 4.3, "txt": "1000 W → 4.3 A", "at": 1}, {"label": "Total", "v": 13, "txt": "13 A vs 6 A rating", "at": 2, "color": "#ff5d5d"}]},
           [("Parallel currents ADD", "Everything on the board is in parallel, so the currents add."), ("Heat = I² R in thin wires", "Heat in the wire goes as I squared R. Thirteen amps in a six amp cord is almost five times the heat.")],
           "13 A in a 6 A cord: I²R heating", "How many watts can a 6 A board safely take?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "network", "real", topic, hook, v, ex, ans, cta, puzzle=False)
