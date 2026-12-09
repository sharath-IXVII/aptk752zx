import math
from .core import add, eng, num


def run():
    # 1. synchronous speed / slip
    for f, p in [(50, 4), (50, 2), (60, 6), (50, 6), (50, 8), (60, 4)]:
        ns = 120 * f / p
        add(f"pow_ns_{f}_{p}", "power", "y3", "Synchronous speed", f"A {p}-pole induction motor on {f} Hz. Synchronous speed?",
            {"kind": "steps", "lines": [{"t": "N s = 120 f / P", "at": 1}, {"t": f"= 120 × {f} / {p}", "at": 1}, {"t": f"N s = {num(ns, 4)} rpm", "at": 2, "box": True}]},
            [("The stator field rotates", "Three phase currents make a magnetic field that rotates."), ("N s = 120 f / P", "Its speed is 120 f over the number of poles.")],
            f"{num(ns, 4)} rpm", "Can the rotor ever reach this speed? Why not?", question="N s = ?")
    for f, p, n in [(50, 4, 1440), (50, 2, 2900), (50, 6, 960), (60, 4, 1710)]:
        ns = 120 * f / p; s = (ns - n) / ns
        add(f"pow_slip_{f}_{p}_{n}", "power", "y3", "Induction motor slip", f"{p}-pole, {f} Hz motor runs at {n} rpm. Slip?",
            {"kind": "steps", "lines": [{"t": f"N s = {num(ns, 4)} rpm", "at": 1}, {"t": "s = (N s − N) / N s", "at": 2}, {"t": f"s = {num(s * 100)}%", "at": 3, "box": True}]},
            [(f"N s = {num(ns, 4)} rpm", f"Synchronous speed is {num(ns, 4)} R P M."), ("Rotor must lag to get current", "The rotor must run slower, or no current is induced in it."), ("Slip = (N s − N)/N s", "Slip is the fraction it lags.")],
            f"s = {num(s * 100)}%", "What's the rotor current frequency?", question="Slip = ?")
    add("pow_rw_train", "power", "real", "How an electric train moves", "A 25 kV electric train: how does that become wheel torque?",
        {"kind": "blocks", "items": [{"label": "25 kV AC overhead", "sub": "pantograph", "at": 0}, {"label": "Transformer", "sub": "steps down", "at": 1}, {"label": "Rectifier → DC link", "at": 1},
                                     {"label": "IGBT inverter (VFD)", "sub": "variable f, V", "at": 2}, {"label": "3-phase induction motors", "at": 3}]},
        [("Step down, rectify", "The pantograph collects 25 kilovolts AC. An on-board transformer steps it down and it's rectified to DC."), ("IGBT inverter makes variable-frequency AC", "IGBT inverters turn DC into three phase AC of any frequency."),
         ("Frequency sets speed", "Low frequency at start for huge torque, higher frequency for speed. Braking runs it as a generator and feeds power back.")],
        "Transformer → rectifier → VFD → induction motor", "What is regenerative braking?", puzzle=False)
    # 2. transformer
    for vp, n1, n2 in [(230, 1000, 50), (11e3, 2000, 80), (230, 500, 1000), (120, 600, 30), (230, 920, 48)]:
        vs = vp * n2 / n1
        add(f"pow_xfmr_{vp:.0f}_{n1}_{n2}", "power", "y1", "Transformer turns ratio", f"Transformer: {eng(vp, 'V')} primary, {n1} turns : {n2} turns. Secondary voltage?",
            {"kind": "circuit", "els": [{"t": "AC", "a": [1.5, 6.5], "b": [1.5, 2.5], "label": eng(vp, "V")}, {"t": "W", "a": [1.5, 2.5], "b": [4, 2.5]}, {"t": "L", "a": [4, 2.5], "b": [4, 6.5], "label": f"{n1}"}, {"t": "W", "a": [4, 6.5], "b": [1.5, 6.5]},
                                        {"t": "L", "a": [6, 6.5], "b": [6, 2.5], "label": f"{n2}"}, {"t": "W", "a": [6, 2.5], "b": [8.5, 2.5]}, {"t": "R", "a": [8.5, 2.5], "b": [8.5, 6.5], "label": "load"}, {"t": "W", "a": [8.5, 6.5], "b": [6, 6.5]},
                                        {"t": "TXT", "a": [5, 1.5], "label": "core"}]},
            [("V ∝ turns", "Both coils share the same flux, so voltage per turn is the same."), (f"V s = V p × N₂/N₁", f"Secondary voltage is primary times {n2} over {n1}.")],
            f"V s = {eng(vs, 'V')}", "Why doesn't a transformer work on DC?", question="V s = ?")
    # 3. buck / boost
    for vin, d in [(12, 0.5), (24, 0.25), (48, 0.1), (5, 0.66), (19, 0.26)]:
        add(f"pow_buck_{vin}_{d}", "power", "y3", "Buck converter", f"Buck converter, {vin} V in, duty cycle {num(d * 100)}%. Ideal output?",
            {"kind": "plot", "x": [0, 3], "y": [-0.2, 1.3], "curves": [{"fn": "pulse", "freq": 1, "duty": d, "at": 1}, {"fn": "line", "m": 0, "c": d, "at": 2, "color": "#0a9b55", "w": 9}], "xl": "time", "yl": "V / V in"},
            [("Switch on D of the time", "The MOSFET connects the input for a fraction D of every cycle."), ("LC filter averages", "The inductor and capacitor average that pulse train."), ("V out = D × V in", "So V out is D times V in, with almost no loss.")],
            f"V out = {num(d * vin)} V", "Why is this ~95% efficient but a resistor divider isn't?", question="V out = ?")
    for vin, d in [(5, 0.5), (12, 0.75), (3.7, 0.26), (24, 0.5)]:
        add(f"pow_boost_{vin}_{d}", "power", "gate", "Boost converter", f"Boost converter, {vin} V in, duty {num(d * 100)}%. Ideal output?",
            {"kind": "steps", "lines": [{"t": "V out = V in / (1 − D)", "at": 1}, {"t": f"= {vin} / {num(1 - d)}", "at": 2}, {"t": f"V out = {num(vin / (1 - d))} V", "at": 3, "box": True}]},
            [("Inductor stores energy when ON", "When the switch is on, the inductor stores energy."), ("Releases it on top of V in", "When off, it dumps it through the diode on top of the input voltage."), ("V out = V in / (1 − D)", "Volt second balance gives V in over one minus D.")],
            f"V out = {num(vin / (1 - d))} V", "Your phone's power bank uses this. For what?", question="V out = ?")
    # 4. 3-phase, kWh, PF
    for vl in [415, 400, 11e3, 440]:
        add(f"pow_3ph_{vl:.0f}", "power", "y2", "Three-phase voltages", f"Line voltage is {eng(vl, 'V')} in a star system. Phase voltage?",
            {"kind": "steps", "lines": [{"t": "V line = √3 × V phase", "at": 1}, {"t": f"V ph = {eng(vl, 'V')} / 1.732", "at": 2}, {"t": f"= {eng(vl / math.sqrt(3), 'V')}", "at": 3, "box": True}]},
            [("Line voltage = difference of two phases", "Line voltage is between two phases 120 degrees apart."), ("That's √3 × phase", "Their difference is root three times one phase.")],
            f"{eng(vl / math.sqrt(3), 'V')}", "Why does India's 415 V give 230 V at home?", question="V ph = ?")
    for app, w, h, days in [("1.5 ton AC", 1500, 8, 30), ("LED bulb", 9, 6, 30), ("geyser", 2000, 1, 30), ("fridge (avg)", 150, 24, 30), ("laptop", 65, 5, 30)]:
        u = w * h * days / 1000
        add(f"pow_kwh_{app.split()[0]}_{w}", "power", "y1", "Electricity units", f"A {w} W {app} runs {h} h a day for {days} days. How many units?",
            {"kind": "steps", "lines": [{"t": "1 unit = 1 kWh", "at": 1}, {"t": f"{w} W × {h} h × {days}", "at": 2}, {"t": f"= {num(u, 4)} kWh", "at": 3, "box": True}]},
            [("1 unit = 1 kWh", "One unit on your bill is one kilowatt hour."), ("Energy = power × time", "Multiply power by hours.")],
            f"{num(u, 4)} units", "At ₹8 a unit, what's the bill?", question="Units = ?", cta_say="At eight rupees a unit, what's the bill?")
    for p, v, i in [(1000, 230, 5), (2000, 230, 10), (500, 230, 3)]:
        pf = p / (v * i)
        add(f"pow_pf_{p}", "power", "y2", "Power factor", f"A motor draws {i} A at {v} V and uses {p} W. Power factor?",
            {"kind": "bars", "items": [{"label": "Apparent", "v": v * i, "txt": f"{v * i} VA", "at": 1}, {"label": "Real", "v": p, "txt": f"{p} W", "at": 1, "color": "#0a9b55"}]},
            [("Apparent power = V × I", f"Apparent power is V times I: {v * i} volt amps."), ("PF = real / apparent", "Power factor is real power over apparent power.")],
            f"PF = {num(pf)}", "Why do factories add capacitors?", question="PF = ?")
    rw = [("pow_rw_ups", "Inverter / UPS", "Power cut! How does a home inverter make 230 V AC from a 12 V battery?",
           {"kind": "blocks", "items": [{"label": "12 V battery", "at": 0}, {"label": "MOSFET H-bridge", "sub": "PWM, 50 Hz sine", "at": 1}, {"label": "Step-up transformer", "sub": "12 → 230 V", "at": 2}, {"label": "Your fan and lights", "at": 2}]},
           [("H-bridge flips DC both ways", "Four MOSFETs in an H bridge switch the battery voltage back and forth, fifty times a second."), ("PWM shapes a sine, transformer steps it up", "Fast PWM shapes it into a sine, and a transformer steps it up to 230 volts.")],
           "H-bridge PWM + step-up transformer", "Why is a 'pure sine' inverter better for fans?"),
          ("pow_rw_mcb", "MCB trip", "An MCB trips in milliseconds on a short circuit. How?",
           {"kind": "blocks", "items": [{"label": "Overload", "sub": "bimetal strip heats, bends", "at": 0}, {"label": "Short circuit", "sub": "magnetic coil pulls instantly", "at": 1}, {"label": "Latch releases → contacts open", "at": 2}]},
           [("Two trip mechanisms", "An MCB has two: a bimetal strip for slow overloads, and a magnetic coil for shorts."), ("Short → coil snaps the latch", "A short sends huge current through the coil, which yanks the latch open in milliseconds. Unlike a fuse, you can reset it.")],
           "Thermal + magnetic trip", "What does an RCCB detect that an MCB can't?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "power", "real", topic, hook, v, ex, ans, cta, puzzle=False)
