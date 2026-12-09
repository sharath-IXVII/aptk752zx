import math
from .core import add, eng, num

C0 = 3e8; E0 = 8.854e-12


def run():
    for f in [2.45e9, 50, 1e9, 28e9, 10e9, 300e6]:
        lam = C0 / f
        add(f"em_lambda_{f:.0e}", "em", "y1", "Wavelength", f"What is the wavelength of a {eng(f, 'Hz')} wave in air?",
            {"kind": "plot", "x": [0, 2], "y": [-1.3, 1.3], "curves": [{"fn": "sin", "freq": 1, "at": 0}], "marks": [{"x": 0.25, "label": "", "at": 1}, {"x": 1.25, "label": "λ", "at": 1}], "xl": "distance", "yl": "E"},
            [("λ = c / f", "Wavelength is the speed of light divided by frequency."), (f"3×10⁸ / {eng(f, 'Hz')}", "Divide.")],
            f"λ = {eng(lam, 'm')}", "Microwave ovens use 2.45 GHz. Why that frequency?" if f != 2.45e9 else "Why is the oven door mesh safe?", question="λ = ?")
    for g in [(75, 50), (100, 50), (25, 50), (50, 50), (150, 50), (300, 75)]:
        zl, z0 = g; gam = (zl - z0) / (zl + z0); vswr = (1 + abs(gam)) / (1 - abs(gam)) if abs(gam) < 1 else float("inf")
        add(f"em_vswr_{zl}_{z0}", "em", "gate", "Reflection and VSWR", f"A {z0} Ω line feeds a {zl} Ω load. Reflection coefficient and VSWR?",
            {"kind": "steps", "lines": [{"t": "Γ = (Z L − Z₀)/(Z L + Z₀)", "at": 1}, {"t": f"Γ = ({zl} − {z0})/({zl} + {z0}) = {num(gam)}", "at": 1, "s": 44}, {"t": "VSWR = (1 + |Γ|)/(1 − |Γ|)", "at": 2}, {"t": f"VSWR = {num(vswr)}", "at": 3, "box": True}]},
            [("Mismatch reflects power back", "When the load doesn't match the line, part of the wave reflects."), ("Γ = (Z L − Z₀)/(Z L + Z₀)", f"Gamma is {num(gam)}."), ("VSWR from |Γ|", "Then V S W R is one plus gamma over one minus gamma.")],
            f"Γ = {num(gam)}, VSWR = {num(vswr)}", "What fraction of the power is reflected?", question="Γ, VSWR = ?")
    for a_cm2, d_mm, er in [(1, 1, 1), (100, 0.1, 4), (10, 0.01, 3.9), (4, 2, 1)]:
        c = er * E0 * a_cm2 * 1e-4 / (d_mm * 1e-3)
        add(f"em_cap_{a_cm2}_{d_mm}_{er}", "em", "y1", "Parallel-plate capacitor", f"Plates {a_cm2} cm², gap {d_mm} mm, εr = {er}. Capacitance?",
            {"kind": "steps", "lines": [{"t": "C = ε₀ εr A / d", "at": 0}, {"t": f"A = {num(a_cm2 * 1e-4)} m², d = {num(d_mm * 1e-3)} m", "at": 1}, {"t": f"= 8.85p × {er} × A / d", "at": 1}, {"t": f"C ≈ {eng(c, 'F')}", "at": 2, "box": True}]},
            [("C = ε₀ εr A / d", "Capacitance is epsilon times area over gap."), ("Convert to metres", "Convert area to square metres and the gap to metres.")],
            f"C ≈ {eng(c, 'F')}", "How do chips get big C in tiny area?", question="C = ?")
    for t_us in [100, 1000, 6.67, 2]:
        r = C0 * t_us * 1e-6 / 2
        add(f"em_radar_{t_us}", "em", "y3", "Radar range", f"A radar echo returns after {num(t_us)} µs. How far is the target?",
            {"kind": "steps", "lines": [{"t": "R = c t / 2", "at": 1}, {"t": f"= 3×10⁸ × {num(t_us)} µs / 2", "at": 1}, {"t": f"R = {eng(r, 'm')}", "at": 2, "box": True}]},
            [("Wave goes there AND back", "The pulse travels to the target and back, so divide by two."), ("R = c t / 2", "Range is c times t over two.")],
            f"R = {eng(r, 'm')}", "How does radar measure speed too?", question="R = ?")
    for f, sigma_name, delta in [(50, "copper", 9.3e-3), (1e6, "copper", 66e-6), (1e9, "copper", 2.1e-6)]:
        add(f"em_skin_{f:.0e}", "em", "gate", "Skin effect", f"How deep does a {eng(f, 'Hz')} current flow into copper?",
            {"kind": "plot", "x": [0, 5], "y": [0, 1.1], "curves": [{"fn": "discharge", "tau": 1, "amp": 1, "at": 1}], "marks": [{"x": 1, "label": "δ", "y": 0.368, "at": 2}], "xl": "depth / δ", "yl": "current density"},
            [("AC crowds to the surface", "AC current crowds near the surface of a conductor."), ("δ = 1/√(π f μ σ)", "The skin depth shrinks as one over root f. For copper, about 66 millimetres over root f.")],
            f"δ ≈ {eng(delta, 'm')}", "Why are high-power RF lines hollow tubes?", question="δ = ?")
    rw = [("em_rw_faraday", "Faraday cage", "Why does your phone lose signal in a lift?",
           {"kind": "blocks", "items": [{"label": "Radio wave hits metal", "at": 0}, {"label": "Free electrons move", "sub": "cancel the field inside", "at": 1}, {"label": "Inside ≈ no field", "at": 2}]},
           [("A metal box is a Faraday cage", "A metal lift is a Faraday cage."), ("Charges rearrange to cancel the field", "The wave pushes free electrons in the metal, and they create an opposite field that cancels it inside. Holes smaller than the wavelength don't help the signal.")],
           "Faraday cage shielding", "Why can you see through the microwave door but waves don't escape?"),
          ("em_rw_coax", "Coaxial cable", "Why is TV cable 75 Ω and Wi-Fi gear 50 Ω?",
           {"kind": "bars", "items": [{"label": "30 Ω", "v": 30, "txt": "max power", "at": 0}, {"label": "50 Ω", "v": 50, "txt": "compromise", "at": 1, "color": "#0a9b55"}, {"label": "77 Ω", "v": 77, "txt": "min loss", "at": 1}]},
           [("Z₀ set by inner/outer diameter", "A coax's impedance depends on the ratio of its diameters and the insulation."), ("Lowest loss ≈ 77 Ω, max power ≈ 30 Ω", "Loss is lowest near 77 ohms, so TV uses 75. Power handling peaks near 30 ohms. 50 is the compromise for transmitters.")],
           "Loss vs power trade-off", "What happens if you join 75 Ω to 50 Ω?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "em", "real", topic, hook, v, ex, ans, cta, puzzle=False)
