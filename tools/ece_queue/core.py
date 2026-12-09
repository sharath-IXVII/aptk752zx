"""Shared helpers for the ECE Shorts script queue.
Every Short = hook -> explanation beats -> (pause) -> answer -> "Comment your answer!" with a twist question.
Numbers are always computed here in Python (never typed by hand), so every answer is checked."""
import math

LEVELS = {"y1": "", "y2": "", "y3": "",  # owner: no year labels on Shorts
           "gate": "GATE", "ies": "IES", "isro": "ISRO", "real": ""}  # owner: no badge on real-world Shorts either
SUBJECT_NAMES = {"analog": "Analog", "digital": "Digital", "network": "Networks", "comm": "Communication", "micro": "Microprocessors",
                 "memory": "Memory", "c": "C Programming", "vlsi": "VLSI", "signals": "Signals", "control": "Control", "power": "Power",
                 "em": "EM Waves"}
TAGS = {"analog": ["analog electronics", "diode", "transistor", "op amp"], "digital": ["digital electronics", "logic gates", "flip flop"],
        "network": ["network theory", "circuit analysis", "kvl kcl"], "comm": ["communication systems", "modulation", "wifi"],
        "micro": ["microprocessor", "8085", "8051", "computer architecture"], "memory": ["memory", "dram", "sram"],
        "c": ["c programming", "c output question", "coding"], "vlsi": ["vlsi", "cmos", "chip design"],
        "signals": ["signals and systems", "fourier", "dsp"], "control": ["control systems", "feedback", "pid"],
        "power": ["power electronics", "electrical machines", "motor"], "em": ["electromagnetics", "antenna", "microwave"]}
MAX_WORDS = 140   # ~55 s of Kokoro af_heart at 1.0x, with pauses

QUEUE: list = []


def eng(v: float, unit: str = "", digits: int = 3) -> str:
    """12000 -> '12 k', 0.0047 -> '4.7 m' (SI prefixes, 3 significant figures)."""
    if v == 0:
        return f"0 {unit}".strip()
    p = [(1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "µ"), (1e-9, "n"), (1e-12, "p")]
    for m, s in p:
        if abs(v) >= m * 0.9995:
            x = v / m; break
    else:
        m, s = 1e-12, "p"; x = v / m
    t = f"{x:.{digits}g}"
    if "e" in t:
        t = f"{x:.0f}"
    return f"{t} {s}{unit}".strip()


def num(v: float, d: int = 3) -> str:
    t = f"{v:.{d}g}"
    return t if "e" not in t else f"{v:.0f}"


UNITS = {"mA": "milliamps", "µA": "microamps", "nA": "nanoamps", "A": "amps", "kV": "kilovolts", "mV": "millivolts", "V": "volts",
         "kΩ": "kilo ohms", "MΩ": "mega ohms", "Ω": "ohms", "GHz": "gigahertz", "MHz": "megahertz", "kHz": "kilohertz", "Hz": "hertz",
         "mW": "milliwatts", "kW": "kilowatts", "MW": "megawatts", "W": "watts", "ns": "nanoseconds", "µs": "microseconds", "ms": "milliseconds", "ps": "picoseconds",
         "s": "seconds", "µF": "microfarads", "nF": "nanofarads", "pF": "picofarads", "mF": "millifarads", "F": "farads", "mH": "millihenries", "µH": "microhenries", "H": "henries",
         "dB": "dB", "kbps": "kilobits per second", "Mbps": "megabits per second", "Gbps": "gigabits per second", "bps": "bits per second", "rpm": "R P M",
         "km": "kilometres", "cm": "centimetres", "mm": "millimetres", "m": "metres", "kWh": "units", "KB": "kilobytes", "J": "joules", "mJ": "millijoules", "N": "newtons", "N·m": "newton metres", "Wh": "watt hours", "Ah": "amp hours", "m/s": "metres per second", "MT/s": "mega transfers per second", "GB/s": "gigabytes per second", "dBm": "dBm", "µC": "microcoulombs", "nC": "nanocoulombs", "MB": "megabytes", "GB": "gigabytes", "Kb": "kilobits"}
import re as _re
_UNIT_RE = _re.compile(r"(?<=\d) ?(" + "|".join(sorted(map(_re.escape, UNITS), key=len, reverse=True)) + r")(?![\w])")


def spoken(s: str) -> str:
    """Make on-screen maths readable for the voice."""
    s = _UNIT_RE.sub(lambda m: " " + UNITS[m.group(1)], s)
    r = [("µ", " micro "), ("Ω", " ohms"), ("kohms", " kilo ohms"), ("√", "root "), ("×", " times "), ("÷", " divided by "), ("≈", " about "),
         ("→", " gives "), ("λ", "lambda"), ("⁻¹", " inverse"), ("Γ", "gamma"), ("η", "eta"), ("ε", "epsilon "), ("ω", "omega"), ("ζ", "zeta"), ("α", "alpha"), ("β", "beta"), ("Δ", "delta "), ("δ", "delta"), ("∥", " parallel "), ("³", " cubed"), ("·", " "), ("₀", " naught"), (" 1 metres", " 1 metre"), (" = ", " equals "), (" / ", " over "), ("⊕", " XOR "), ("₂", ""), ("₁", " one"), ("ⁿ", " to the n"), ("π", "pi"), ("τ", "tau"), ("−", " minus "), ("²", " squared"), ("°", " degrees"), ("%", " percent"), ("≥", " at least "), ("≤", " at most ")]
    for a, b in r:
        s = s.replace(a, b)
    return " ".join(s.split())


