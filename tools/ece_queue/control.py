import math
from .core import add, eng, num


def run():
    # 1. second-order overshoot
    for wn2, two_zeta_wn in [(25, 6), (100, 10), (16, 4), (4, 2), (9, 3), (64, 8), (36, 12)]:
        wn = math.sqrt(wn2); z = two_zeta_wn / (2 * wn)
        mp = 100 * math.exp(-z * math.pi / math.sqrt(1 - z * z)) if z < 1 else 0
        add(f"ctl_mp_{wn2}_{two_zeta_wn}", "control", "gate", "Second-order overshoot", f"G(s) = {wn2} / (s² + {two_zeta_wn}s + {wn2}). Peak overshoot for a step?",
            {"kind": "plot", "x": [0, 8 / wn * 3], "y": [0, 1.8], "curves": [{"fn": "damped", "zeta": min(z, 0.999), "wn": wn / 3 * 1, "amp": 1, "at": 3}], "hlines": [{"y": 1, "label": "final", "at": 3}], "xl": "time", "yl": "step response"},
            [(f"ωₙ² = {wn2} → ωₙ = {num(wn)}", f"Match with s squared plus two zeta omega n s plus omega n squared. Omega n is {num(wn)}."),
             (f"2ζωₙ = {two_zeta_wn} → ζ = {num(z)}", f"Two zeta omega n is {two_zeta_wn}, so zeta is {num(z)}."),
             ("M p = e^(−ζπ/√(1−ζ²))", "Overshoot depends only on zeta.")],
            f"M p ≈ {num(mp)}%" if z < 1 else "No overshoot (ζ ≥ 1)", "What is the settling time (2%)?", question="M p = ?")
    # 2. steady-state error
    for k, typ in [(9, 0), (4, 0), (19, 0), (10, 1), (5, 1), (99, 0)]:
        if typ == 0:
            ess = 1 / (1 + k); ans = f"e ss = 1/(1+{k}) = {num(ess)}"; hook = f"Unity feedback, G(s) = {k}/(s+1). Steady-state error for a unit step?"
            ex = [("Type 0 system", "No pole at the origin, so it's a type zero system."), (f"K p = G(0) = {k}", f"Position constant K p is G of zero: {k}."), ("e ss = 1/(1 + K p)", "Error is one over one plus K p.")]
        else:
            ess = 1 / k; ans = f"e ss = 1/K v = {num(ess)}"; hook = f"Unity feedback, G(s) = {k}/(s(s+1)). Steady-state error for a unit RAMP?"
            ex = [("Type 1: one integrator", "One pole at the origin: type one. Step error is zero."), (f"K v = lim s·G(s) = {k}", f"For a ramp, velocity constant K v is {k}."), ("e ss = 1/K v", "Error is one over K v.")]
        add(f"ctl_ess_{k}_{typ}", "control", "gate", "Steady-state error", hook,
            {"kind": "plot", "x": [0, 6], "y": [0, 1.25 if typ == 0 else 6.2], "curves": ([{"fn": "line", "m": 0, "c": 1, "at": 0, "dash": True, "color": "#93a0b8"}, {"fn": "charge", "tau": 0.8, "amp": 1 - ess, "at": 3}] if typ == 0 else
                                                                                      [{"fn": "line", "m": 1, "c": 0, "at": 0, "dash": True, "color": "#93a0b8"}, {"fn": "line", "m": 1, "c": -ess * 3, "at": 3}]), "xl": "time", "yl": "output"},
            ex, ans, "How do you make that error zero?", question="e ss = ?")
    # 3. Routh: s³ + a s² + b s + K stable for 0 < K < ab
    for a, b in [(3, 2), (6, 11), (5, 4), (2, 8), (10, 3)]:
        add(f"ctl_routh_{a}_{b}", "control", "gate", "Routh-Hurwitz", f"s³ + {a}s² + {b}s + K = 0. For which K is the system stable?",
            {"kind": "table", "head": ["row", "col 1", "col 2"], "rows": [["s³", "1", str(b)], ["s²", str(a), "K"], ["s¹", f"({a * b} − K)/{a}", "0"], ["s⁰", "K", ""]], "row_at": [1, 1, 2, 2]},
            [("Build the Routh array", "Write the coefficients in the first two rows."), (f"s¹ row: ({a}·{b} − K)/{a}", "The s one entry is a b minus K, over a."), ("First column must stay positive", "No sign changes allowed in the first column.")],
            f"0 < K < {a * b}", f"What happens exactly at K = {a * b}?", question="K range?")
    # 4. closed-loop gain
    for g, h in [(100, 0.1), (1000, 0.01), (10, 1), (50, 0.2), (1e5, 0.1)]:
        t = g / (1 + g * h)
        add(f"ctl_cl_{g:.0f}_{h}", "control", "y3", "Negative feedback gain", f"Forward gain G = {num(g)}, feedback H = {h}. Closed-loop gain?",
            {"kind": "blocks", "dir": "across", "items": [{"label": "Σ", "sub": "+ / −", "at": 0}, {"label": f"G = {num(g)}", "at": 0}, {"label": f"H = {h}", "sub": "feedback", "at": 1}]},
            [("T = G / (1 + GH)", "Closed-loop gain is G over one plus G H."), (f"GH = {num(g * h)}", f"Loop gain G H is {num(g * h)}." + (" When it's large, T is about one over H." if g * h > 20 else ""))],
            f"T = {num(t)}", "Why is high loop gain good for accuracy?", question="T = ?")
    # 5. stability by poles
    for poles, ans in [(["−2", "−3"], "Stable"), (["−1", "+2"], "Unstable"), (["−1 ± j2"], "Stable, oscillatory decay"), (["± j3"], "Marginally stable"), (["0", "−4"], "Marginally stable"), (["+1 ± j1"], "Unstable, growing oscillation")]:
        add(f"ctl_poles_{'_'.join(poles)}".replace("±", "pm").replace(" ", "").replace("+", "p").replace("−", "m"), "control", "y3", "Stability from poles", f"Closed-loop poles at s = {', '.join(poles)}. Stable?",
            {"kind": "steps", "lines": [{"t": "s = " + ", ".join(poles), "at": 0, "s": 70}, {"t": "left half-plane → decays", "at": 1}, {"t": "right half-plane → grows", "at": 1}, {"t": ans, "at": 2, "box": True, "s": 50}]},
            [("Each pole gives e^(st)", "Each pole gives a term e to the s t."), ("Real part decides", "Negative real part decays, positive grows, zero on the axis neither decays nor grows.")],
            ans, "Where do poles of an AC thermostat sit?", question="Stable?")
    rw = [("ctl_rw_cruise", "Cruise control", "Your car holds 80 km/h up a hill. What's doing it?",
           {"kind": "blocks", "items": [{"label": "Set speed 80", "at": 0}, {"label": "Error = 80 − actual", "at": 1}, {"label": "PI controller", "sub": "throttle command", "at": 2}, {"label": "Engine + car", "at": 2}, {"label": "Speed sensor feeds back", "at": 3}]},
           [("Closed loop", "A speed sensor measures actual speed and compares it to 80."), ("PI controller", "The proportional part reacts to the error, the integral part keeps adding throttle until the error is exactly zero."), ("Hill = disturbance", "The hill is a disturbance; feedback rejects it.")],
           "A PI feedback controller", "Why add 'I' and not just 'P'?"),
          ("ctl_rw_drone", "Drone PID", "How does a drone stay level in wind?",
           {"kind": "blocks", "items": [{"label": "Gyro + accelerometer", "sub": "1000× per second", "at": 0}, {"label": "PID per axis", "at": 1}, {"label": "Motor speeds", "at": 2}]},
           [("Measure tilt fast", "The IMU measures tilt a thousand times a second."), ("PID corrects", "A PID loop for roll, pitch and yaw: P pushes back, I removes drift, D damps the wobble.")],
           "PID control loops", "What happens if D gain is too high?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "control", "real", topic, hook, v, ex, ans, cta, puzzle=False)
