import math
from fractions import Fraction
from .core import add, eng, num


def run():
    # 1. period of sum of sinusoids
    for w1, w2 in [((2, 3), (3, 4)), ((1, 1), (3, 2)), ((4, 1), (6, 1)), ((5, 2), (5, 3)), ((2, 1), (3, 1)), ((3, 1), (7, 2))]:
        # x(t) = cos(w1 pi t) + sin(w2 pi t), w as Fraction a/b  -> period 2/w
        f1 = Fraction(*w1); f2 = Fraction(*w2); T1 = Fraction(2) / f1; T2 = Fraction(2) / f2
        # LCM of fractions = lcm(numerators)/gcd(denominators)
        T = Fraction(math.lcm(T1.numerator, T2.numerator), math.gcd(T1.denominator, T2.denominator))
        s1 = f"{f1}π" if f1 != 1 else "π"; s2 = f"{f2}π" if f2 != 1 else "π"
        add(f"sig_period_{w1}_{w2}".replace(" ", "").replace("(", "").replace(")", "").replace(",", "_"), "signals", "gate", "Fundamental period", f"x(t) = cos({s1}t) + sin({s2}t). Fundamental period?",
            {"kind": "plot", "x": [0, float(T)], "y": [-2.2, 2.2], "curves": [{"fn": "sin", "freq": float(f1) / 2, "phase": 90, "at": 1, "color": "#93a0b8", "dash": True}, {"fn": "sin", "freq": float(f2) / 2, "at": 1, "color": "#93a0b8", "dash": True},
                                                                              {"fn": "pts", "pts": [[k * float(T) / 300, math.cos(float(f1) * math.pi * k * float(T) / 300) + math.sin(float(f2) * math.pi * k * float(T) / 300)] for k in range(301)], "at": 3}], "xl": "t", "yl": "x(t)"},
            [(f"T₁ = 2π/{s1} = {T1},  T₂ = {T2}", f"Each part's period is two pi over omega: {T1} and {T2}."), ("Sum repeats at the LCM", "The sum repeats only when both repeat together: the least common multiple."),
             (f"LCM({T1}, {T2})", "Take the LCM.")],
            f"T = {T}", "Is cos(t) + cos(πt) periodic?", question="T = ?")
    # 2. convolution length / DFT
    for n, m in [(5, 3), (10, 4), (100, 20), (8, 8)]:
        add(f"sig_conv_{n}_{m}", "signals", "y3", "Linear convolution length", f"Convolve a {n}-sample signal with a {m}-sample filter. Output length?",
            {"kind": "steps", "lines": [{"t": f"x: {n} samples, h: {m} samples", "at": 0, "s": 50}, {"t": "slide h across x", "at": 1}, {"t": f"N + M − 1 = {n + m - 1}", "at": 2, "box": True}]},
            [("Slide one over the other", "Convolution slides the filter across the signal, from first overlap to last."), ("First touch to last touch", "That covers N plus M minus one positions.")],
            f"{n + m - 1} samples", "Minimum DFT size to do this with circular convolution?", question="Length?")
    for fs, n in [(8e3, 256), (44.1e3, 1024), (1e6, 4096), (48e3, 2048), (10e3, 100)]:
        add(f"sig_dft_{fs:.0f}_{n}", "signals", "gate", "FFT frequency resolution", f"Sample at {eng(fs, 'Hz')}, take a {n}-point FFT. Frequency resolution?",
            {"kind": "steps", "lines": [{"t": "Δf = f s / N", "at": 1}, {"t": f"= {eng(fs, 'Hz')} / {n}", "at": 1}, {"t": f"Δf ≈ {eng(fs / n, 'Hz')}", "at": 2, "box": True}]},
            [("N bins span 0 … f s", "An N point FFT splits zero to f s into N bins."), ("Bin spacing = f s / N", "So bins are f s over N apart.")],
            f"Δf ≈ {eng(fs / n, 'Hz')}", "How do you get finer resolution?", question="Δf = ?")
    # 3. system properties
    props = [("y(t) = x²(t)", "nonlinear", "Doubling x quadruples y: nonlinear. It's time-invariant and memoryless."),
             ("y(t) = x(t − 2)", "linear, time-invariant", "A pure delay is linear and time-invariant, and causal."),
             ("y(t) = t·x(t)", "linear, time-VARIANT", "Linear, but the gain t changes with time, so it's time-variant."),
             ("y(n) = x(n + 1)", "non-causal", "It needs the next sample, a future input. Non-causal."),
             ("y(t) = x(t) + 3", "nonlinear", "Zero in doesn't give zero out, so it fails linearity."),
             ("y(n) = x(−n)", "time-variant", "Time reversal: shifting the input shifts the output the opposite way. Time-variant.")]
    for k, (sys, ans, why) in enumerate(props):
        add(f"sig_prop_{k}", "signals", "gate", "System properties", f"Is {sys} linear? time-invariant? causal?",
            {"kind": "steps", "lines": [{"t": sys, "at": 0, "s": 80}, {"t": "test: a·x₁ + b·x₂ ?", "at": 1, "s": 44}, {"t": "test: shift x by t₀ ?", "at": 1, "s": 44}, {"t": ans, "at": 2, "box": True, "s": 50}]},
            [("Apply each test", "Check linearity with scaling and adding, time-invariance with a shift, causality with future inputs."), ("Result", why)],
            ans.capitalize(), "Is a differentiator causal? Stable?", question="Properties?")
    # 4. Fourier facts
    add("sig_square_harm", "signals", "y3", "Square wave harmonics", "A square wave is made of sine waves. Which harmonics?",
        {"kind": "plot", "x": [0, 2], "y": [-1.4, 1.4], "curves": [{"fn": "sin", "freq": 1, "amp": 1.273, "at": 1, "color": "#93a0b8", "dash": True}, {"fn": "pts", "pts": [[k / 200, sum(4 / math.pi / h * math.sin(2 * math.pi * h * k / 200) for h in (1, 3, 5, 7, 9))] for k in range(401)], "at": 2}], "xl": "t", "yl": "x(t)"},
        [("Fundamental + 3rd + 5th …", "Add the fundamental, then a third harmonic at one third the amplitude, then a fifth at one fifth."), ("Only odd harmonics, amplitude 1/n", "Only odd harmonics, falling as one over n. Even ones cancel by half-wave symmetry.")],
        "Odd harmonics, amplitude ∝ 1/n", "What's the Gibbs phenomenon overshoot?")
    rw = [("sig_rw_anc", "Noise-cancelling headphones", "How do noise-cancelling headphones delete sound?",
           {"kind": "plot", "x": [0, 2], "y": [-1.4, 1.4], "curves": [{"fn": "sin", "freq": 2, "at": 0}, {"fn": "sin", "freq": 2, "phase": 180, "at": 1, "color": "#d62828"}, {"fn": "line", "m": 0, "c": 0, "at": 2, "color": "#0a9b55", "w": 10}], "xl": "time", "yl": "pressure"},
           [("Mic hears the noise", "A microphone picks up the outside noise."), ("Play the inverted wave", "A DSP plays the same wave, inverted, 180 degrees out of phase."), ("They add to ≈ zero", "The two add up to nearly zero at your ear. Works best for low, steady sounds.")],
           "Destructive interference (anti-noise)", "Why does it fail for sudden sounds?"),
          ("sig_rw_jpeg", "JPEG", "How does JPEG make a photo 10× smaller?",
           {"kind": "blocks", "items": [{"label": "8×8 pixel blocks", "at": 0}, {"label": "DCT", "sub": "pixels → frequencies", "at": 1}, {"label": "Quantize", "sub": "drop fine detail", "at": 2}, {"label": "Huffman coding", "at": 2}]},
           [("Transform to frequencies", "JPEG converts each 8 by 8 block into frequencies with the discrete cosine transform."), ("Throw away what eyes miss", "High-frequency detail, which our eyes barely notice, is rounded off. Then it's entropy coded.")],
           "DCT + quantization", "Why do JPEGs get blocky edges?"),
          ("sig_rw_shazam", "Shazam", "How does Shazam recognize a song in 3 seconds of noise?",
           {"kind": "blocks", "items": [{"label": "Record 3 s", "at": 0}, {"label": "FFT → spectrogram", "at": 1}, {"label": "Pick loudest peaks", "sub": "fingerprint hashes", "at": 2}, {"label": "Match in database", "at": 2}]},
           [("Spectrogram", "The app takes short FFTs to make a spectrogram: frequency versus time."), ("Peak pairs = fingerprint", "It keeps only the strongest peaks and hashes pairs of them. Noise rarely creates strong peaks, so matching still works.")],
           "FFT spectrogram fingerprints", "Why use peaks instead of the whole spectrum?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "signals", "real", topic, hook, v, ex, ans, cta, puzzle=False)