def clean(x):
    """Drop None values (JSON null would confuse the visual's 'at' / 'until' checks)."""
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items() if v is not None}
    if isinstance(x, list):
        return [clean(v) for v in x]
    return x


def _sayable(t):
    import re as _re
    t = _re.sub(r"(^|[\s(])-(?=\d)", r"\1minus ", t)
    return t if _re.search(r"[A-Za-z]{2}", t) else "The answer is " + t


def add(id: str, subject: str, level: str, topic: str, hook: str, visual: dict, explain: list, answer: str, cta: str,
        hook_say: str | None = None, answer_say: str | None = None, puzzle: bool = True, question: str | None = None, cta_say: str | None = None):
    """explain: list of (on-screen text, narration[, visual overrides]). Steps count 1, 2, 3 ... after the hook (step 0)."""
    beats = [{"role": "hook", "show": hook, "say": spoken(hook_say or hook), "step": 0}]
    step = 0
    for e in explain:
        step += 1
        b = {"role": "explain", "show": e[0], "say": spoken(e[1]), "step": step}
        if len(e) > 2 and e[2]:
            b["visual"] = e[2]
        beats.append(b)
    if puzzle:  # pause BEFORE the last worked step, so neither the screen nor the voice gives the answer away
        at = len(beats) - 1 if len(explain) > 1 else len(beats)
        beats.insert(at, {"role": "explain", "show": question or "", "say": "Pause and work it out.", "think": True, "step": beats[at - 1]["step"]})
    step += 1
    beats.append({"role": "answer", "show": answer, "say": _sayable(answer_say or spoken(answer)), "step": step})
    beats.append({"role": "cta", "show": cta, "say": "Comment your answer! " + (cta_say or spoken(cta)), "step": step})
    words = sum(len(b["say"].split()) for b in beats)
    assert words <= MAX_WORDS, f"{id}: {words} words"
    assert len(hook) <= 110, f"{id}: hook too long"
    title = hook if len(hook) <= 88 else topic
    tags = TAGS[subject] + ["ece", "gate ece", "engineering", "electronics", "shorts"]
    desc = (f"{hook}\n\n{topic} — {SUBJECT_NAMES[subject]}{f" ({LEVELS[level]})" if LEVELS[level] else ""}.\n"
            + "\n".join("• " + spoken(b["show"]) for b in beats if b["role"] == "explain" and b["show"] and not b.get("think"))
            + f"\n\nAnswer: {answer}\n\n{cta}\nComment your answer! New ECE Shorts every day.\n\n#shorts #ECE #{SUBJECT_NAMES[subject].replace(' ', '')} #GATE #Electronics #Engineering")
    QUEUE.append({"id": id, "theme": "ece", "engine": "kokoro", "kokoro_voice": "af_heart", "speed": 1.0, "subject": subject, "subject_name": SUBJECT_NAMES[subject], "level": LEVELS[level], "topic": topic,
                  "visual": clean(visual), "beats": clean(beats), "answer": answer, "words": words,
                  "yt": {"title": (title + " #shorts")[:100], "description": desc[:4900], "tags": tags}})


# ---------------------------------------------------------------- schematic helpers (grid units of 100 on a 10 x 9 panel)
def loop_circuit(parts: list, label_src: str, src_t: str = "V"):
    """A simple series loop: source on the left, parts along the top and right. parts: [(type, label)]."""
    els = [{"t": src_t, "a": [1.5, 7], "b": [1.5, 2], "label": label_src}, {"t": "W", "a": [1.5, 2], "b": [2.5, 2]}]
    slots = [([2.5, 2], [5, 2]), ([5, 2], [7.5, 2]), ([8.5, 3], [8.5, 6]), ([7.5, 7], [5, 7])]
    path = [[1.5, 7], [1.5, 2], [8.5, 2], [8.5, 7], [1.5, 7]]
    used = 0
    for (t, lab), (a, b) in zip(parts, slots):
        els.append({"t": t, "a": a, "b": b, "label": lab, "hl": None}); used += 1
    # fill wires between
    if used < 2: els.append({"t": "W", "a": [5, 2], "b": [7.5, 2]})
    els += [{"t": "W", "a": [7.5, 2], "b": [8.5, 2]}, {"t": "W", "a": [8.5, 2], "b": [8.5, 3]}]
    if used < 3: els.append({"t": "W", "a": [8.5, 3], "b": [8.5, 6]})
    els.append({"t": "W", "a": [8.5, 6], "b": [8.5, 7]}); els.append({"t": "W", "a": [8.5, 7], "b": [7.5, 7]})
    if used < 4: els.append({"t": "W", "a": [7.5, 7], "b": [5, 7]})
    els.append({"t": "W", "a": [5, 7], "b": [1.5, 7]})
    return els, path
