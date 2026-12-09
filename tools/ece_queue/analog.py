import math
from .core import add, eng, num


def run():
    # 1. silicon diode + resistor
    for v, r in [(5, 1000), (12, 2200), (9, 470), (3.3, 220), (24, 10000), (1.5, 100)]:
        i = (v - 0.7) / r
        add(f"ana_diode_{v}_{r}", "analog", "y1", "Diode current", f"{v} V battery, silicon diode, {eng(r, 'Ω')} resistor. Current?",
            {"kind": "circuit", "els": [{"t": "V", "a": [1.5, 7], "b": [1.5, 2], "label": f"{v} V"}, {"t": "W", "a": [1.5, 2], "b": [3, 2]},
                                        {"t": "D", "a": [3, 2], "b": [6, 2], "label": "Si", "hl": 1}, {"t": "W", "a": [6, 2], "b": [8.5, 2]},
                                        {"t": "R", "a": [8.5, 2], "b": [8.5, 7], "label": eng(r, "Ω"), "hl": 2}, {"t": "W", "a": [8.5, 7], "b": [1.5, 7]}],
             "flow": [{"path": [[1.5, 7], [1.5, 2], [8.5, 2], [8.5, 7], [1.5, 7]], "at": 3}]},
            [("Forward-biased silicon diode drops ≈ 0.7 V", "The diode points with the current, so it's forward biased. A silicon diode takes about 0.7 volts."),
             (f"Resistor gets {v} − 0.7 = {num(v - 0.7)} V", f"The resistor gets the rest: {num(v - 0.7)} volts."),
             (f"I = {num(v - 0.7)} / {eng(r, 'Ω')}", "Ohm's law gives the current.")],
            f"I ≈ {eng(i, 'A')}", "What if the diode is reversed?", question="I = ?")
    # 2. LED resistor (real world)
    for vs, vf, ma, col in [(5, 2.0, 20, "red"), (12, 3.2, 20, "white"), (3.3, 2.0, 10, "red"), (9, 2.1, 15, "green"), (5, 3.0, 15, "blue")]:
        r = (vs - vf) / (ma / 1000)
        add(f"ana_led_{vs}_{col}", "analog", "real", "LED series resistor", f"Why does a {col} LED on {vs} V need a resistor? Which value?",
            {"kind": "circuit", "els": [{"t": "V", "a": [1.5, 7], "b": [1.5, 2], "label": f"{vs} V"}, {"t": "W", "a": [1.5, 2], "b": [2.5, 2]},
                                        {"t": "R", "a": [2.5, 2], "b": [6, 2], "label": "R = ?", "hl": 2}, {"t": "W", "a": [6, 2], "b": [8.5, 2]},
                                        {"t": "LED", "a": [8.5, 2], "b": [8.5, 7], "label": f"{vf} V", "on_at": 3}, {"t": "W", "a": [8.5, 7], "b": [1.5, 7]}],
             "flow": [{"path": [[1.5, 7], [1.5, 2], [8.5, 2], [8.5, 7], [1.5, 7]], "at": 3}]},
            [("An LED is a diode: current shoots up", f"An LED is a diode. Above about {vf} volts its current shoots up and it burns out."),
             (f"Resistor drops {vs} − {vf} = {num(vs - vf)} V", f"So the resistor takes the extra {num(vs - vf)} volts and sets the current."),
             (f"R = {num(vs - vf)} V / {ma} mA", f"For {ma} milliamps, divide.")],
            f"R = {num(r)} Ω (use next standard value up)", "What power rating does that resistor need?", question="R = ?")
    # 3. Zener regulator
    for vin, rs, vz, rl in [(12, 100, 5.1, 1000), (15, 220, 9.1, 2000), (10, 150, 6.2, 1000), (20, 470, 12, 4700), (9, 100, 5.6, 560)]:
        it = (vin - vz) / rs; il = vz / rl; iz = it - il
        add(f"ana_zener_{vin}_{vz}", "analog", "y2", "Zener regulator", f"{vin} V in, {rs} Ω series, {vz} V Zener, {eng(rl, 'Ω')} load. Zener current?",
            {"kind": "circuit", "els": [{"t": "V", "a": [1, 7], "b": [1, 2], "label": f"{vin} V"}, {"t": "R", "a": [1, 2], "b": [4.5, 2], "label": f"{rs} Ω", "hl": 1},
                                        {"t": "W", "a": [4.5, 2], "b": [8.5, 2]}, {"t": "Z", "a": [5, 7], "b": [5, 2], "label": f"{vz} V", "hl": 3},
                                        {"t": "R", "a": [8.5, 2], "b": [8.5, 7], "label": eng(rl, "Ω"), "hl": 2}, {"t": "W", "a": [8.5, 7], "b": [1, 7]}, {"t": "N", "a": [5, 2]}]},
            [(f"I total = ({vin} − {vz}) / {rs} = {eng(it, 'A')}", f"The Zener holds {vz} volts. So the series resistor carries {vin} minus {vz}, over {rs}: {eng(it, 'A', 3).replace('mA', 'milliamps')}."),
             (f"I load = {vz} / {eng(rl, 'Ω')} = {eng(il, 'A')}", f"The load takes {vz} over {eng(rl, 'ohms')}."),
             ("I zener = I total − I load", "Whatever's left flows through the Zener.")],
            f"I Z = {eng(iz, 'A')}", "What happens if the load is removed?", question="I Z = ?")
    # 4. BJT bias
    for vcc, vbb, rb, rc, b in [(12, 5, 100e3, 2e3, 100), (10, 3, 47e3, 1e3, 150), (15, 5, 220e3, 4.7e3, 200), (9, 2.7, 100e3, 1e3, 120), (12, 12, 470e3, 2.2e3, 100)]:
        ib = (vbb - 0.7) / rb; ic = b * ib; vce = vcc - ic * rc
        sat = vce < 0.2
        ans = f"Saturated! V CE ≈ 0.2 V" if sat else f"V CE = {num(vce)} V"
        add(f"ana_bjt_{vcc}_{rb:.0f}_{b}", "analog", "y2", "BJT DC bias", f"β = {b}, R B = {eng(rb, 'Ω')}, R C = {eng(rc, 'Ω')}, V CC = {vcc} V. Find V CE.",
            {"kind": "steps", "lines": [{"t": f"I B = ({vbb} − 0.7) / {eng(rb, 'Ω')}", "at": 1}, {"t": f"I B = {eng(ib, 'A')}", "at": 1},
                                        {"t": f"I C = {b} × I B = {eng(ic, 'A')}", "at": 2}, {"t": f"V CE = {vcc} − I C·R C", "at": 3}, {"t": ans, "at": 4, "box": True}]},
            [(f"Base: I B = ({vbb} − 0.7) / R B", f"Base drive is {vbb} volts. Subtract the 0.7 volt base emitter drop, divide by R B."),
             (f"I C = β I B = {eng(ic, 'A')}", f"Collector current is beta times that."),
             ("V CE = V CC − I C R C", "Then the collector voltage is V C C minus the drop on R C." + (" But that comes out negative, impossible!" if sat else ""))],
            ans, "Is it in active, cut-off or saturation?", question="V CE = ?")
    # 5. op-amps
    for kind, rf, rin, vin, rail in [("inv", 100e3, 10e3, 0.5, 15), ("inv", 47e3, 4.7e3, 2, 12), ("non", 90e3, 10e3, 0.3, 15), ("non", 10e3, 10e3, 4, 12),
                                     ("inv", 220e3, 10e3, 1, 15), ("non", 1e6, 10e3, 0.2, 15), ("inv", 10e3, 10e3, -3, 12), ("non", 0, 10e3, 2.5, 12)]:
        g = -rf / rin if kind == "inv" else 1 + rf / rin
        vo = g * vin; clip = abs(vo) > rail - 1
        vout = math.copysign(rail - 1, vo) if clip else vo
        ans = f"V out ≈ {num(vout)} V (saturates)" if clip else f"V out = {num(vout)} V"
        name = "Inverting" if kind == "inv" else ("Voltage follower" if rf == 0 else "Non-inverting")
        add(f"ana_opamp_{kind}_{rf:.0f}_{rin:.0f}_{vin}", "analog", "y2" if not clip else "gate", f"{name} op-amp",
            f"{name} op-amp: R f = {eng(rf, 'Ω')}, R in = {eng(rin, 'Ω')}, V in = {vin} V, rails ±{rail} V. V out?",
            {"kind": "circuit", "els": [{"t": "OP", "a": [4.5, 4.5]}, {"t": "W", "a": [6.1, 4.5], "b": [8.8, 4.5]}, {"t": "TXT", "a": [9, 3.9], "label": "Vout"},
                                        {"t": "R", "a": [1, 3.6], "b": [4.5, 3.6], "label": eng(rin, "Ω") if kind == "inv" else "", "at": 0} if kind == "inv" else {"t": "W", "a": [2.6 if rf else 1, 5.4], "b": [4.5, 5.4]},
                                        {"t": "TXT", "a": [0.8 if (kind == "inv" or not rf) else 2.6, 3.0 if kind == "inv" else 6.0], "label": f"{vin} V"},
                                        {"t": "W", "a": [3.8, 3.6], "b": [3.8, 1.5]}, {"t": "R" if rf else "W", "a": [3.8, 1.5], "b": [7.5, 1.5], "label": eng(rf, "Ω") if rf else "", "hl": 1},
                                        {"t": "W", "a": [7.5, 1.5], "b": [7.5, 4.5]}]
             + ([{"t": "W", "a": [4.5, 5.4], "b": [3, 5.4]}, {"t": "GND", "a": [3, 5.4]}] if kind == "inv" else [{"t": "R", "a": [1.4, 3.6], "b": [1.4, 5.8], "label": eng(rin, "Ω")}, {"t": "W", "a": [1.4, 3.6], "b": [4.5, 3.6]}, {"t": "GND", "a": [1.4, 5.8]}] if rf else [{"t": "W", "a": [3.8, 3.6], "b": [4.5, 3.6]}])},
            [("Gain = −R f / R in" if kind == "inv" else "Gain = 1 + R f / R in", f"{'For the inverting amplifier, gain is minus R f over R in.' if kind == 'inv' else 'For the non-inverting amplifier, gain is one plus R f over R in.'}"),
             (f"Gain = {num(g)}", f"That's a gain of {num(g)}."),
             (f"{num(g)} × {vin} = {num(vo)} V" + ("  > rails!" if clip else ""), f"Times {vin} volts gives {num(vo)} volts." + (f" But the op-amp can't go beyond its supply of {rail} volts." if clip else ""))],
            ans, "What does an op-amp do with open-loop gain of 100,000?", question="V out = ?")
    # 6. RC filter cutoff + design
    for r, c in [(1e3, 100e-9), (10e3, 10e-9), (1.6e3, 1e-6), (4.7e3, 22e-9), (100, 1e-6), (15.9e3, 10e-9), (2.2e3, 47e-9), (33e3, 4.7e-9)]:
        fc = 1 / (2 * math.pi * r * c)
        add(f"ana_rcfc_{r:.0f}_{c:.0e}", "analog", "y2", "RC low-pass cutoff", f"R = {eng(r, 'Ω')}, C = {eng(c, 'F')}. Low-pass cutoff frequency?",
            {"kind": "plot", "logx": True, "x": [math.log10(fc) - 2, math.log10(fc) + 2], "y": [0, 1.1], "curves": [{"fn": "lpf", "fc": fc, "at": 1, "label": "|H|"}],
             "hlines": [{"y": 0.707, "label": "0.707 (−3 dB)", "at": 2}], "marks": [{"x": math.log10(fc), "label": "f c", "y": 0.707, "at": 3}], "xl": "frequency (log)", "yl": "gain"},
            [("Low frequencies pass, high ones fade", "A capacitor's impedance falls with frequency, so high frequencies get shorted to ground."),
             ("Cutoff = gain 0.707, −3 dB", "Cutoff is where the gain falls to 0.707, minus three dB."),
             ("f c = 1 / (2π R C)", "The formula is one over two pi R C.")],
            f"f c ≈ {eng(fc, 'Hz')}", "What is the gain at 10 × f c?", question="f c = ?")
    for flo, fhi, r in [(300, 3400, 10e3), (20, 20e3, 1e3), (50, 1e3, 4.7e3), (1e3, 10e3, 2.2e3)]:
        # high-pass at flo then low-pass at fhi, same R
        chp = 1 / (2 * math.pi * r * flo); clp = 1 / (2 * math.pi * r * fhi)
        add(f"ana_rcdesign_{flo:.0f}_{fhi:.0f}", "analog", "gate", "RC band-pass design", f"Pass only {eng(flo, 'Hz')} to {eng(fhi, 'Hz')} with R = {eng(r, 'Ω')}. Which capacitors?",
            {"kind": "plot", "x": [math.log10(flo) - 1.3, math.log10(fhi) + 1.3], "y": [0, 1.1], "xl": "frequency (log)", "yl": "gain",
             "curves": [{"fn": "hpf", "fc": flo, "at": 1, "color": "#ffc857", "dash": True}, {"fn": "lpf", "fc": fhi, "at": 2, "color": "#4fd1ff", "dash": True}],
             "marks": [{"x": math.log10(flo), "label": "low", "at": 1}, {"x": math.log10(fhi), "label": "high", "at": 2}]},
            [("High-pass sets the low edge", f"A high-pass RC removes below {eng(flo, 'hertz')}. C equals one over two pi R f."),
             (f"C₁ = 1/(2π·{eng(r, 'Ω')}·{eng(flo, 'Hz')})", f"That gives about {eng(chp, 'farads')}."),
             ("Low-pass sets the high edge", f"A low-pass RC removes above {eng(fhi, 'hertz')}: about {eng(clp, 'farads')}.")],
            f"C₁ ≈ {eng(chp, 'F')} , C₂ ≈ {eng(clp, 'F')}", "Why add a buffer between the two stages?", question="C₁, C₂ = ?")
    # 7. rectifiers
    for vrms, kind in [(12, "half"), (12, "full"), (230, "full"), (9, "half"), (24, "full")]:
        vm = vrms * math.sqrt(2) - (0.7 if kind == "half" else 1.4) if vrms < 100 else vrms * math.sqrt(2)
        vdc = vm / math.pi if kind == "half" else 2 * vm / math.pi
        add(f"ana_rect_{vrms}_{kind}", "analog", "y1", f"{'Half' if kind == 'half' else 'Full'}-wave rectifier", f"{vrms} V RMS into a {'half' if kind == 'half' else 'full'}-wave {'' if kind == 'half' else 'bridge '}rectifier. DC output (no filter)?",
            {"kind": "plot", "x": [0, 2], "y": [-1.2, 1.2], "curves": [{"fn": "sin", "freq": 1, "at": 0, "color": "#93a0b8", "dash": True}, {"fn": kind, "freq": 1, "at": 2, "color": "#3ddc84", "w": 9}], "xl": "time", "yl": "V"},
            [(f"Peak = {vrms} × √2" + (" − diode drops" if vrms < 100 else ""), f"Peak voltage is RMS times root two{', minus the diode drops' if vrms < 100 else ''}: about {num(vm)} volts."),
             ("Diodes chop the negative half" if kind == "half" else "Bridge flips the negative half", "The diode blocks the negative half." if kind == "half" else "The bridge flips the negative half up."),
             (f"V dc = V m / π" if kind == "half" else "V dc = 2 V m / π", "The average of that shape is V m over pi." if kind == "half" else "The average is two V m over pi.")],
            f"V dc ≈ {num(vdc)} V", "What does a filter capacitor change?", question="V dc = ?")
    # 8. real world analog
    rw = [
        ("ana_rw_charger", "Phone charger inside", "What's inside a phone charger that turns 230 V AC into 5 V?",
         {"kind": "blocks", "items": [{"label": "230 V AC", "at": 0}, {"label": "Bridge + capacitor", "sub": "≈325 V DC", "at": 1}, {"label": "MOSFET switch at 100 kHz", "sub": "chops DC", "at": 2},
                                      {"label": "Tiny transformer", "sub": "steps down + isolates", "at": 2}, {"label": "Rectify + feedback", "sub": "5 V steady", "at": 3}]},
         [("Rectify mains to ≈325 V DC", "First a bridge rectifier and capacitor turn mains into about 325 volts DC."), ("Switch it at ~100 kHz", "A MOSFET switches it on and off a hundred thousand times a second."),
          ("High frequency → tiny transformer", "At high frequency the transformer can be tiny. An optocoupler feeds back the output to hold 5 volts.")],
         "A switch-mode power supply (flyback)", "Why does an old 50 Hz adapter weigh so much more?"),
        ("ana_rw_mic", "Microphone amplifier", "Your voice makes millivolts in a mic. How does the speaker get volts?",
         {"kind": "blocks", "items": [{"label": "Mic", "sub": "≈10 mV", "at": 0}, {"label": "Pre-amp (op-amp)", "sub": "gain 100", "at": 1}, {"label": "Power amp", "sub": "current gain", "at": 2}, {"label": "Speaker", "sub": "≈1 V, watts", "at": 2}]},
         [("Voltage gain first", "A pre-amp, usually an op-amp, multiplies the voltage about a hundred times."), ("Then current gain", "A power amplifier, push pull transistors, supplies the current to move the speaker cone.")],
         "Pre-amp + power amplifier", "Gain in dB of a ×100 amplifier?"),
        ("ana_rw_switch", "Transistor as a switch", "A 3.3 V microcontroller pin drives a 12 V relay. How?",
         {"kind": "circuit", "els": [{"t": "TXT", "a": [6.5, 0.6], "label": "+12 V"}, {"t": "L", "a": [6.5, 1], "b": [6.5, 3.5], "label": "relay"}, {"t": "D", "a": [8, 3.5], "b": [8, 1], "label": "flyback", "at": 3},
                                     {"t": "W", "a": [6.5, 1], "b": [8, 1], "at": 3}, {"t": "W", "a": [6.5, 3.5], "b": [8, 3.5], "at": 3}, {"t": "NPN", "a": [6.2, 4.5]}, {"t": "R", "a": [1.5, 4.5], "b": [5.2, 4.5], "label": "1 kΩ"},
                                     {"t": "TXT", "a": [1.2, 3.9], "label": "3.3 V pin"}, {"t": "W", "a": [6.5, 5.5], "b": [6.5, 6.5]}, {"t": "GND", "a": [6.5, 6.5]}],
          "flow": [{"path": [[6.5, 1], [6.5, 6.5]], "at": 2}]},
         [("Pin can't give 12 V or 100 mA", "The pin gives only 3.3 volts and a few milliamps."), ("Small base current → big collector current", "So it drives a transistor's base. The transistor saturates and the relay coil gets the full 12 volts."),
          ("Diode protects from the coil's spike", "The diode across the coil kills the voltage spike when it switches off.")],
         "An NPN transistor switch + flyback diode", "What happens without the diode?"),
        ("ana_rw_solar", "Solar cell", "A solar panel is just a giant diode. How does light make current?",
         {"kind": "blocks", "items": [{"label": "Photon hits silicon", "at": 0}, {"label": "Electron-hole pair", "at": 1}, {"label": "PN junction field separates them", "at": 2}, {"label": "Current to load", "sub": "≈0.5 V per cell", "at": 3}]},
         [("Light frees electrons", "A photon with enough energy frees an electron, leaving a hole."), ("The junction's built-in field pushes them apart", "The built in field of the p n junction sweeps them to opposite sides."), ("Each cell ≈ 0.5–0.6 V", "Each cell gives about half a volt. Sixty cells in series make a panel.")],
         "A PN junction photodiode in reverse current", "Why does a shaded cell kill the whole string?"),
        ("ana_rw_7805", "7805 regulator", "A 7805 regulator on 12 V gets very hot. Why?",
         {"kind": "bars", "items": [{"label": "In", "v": 12, "txt": "12 V", "at": 0}, {"label": "Out", "v": 5, "txt": "5 V", "at": 1}, {"label": "Lost", "v": 7, "txt": "7 V × 1 A = 7 W", "at": 2, "color": "#ff5d5d"}]},
         [("Linear regulator = variable resistor", "A linear regulator works like an automatic resistor that burns off the extra voltage."), ("Heat = (Vin − Vout) × I", "At one amp, seven volts across it means seven watts of heat. Efficiency only five over twelve: 42 percent.")],
         "7 W of heat, 42% efficient", "What would a buck converter waste?"),
        ("ana_rw_fet", "Why MOSFETs won", "Why are almost all transistors in chips MOSFETs, not BJTs?",
         {"kind": "bars", "items": [{"label": "BJT", "v": 100, "txt": "needs base current", "at": 1}, {"label": "MOSFET", "v": 1, "txt": "≈0 gate current", "at": 2, "color": "#3ddc84"}]},
         [("BJT needs continuous base current", "A BJT needs base current all the time it's on."), ("MOSFET gate is an insulator", "A MOSFET's gate is insulated by oxide. Almost zero static current, and it shrinks well. Billions fit on one chip.")],
         "Insulated gate → near-zero static power", "Then why do power amps still use BJTs?"),
    ]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "analog", "real", topic, hook, v, ex, ans, cta, puzzle=False)
