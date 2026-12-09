"""Turns every text-only visual (equation steps, labelled boxes, bars) into an animated drawn scene.

Each topic gets a picture in the top of the panel (y 0..600) that shows the idea happening;
the existing working, if any, stays as a short caption underneath (y 640..880).
"""
import math
import re
from .sc import I, sig, scope, radio, flow, txt, arrow, line, box, sub, noise

TEXT_KINDS = ("steps", "blocks", "bars", "table")


def nums(e):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?", e["id"].split("_", 2)[-1] if e["id"].count("_") >= 2 else "")]


def caption(v, top=650, maxl=4):
    lines = v.get("lines", [])[-maxl:]
    n = len(lines); lh = min(64, 240 / max(1, n)); out = []
    for i, l in enumerate(lines):
        t = str(l["t"]); s = min(44, 900 / (0.62 * max(8, len(t))))
        out.append(txt(500, top + i * lh + lh / 2, t, s=s, color="hi" if l.get("box") else "text", mono=True, at=l.get("at")))
        if l.get("box"):
            out.append(box(150, top + i * lh + 4, 700, lh - 8, color="hi", sw=4, at=l.get("at")))
    return out


def chain(parts, y=300, wave="sin", wcol="cyan"):
    """devices left to right with a signal flowing between them; parts: (icon, label, extra-dict)"""
    n = len(parts); xs = [100 + i * 800 / max(1, n - 1) for i in range(n)]; out = []
    for i, (o, lab, kw) in enumerate(parts):
        at = kw.pop("at", i)
        out.append(I(o, xs[i], y, label=lab, ly=kw.pop("ly", 110), at=at, s=kw.pop("s", 0.8), ls=26, **kw))
        if i:
            out.append(flow([(xs[i - 1] + 70, y), (xs[i] - 70, y)], n=2, r=10, speed=5, color=wcol, at=at))
    return out


# ------------------------------------------------------------------ per-topic pictures
def P_555m(e, v):
    return [I("chip", 500, 230, text="555", s=1.2), I("block", 160, 230, text="push", bw=120, bh=70, cs=28, label="trigger", ly=70),
            line((220, 230), (430, 230)), line((570, 230), (760, 230)), I("bulb", 840, 220, on=True, at=1, label="ON for T", ly=90),
            I("bulb", 840, 220, until=0), scope(150, 400, w=700, h=180, wave="pulse", cyc=1, duty=0.45, still=True, title="output: one pulse of width T", at=1)]


def P_bjt(e, v):
    return [I("npn", 500, 300, s=1.6), flow([(150, 300), (390, 300)], n=3, r=8, speed=3, color="gold"), txt(260, 250, "tiny I B", s=34, color="gold"),
            flow([(560, 20), (560, 200)], n=8, r=14, speed=6, color="cyan", at=1), txt(700, 110, "big I C = β I B", s=36, color="cyan", at=1),
            flow([(560, 400), (560, 590)], n=8, r=14, speed=6, color="cyan", at=1)]


def P_ce(e, v):
    return [I("npn", 500, 300, s=1.2), sig((60, 300), (390, 300), cyc=2, amp=25, color="cyan", label="small in"),
            sig((600, 300), (960, 300), cyc=2, amp=120, ph0=0.5, color="green", label="big, flipped out", at=2), I("res", 600, 100, len=140, at=1, label="R C", ly=-40)]


def P_cmrr(e, v):
    return [scope(40, 60, w=280, h=150, wave="sin", cyc=1, noise=0.0, title="input + (hum on top)"), scope(40, 300, w=280, h=150, wave="sin", cyc=1, ph0=0.5, title="input −"),
            sig((330, 135), (440, 135), wave="sin", cyc=6, amp=14, color="red", label="hum on both"),
            I("amp", 540, 255, s=1.2, text="diff"), line((320, 135), (480, 220)), line((320, 375), (480, 290)),
            scope(660, 180, w=300, h=150, wave="sin", cyc=1, scale=1.0, title="out: hum cancelled", at=1)]


def P_mos(e, v):
    return [I("nmos", 500, 300, s=1.6), txt(260, 280, "gate voltage", s=34, color="violet"), I("gauge", 250, 380, value=0.7, s=0.9),
            flow([(548, 40), (548, 180)], n=10, r=14, speed=7, color="cyan", at=1), flow([(548, 420), (548, 580)], n=10, r=14, speed=7, color="cyan", at=1),
            txt(760, 300, "I D ∝ (V GS − V T)²", s=36, color="cyan", at=2)]


def P_fspl(e, v):
    return [I("tower", 100, 300), radio(100, 230, r=900, n=7, speed=4), I("phone", 900, 300, s=0.8),
            sig((170, 470), (880, 470), cyc=6, amp=90, decay=3.2, color="violet", label="power spreads out → weaker with distance", ls=28, at=1)]


def P_pcm(e, v):
    return [I("mic", 90, 160, s=0.8), scope(170, 80, w=330, h=160, wave="voice", cyc=2, samples=12, still=True, title="sample f s times / s"),
            I("adc", 620, 160, text="n bits each", at=1), flow([(700, 160), (960, 160)], labels=["1011", "0110"], n=2, speed=4, line=False, at=1),
            I("clock", 500, 420, at=2, label="× channels", ly=80)]


def P_qsnr(e, v):
    return [scope(150, 60, w=700, h=220, wave="sin", cyc=1, still=True, title="smooth signal"),
            scope(150, 330, w=700, h=220, wave="sin", cyc=1, still=True, title="n bits → staircase; each bit halves the error", color="#ffc857", at=1)]


def P_noise(e, v):
    return [I("res", 500, 160, len=420, hot=True), noise(300, 110, 400, 100, n=40, color="red"), txt(500, 60, "electrons jiggle with heat", s=36, color="red"),
            scope(150, 300, w=700, h=200, wave="noise", cyc=1, title="noise power grows with bandwidth B", at=1)]


def P_fb(e, v):
    return [I("adder", 200, 250), sig((30, 250), (160, 250), wave="sin", cyc=1, amp=20, axis=False), I("amp", 470, 250, text="G"), line((240, 250), (400, 250)),
            line((535, 250), (900, 250)), line((800, 250), (800, 470), (200, 470), (200, 290), at=1), I("block", 500, 470, text="H", bw=120, bh=80, at=1, label="feedback", ly=70),
            flow([(800, 250), (800, 470), (200, 470), (200, 290)], n=4, r=10, speed=6, color="violet", line=False, at=1), txt(120, 330, "−", s=60, color="red", at=1)]


def P_cruise(e, v):
    return [I("car", 500, 210, s=1.3), I("gauge", 160, 200, value=0.65, label="actual speed", ly=60), I("gauge", 840, 200, value=0.75, label="set 80", ly=60, at=0),
            flow([(160, 320), (160, 450), (840, 450), (840, 320)], n=5, r=10, speed=6, color="violet", at=1), txt(500, 500, "error → throttle → speed → sensor → error", s=30, color="violet", at=2)]


def P_drone(e, v):
    return [I("drone", 500, 200, s=2, bob=12), txt(500, 360, "tilt detected 1000× / s", s=34, color="red", at=0),
            flow([(300, 420), (700, 420)], labels=["P", "I", "D"], n=3, speed=4, line=False, at=1), txt(500, 520, "→ motor speeds corrected", s=34, color="green", at=2)]


def P_poles(e, v):
    ps = v.get("lines", [{"t": ""}])[0]["t"]
    nums_ = [float(x) for x in re.findall(r"[-−]?\d+(?:\.\d+)?", ps.replace("−", "-"))]
    re_ = nums_[0] if nums_ else -1; im = abs(nums_[1]) if len(nums_) > 1 and "j" in ps else 0
    env = -2.5 if re_ < 0 else (2 if re_ > 0 else 0); cyc = 3 if im else 0.25
    cx, cy = 260, 300
    marks = [txt(cx + re_ * 40, cy - im * 40, "✕", s=50, color="red"), txt(cx + re_ * 40, cy + im * 40, "✕", s=50, color="red")] if im else [txt(cx + re_ * 40, cy, "✕", s=50, color="red")] + ([txt(cx + nums_[1] * 40, cy, "✕", s=50, color="red")] if len(nums_) > 1 else [])
    return [box(cx - 220, cy - 220, 220, 440, fill="#e8f7ee", color="green", op=0.8), box(cx, cy - 220, 220, 440, fill="#fdecec", color="red", op=0.8),
            line((cx - 220, cy), (cx + 220, cy)), line((cx, cy - 220), (cx, cy + 220)), txt(cx - 110, cy - 190, "decays", s=26, color="green"), txt(cx + 110, cy - 190, "grows", s=26, color="red"),
            *marks, scope(530, 200, w=430, h=200, wave="sin" if im else "flat", dc=0 if im else 0.6, cyc=cyc, env=env, still=True, title="response", at=1)]


def P_bin(e, v):
    b = e["id"].split("_")[-1]; n = len(b); w = min(110, 900 / n)
    return [I("bit", 500 - (n - 1) * w / 2 + i * w, 200, v=c, w=2 ** (n - 1 - i), s=min(1.2, w / 90)) for i, c in enumerate(b)] + \
           [I("bulb", 500 - (n - 1) * w / 2 + i * w, 400, on=c == "1", s=min(0.7, w / 160), at=1) for i, c in enumerate(b)]


def P_bits_row(bits, y=220, at=None, hl=None):
    n = len(bits); w = min(110, 900 / n)
    return [I("bit", 500 - (n - 1) * w / 2 + i * w, y, v=c, s=min(1.1, w / 90), at=at, hl=hl) for i, c in enumerate(bits)]


def P_2s(e, v):
    L = [l["t"] for l in v["lines"]]
    a = re.findall(r"[01]{8}", L[0]); b = re.findall(r"[01]{8}", L[-1])
    inv = "".join("1" if c == "0" else "0" for c in a[0]) if a else ""
    out = (P_bits_row(a[0], 120) if a else [])
    if inv:
        out += P_bits_row(inv, 280, at=2) + [txt(500, 370, "flip every bit, then + 1", s=34, color="violet", at=2)]
    if b:
        out += P_bits_row(b[0], 470, at=3, hl=3)
    return out


def P_bool(e, v):
    return [I("bulb", 820, 260, on=True, at=2, label="output", ly=90), I("bulb", 820, 260, until=1),
            I("block", 180, 160, text="A", bw=110, bh=80), I("block", 180, 360, text="B", bw=110, bh=80),
            I("gate", 470, 260, gt="OR", s=1.3), line((235, 160), (400, 230)), line((235, 360), (400, 290)), line((550, 260), (760, 260)),
            txt(500, 520, "try every case of the inputs", s=34, color="violet", at=1)]


def P_flash(e, v):
    n = 7
    return [I("res", 200, 80 + k * 70, len=90, s=0.8) for k in range(n)] + [I("gate", 520, 80 + k * 70, gt="AND", s=0.5, at=1) for k in range(n)] + \
           [line((245, 80 + k * 70), (480, 80 + k * 70), at=1) for k in range(n)] + [sig((20, 560), (480, 560), cyc=1, wave="tri", amp=30, label="input"),
            txt(780, 300, "one comparator per threshold", s=30, color="violet", at=2)]


def P_ffcount(e, v):
    n = int(nums(e)[0]) if nums(e) else 8
    return [I("clock", 140, 200), sub({"kind": "counter", "states": list(range(min(n, 16))), "bits": max(1, math.ceil(math.log2(max(2, n)))), "run_at": 0}, 260, 20, 700, 600)]


def P_hamm(e, v):
    return P_bits_row("1011001", 200) + [I("bit", 500 - 3 * 110 + k * 110, 200, v="P", hl=1, at=1, s=1.0) for k in (0, 1, 3)] + \
           [txt(500, 380, "parity bits sit at 1, 2, 4, 8 …", s=34, color="violet", at=1), txt(500, 460, "together they point to the flipped bit", s=34, color="green", at=2)]


def P_nfunc(e, v):
    n = int(nums(e)[0]) if nums(e) else 2; rows = 2 ** n
    return [I("bit", 200, 60 + k * min(70, 480 / rows), v=format(k, f"0{n}b"), s=min(0.7, 3.5 / rows + 0.2)) for k in range(min(rows, 8))] + \
           [I("bit", 600, 60 + k * min(70, 480 / rows), v="?", s=min(0.7, 3.5 / rows + 0.2), at=1, hl=2) for k in range(min(rows, 8))] + [txt(800, 300, "each ? : 0 or 1", s=34, color="violet", at=2)]


def P_rca(e, v):
    n = 4
    return [I("block", 140 + k * 240, 250, text=f"FA{k}", bw=150, bh=110, at=0) for k in range(n)] + \
           [flow([(210, 300), (920, 300)], n=1, r=16, speed=3, color="red", at=1), txt(500, 420, "the carry ripples through every stage", s=34, color="red", at=1)]


def P_7seg(e, v):
    return [I("block", 180, 250, text="0101", cs=36, label="key = 5", ly=80), I("chip", 480, 250, text="decoder", cs=22, at=1), I("seg7", 800, 250, segs="acdfg", at=2),
            line((265, 250), (420, 250), at=1), line((540, 250), (720, 250), at=2)]


def P_traffic(e, v):
    return [I("traffic", 300, 280, light="r"), I("traffic", 500, 280, light="g", at=1), I("traffic", 700, 280, light="y", at=2),
            arrow((360, 280), (440, 280), at=1), arrow((560, 280), (640, 280), at=2)]


def P_xorpar(e, v):
    b = e["id"].split("_")[-1]; n = int(b) if b.isdigit() else 5
    return P_bits_row("1" * n, 160) + [I("gate", 500, 380, gt="XOR", s=1.3, at=1), line((500, 220), (500, 330), at=1), I("bulb", 820, 380, on=n % 2 == 1, at=2, label="parity bit", ly=90), line((580, 380), (760, 380), at=2)]


def P_coul(e, v):
    n = nums(e); q1, q2 = (n + [1, 1])[:2]; same = (q1 > 0) == (q2 > 0)
    return [I("charge", 320, 280, neg=q1 < 0), I("charge", 680, 280, neg=q2 < 0), line((320, 400), (680, 400), dash=True), txt(500, 440, "r", s=40, color="dim"),
            arrow((240, 280), (120, 280), color="red", at=1) if same else arrow((380, 280), (460, 280), color="green", at=1),
            arrow((760, 280), (880, 280), color="red", at=1) if same else arrow((620, 280), (540, 280), color="green", at=1),
            txt(500, 140, "like charges repel" if same else "opposites attract", s=40, color="red" if same else "green", at=1)]


def P_dipole(e, v):
    return [I("dipole", 500, 300, len=420, s=1.0), radio(500, 300, r=480, n=5, speed=4), radio(500, 300, r=480, n=5, speed=4, dir=180),
            arrow((620, 80), (620, 520), at=1, color="hi", label="λ / 2"), arrow((620, 520), (620, 80), at=1, color="hi")]


def P_cap(e, v):
    return [line((340, 120), (340, 480)), line((660, 120), (660, 480)), *[txt(310, 140 + k * 60, "+", s=40, color="red", at=1) for k in range(6)],
            *[txt(690, 140 + k * 60, "−", s=40, color="cyan", at=1) for k in range(6)], arrow((360, 540), (640, 540), label="gap d", color="dim"),
            *[arrow((360, 150 + k * 80), (640, 150 + k * 80), color="violet", w=3, at=1) for k in range(5)], txt(500, 70, "bigger plates, smaller gap → more C", s=34, color="violet", at=2)]


def P_radar(e, v):
    return [I("dish", 120, 330, s=1.3), I("plane", 830, 200, s=0.9),
            flow([(180, 320), (760, 220)], n=3, r=12, speed=10, color="violet", labels=["→"]), flow([(760, 240), (180, 340)], n=3, r=12, speed=10, color="red", at=1, labels=["←"]),
            txt(500, 480, "out and back: divide by 2", s=36, color="hi", at=1)]


def P_vswr(e, v):
    return [I("tower", 80, 300, s=0.7), I("cable", 140, 300, len=640), I("res", 870, 300, len=140, label="load", ly=-50),
            sig((150, 200), (780, 200), cyc=3, amp=50, color="cyan", label="sent"), sig((780, 420), (150, 420), cyc=3, amp=20, color="red", label="reflected back", at=1),
            sig((150, 540), (780, 540), wave="sin", rect="full", cyc=1.5, amp=40, color="violet", still=True, label="standing wave on the line", at=2)]


def P_eta(e, v):
    return [box(500, 120, 450, 360, fill="#e3f2fd", color="cyan"), txt(725, 90, "dielectric", s=32, color="cyan"),
            sig((50, 300), (500, 300), cyc=2, amp=70, color="violet"), sig((500, 300), (950, 300), cyc=2 * 3, amp=70, color="violet", at=1),
            txt(270, 450, "air: c", s=32, color="dim"), txt(725, 520, "slower: c / √εr", s=32, color="hi", at=1)]


def P_mchips(e, v):
    n = nums(e); a = int(n[0] / n[2]) if len(n) >= 4 else 2; b = int(n[3] / n[1] * 0 + n[1] / n[3]) if len(n) >= 4 else 2
    a = max(1, min(8, int(round(n[0] / n[2])))) if len(n) >= 4 else 2; b = max(1, min(8, int(round(n[1] / n[3])))) if len(n) >= 4 else 2
    return [I("chip", 500 - (b - 1) * 70 + j * 140, 80 + i * min(130, 480 / a), s=0.7, text="", at=1 if j == 0 else 2) for i in range(a) for j in range(b)]


def P_ddr(e, v):
    return [I("chip", 150, 280, text="CPU"), I("chip", 850, 280, text="DRAM"), *[line((220, 200 + k * 20), (780, 200 + k * 20), color="gold", w=3) for k in range(8)],
            flow([(220, 280), (780, 280)], n=6, labels=["8B"], speed=8, line=False, at=1), scope(250, 430, w=500, h=120, wave="square", cyc=4, still=True, title="data on BOTH clock edges", at=1)]


def P_refresh(e, v):
    return [sub({"kind": "mem", "cell": "dram"}, 100, 0, 800, 600)]


def P_morg(e, v):
    return [*[box(250, 60 + k * 60, 500, 50, fill="#e3f2fd", color="cyan") for k in range(7)], txt(150, 260, "address lines pick a row", s=26, color="violet", at=1),
            arrow((180, 300), (240, 300), color="violet", at=1), box(250, 240, 500, 50, color="hi", sw=6, at=1), txt(500, 520, "data lines = width of a row", s=30, color="green", at=2)]


def P_ptab(e, v):
    return [I("chip", 140, 250, text="CPU"), box(360, 60, 280, 480, fill="#f3f7fb", color="cyan"), *[box(380, 80 + k * 55, 240, 45, fill="#e3f2fd", color="cyan") for k in range(8)],
            txt(500, 40, "page table: 1 entry per page", s=28, color="cyan"), flow([(210, 250), (380, 245), (640, 245), (860, 245)], n=2, speed=6, color="violet", at=1), I("chip", 880, 250, text="RAM", at=1)]


def P_hier(e, v):
    return [box(420, 60, 160, 70, fill="#0a9b55"), box(360, 150, 280, 80, fill="#0077b6"), box(280, 250, 440, 90, fill="#6a3fd6", at=1), box(180, 360, 640, 100, fill="#d62828", at=2),
            txt(500, 95, "registers", s=26, color="#fff"), txt(500, 190, "cache", s=28, color="#fff"), txt(500, 295, "DRAM", s=30, color="#fff", at=1), txt(500, 410, "SSD", s=30, color="#fff", at=2),
            txt(500, 520, "faster & smaller at the top", s=32, color="hi")]


def P_ssd(e, v):
    return [box(300, 80, 400, 60, fill="#cfe3f7", color="cyan"), txt(500, 110, "control gate", s=28), box(300, 180, 400, 60, fill="#fff3e0", color="gold", at=1), txt(500, 210, "floating gate", s=28, at=1),
            *[I("charge", 380 + k * 60, 210, neg=True, r=14, at=1) for k in range(5)], box(260, 300, 480, 60, fill="#e8f5e9", color="green", at=2), txt(500, 330, "channel", s=28, at=2),
            txt(500, 460, "trapped electrons = the bit, kept for years", s=30, color="violet", at=1)]


def P_8051(e, v):
    return [I("clock", 200, 250, s=1.4, label="crystal", ly=100), I("chip", 500, 250, text="÷12"), sub({"kind": "counter", "states": [0, 1, 2, 3, 4, 5, 6, 7], "bits": 3, "run_at": 0}, 600, 50, 380, 400, at=1)]


def P_adc(e, v):
    return [scope(150, 80, w=700, h=420, wave="tri", cyc=0.5, still=True, title="each step = V ref / 2ⁿ", color="#93a0b8"),
            scope(150, 80, w=700, h=420, wave="tri", cyc=0.5, samples=16, still=True, trace=False, bg=False, at=1)]


def P_addr(e, v):
    n = nums(e); k = int(n[0]) if n else 16
    return [I("chip", 160, 280, text="CPU"), *[line((225, 140 + j * 22), (640, 140 + j * 22), color="violet", w=3) for j in range(min(k, 14))],
            txt(430, 110, f"{k} address lines", s=30, color="violet"), box(660, 80, 260, 420, fill="#e3f2fd", color="cyan"), *[box(680, 100 + j * 48, 220, 38, fill="#fff", color="cyan", at=1) for j in range(8)],
            txt(790, 540, "each pattern picks one byte", s=26, color="green", at=2)]


def P_amdahl(e, v):
    return [box(100, 120, 800, 90, fill="#eceff1", color="dim"), box(100, 120, 200, 90, fill="#ffcdd2", color="red", at=1), txt(200, 165, "serial", s=28, color="red", at=1),
            txt(600, 165, "parallel part", s=28), *[box(320 + k * 0, 300 + k * 50, 120, 40, fill="#c8e6c9", color="green", at=1) for k in range(4)],
            box(100, 300, 200, 40, fill="#ffcdd2", color="red", at=1), txt(500, 520, "more cores can't shrink the red part", s=32, color="hi", at=2)]


def P_amat(e, v):
    return [I("chip", 130, 250, text="CPU"), I("chip", 480, 250, text="cache"), I("chip", 850, 250, text="RAM"),
            flow([(200, 230), (410, 230)], n=4, color="green", speed=8, labels=["hit"]), flow([(550, 270), (780, 270)], n=2, color="red", speed=3, labels=["miss"], at=1),
            txt(500, 450, "AMAT = hit time + miss rate × penalty", s=32, color="hi", at=2)]


def P_cpi(e, v):
    return [I("clock", 160, 250, s=1.3), I("chip", 500, 250, text="CPU"), flow([(580, 250), (950, 250)], labels=["ins"], n=3, speed=5, line=False),
            txt(500, 450, "time = instructions × cycles each ÷ clock", s=30, color="hi", at=1)]


def P_stack(e, v):
    return [I("stack", 500, 300, items=["A", "B", "C"]), I("stack", 500, 300, items=["A", "B", "C", "D"], at=1), arrow((700, 80), (620, 120), label="PUSH", at=1, color="green"),
            arrow((620, 160), (700, 200), label="POP", at=2, color="red")]


def P_capE(e, v):
    return [I("battery", 160, 300, level=1), I("cap", 520, 300, q=0, s=1.6, until=0), I("cap", 520, 300, q=1, s=1.6, at=1),
            flow([(210, 300), (370, 300)], n=4, r=10, color="gold", speed=6), txt(520, 520, "energy stored in the field between plates", s=30, color="violet", at=1)]


def P_npar(e, v):
    return [line((150, 80), (150, 520)), line((850, 80), (850, 520)), *[I("res", 500, 100 + k * 95, len=700, s=1, at=0) for k in range(5)],
            *[flow([(150, 100 + k * 95), (850, 100 + k * 95)], n=3, r=9, speed=6, color="gold", line=False, at=1) for k in range(5)],
            txt(500, 570, "n paths → current splits n ways", s=30, color="hi", at=1)]


def P_power_r(e, v):
    return [I("battery", 150, 300), line((150, 200), (150, 120), (850, 120), (850, 480), (150, 480), (150, 400)), I("res", 850, 300, len=200, hot=True, at=1),
            flow([(150, 120), (850, 120), (850, 480), (150, 480)], n=8, r=10, speed=6, color="gold", line=False), I("heat", 930, 300, at=1)]


def P_ext(e, v):
    return [box(150, 380, 700, 120, fill="#fff", color="dim"), I("plug", 300, 330), I("plug", 500, 330, at=1), I("heat", 700, 300, at=2),
            txt(500, 180, "heater 8.7 A + iron 4.3 A", s=34, at=1), txt(500, 560, "13 A through a 6 A board → it burns", s=32, color="red", at=2)]


def P_wheat(e, v):
    return [sub({"kind": "circuit", "els": [{"t": "R", "a": [2, 1], "b": [5, 1], "label": "2Ω"}, {"t": "R", "a": [5, 1], "b": [8, 1], "label": "4Ω"}, {"t": "R", "a": [2, 5], "b": [5, 5], "label": "3Ω"},
             {"t": "R", "a": [5, 5], "b": [8, 5], "label": "6Ω"}, {"t": "W", "a": [2, 1], "b": [2, 5]}, {"t": "W", "a": [8, 1], "b": [8, 5]}, {"t": "W", "a": [5, 1], "b": [5, 2.2]}, {"t": "LAMP", "a": [5, 2.2], "b": [5, 3.8], "label": "G", "hl": 3}, {"t": "W", "a": [5, 3.8], "b": [5, 5]}]},
                0, 0, 1000, 620)]


def P_batt(e, v):
    return [I("battery", 250, 280, level=1, s=1.5, until=0), I("battery", 250, 280, level=0.25, s=1.5, at=1), I("bulb", 700, 260, on=True, s=1.3),
            flow([(330, 280), (620, 280)], n=4, r=10, color="gold", speed=6), txt(500, 520, "time = stored energy ÷ power drawn", s=32, color="hi", at=1)]


def P_boost(e, v):
    return [I("battery", 120, 300, label="V in", ly=110), I("res", 330, 220, len=160, label="L", ly=-40), I("nmos", 470, 380, s=0.8, label="switch", ly=110),
            scope(560, 100, w=380, h=160, wave="square", cyc=4, duty=0.5, still=True, title="switch ON for D of each cycle", at=1),
            txt(700, 380, "inductor kicks the voltage up", s=28, color="violet", at=2)]


def P_kwh(e, v):
    return [I("plug", 140, 260), I("fan", 420, 250, s=1.1), I("meter", 760, 260, s=1.3), flow([(190, 200), (680, 200)], n=5, r=8, color="gold", speed=5),
            txt(500, 500, "1 unit = 1 kW for 1 hour", s=34, color="hi", at=1)]


def P_slip(e, v):
    return [I("magnet", 500, 120, s=1.2), txt(500, 60, "field spins at N s", s=30, color="violet"), I("motor", 500, 380, spin=5, s=1.3, at=0),
            txt(500, 540, "rotor always a little slower: slip", s=32, color="hi", at=2)]


def P_mpow(e, v):
    return [I("motor", 300, 300, spin=10, s=1.6), arrow((420, 200), (520, 120), label="torque T", color="red"), txt(650, 300, "speed N rpm", s=34, color="cyan", at=1),
            txt(650, 420, "power = torque × speed", s=34, color="hi", at=1)]


def P_ns(e, v):
    return [I("motor", 500, 300, spin=12, s=2), txt(500, 80, "more poles → slower spinning field", s=34, color="violet", at=1)]


def P_3ph(e, v):
    return [scope(100, 80, w=800, h=300, wave="sin", cyc=2, still=True, title="three phases, 120° apart"), scope(100, 80, w=800, h=300, wave="sin", cyc=2, ph0=1 / 3, color="#ffc857", still=True, bg=False),
            scope(100, 80, w=800, h=300, wave="sin", cyc=2, ph0=2 / 3, color="#ff5d5d", still=True, bg=False), txt(500, 470, "line voltage = √3 × phase voltage", s=34, color="hi", at=1)]


def P_pf(e, v):
    return [I("glass", 300, 300, real=0.7, s=1.7), txt(650, 200, "beer = real power (W)", s=32, color="gold"), txt(650, 300, "foam = reactive", s=32, color="dim", at=1),
            txt(650, 400, "whole glass = apparent (VA)", s=32, color="hi", at=1)]


def P_dft(e, v):
    return [scope(100, 60, w=800, h=200, wave="voice", cyc=4, title="N samples of sound"), *[box(130 + k * 46, 520 - h, 30, h, fill="#0077b6", at=1) for k, h in enumerate([40, 90, 160, 220, 120, 60, 140, 80, 50, 30, 70, 40, 20, 30, 20, 10])],
            line((120, 520), (880, 520), at=1), arrow((130, 560), (176, 560), label="Δf", color="hi", at=2)]


def P_fvt(e, v):
    return [scope(100, 80, w=800, h=380, wave="flat", dc=0.6, env=0, still=True, title="the output settles to a final value", color="#93a0b8"),
            txt(500, 520, "set s → 0: the long-time behaviour", s=32, color="hi", at=1)]


def P_sift(e, v):
    return [scope(100, 80, w=800, h=380, wave="voice", cyc=1, still=True, title="f(t)"), line((500, 460), (500, 120), color="red", w=8, at=1),
            txt(500, 520, "the impulse picks out one value", s=32, color="red", at=1)]


def P_conv(e, v):
    return [*[box(100 + k * 70, 150, 60, 60, fill="#0077b6") for k in range(10)], flow([(100, 300), (900, 300)], n=1, r=0, speed=4, line=False),
            *[box(100 + k * 70, 270, 60, 60, fill="#ffc857", at=1) for k in range(4)], txt(500, 450, "slide h along x: overlaps from first touch to last", s=28, color="hi", at=1)]


def P_prop(e, v):
    return [I("block", 500, 250, text="system", bw=220, bh=140), sig((60, 250), (380, 250), cyc=2, amp=50, color="cyan", label="x"), sig((620, 250), (950, 250), cyc=2, amp=50, color="green", label="y"),
            txt(500, 450, "test: scale & add inputs? shift in time?", s=30, color="violet", at=1)]


def P_zstab(e, v):
    n = nums(e); p = n[0] if n else 0.5
    return [box(150, 50, 500, 500, r=250, color="green", sw=6), line((100, 300), (700, 300)), line((400, 0), (400, 600)),
            txt(400 + 250 * max(-1.4, min(1.4, p)), 300, "✕", s=56, color="red" if abs(p) >= 1 else "green"), txt(400, 30, "unit circle", s=26, color="green"),
            scope(700, 200, w=280, h=200, wave="pulse", cyc=6, duty=0.15, env=(2 if abs(p) > 1 else -2 if abs(p) < 1 else 0), still=True, title="impulse response", at=1)]


def P_jpeg(e, v):
    return chain([("block", "8×8 blocks", {"text": "▦"}), ("block", "DCT", {"text": "∿"}), ("block", "quantize", {"text": "✂"}), ("chip", "small file", {"text": ".jpg"})])


def P_shazam(e, v):
    return [I("mic", 120, 200), scope(220, 120, w=300, h=160, wave="voice", cyc=4, title="3 s of song"), sub({"kind": "qam", "m": 16, "pick": 6, "pick_at": 0}, 560, 40, 380, 320, at=1),
            txt(750, 400, "peaks = fingerprint", s=28, color="violet", at=1), txt(500, 520, "match in a database", s=32, color="green", at=2)]


def P_cmos(e, v):
    return [I("nmos", 500, 120, s=0.9, color="red"), I("nmos", 500, 420, s=0.9), txt(700, 120, "PMOS pull-up", s=30, color="red"), txt(700, 420, "NMOS pull-down", s=30, color="cyan", at=1),
            line((530, 190), (530, 350)), line((530, 270), (800, 270), at=1), txt(860, 270, "out", s=30, at=1)]


def P_yield(e, v):
    return [I("wafer", 350, 300, n=8, bad=[10, 21, 27, 36, 44, 53], at=0, s=1.5), txt(780, 220, "red = a defect killed it", s=30, color="red", at=1),
            txt(780, 330, "bigger die → more likely hit", s=30, color="hi", at=2)]


def P_pdyn(e, v):
    return [I("gate", 300, 280, gt="NOT", s=1.4), sig((60, 280), (240, 280), wave="square", cyc=3, amp=50, color="cyan"), I("cap", 650, 280, q=0.6, s=1.2),
            flow([(360, 280), (560, 280)], n=4, r=10, speed=8, color="gold", at=1), txt(500, 500, "every switch charges C: energy C V² each time", s=28, color="hi", at=1)]


def P_hold(e, v):
    return [I("block", 200, 250, text="FF1", bw=140, bh=120), I("block", 800, 250, text="FF2", bw=140, bh=120), flow([(270, 250), (730, 250)], n=1, r=16, speed=12, color="red", at=1),
            scope(150, 420, w=700, h=150, wave="square", cyc=2, still=True, title="same clock edge"), txt(500, 120, "new data races in before FF2 finished holding", s=28, color="red", at=2)]


def P_moore(e, v):
    return [I("chip", 200, 300, s=0.6), I("chip", 400, 300, s=0.9, at=1), I("chip", 650, 300, s=1.3, at=2), txt(500, 520, "transistors double every 2 years", s=32, color="hi")]


def P_slack(e, v):
    its = v["items"]; tot = max(i["v"] for i in its); x = 120; out = [line((120, 450), (900, 450)), I("clock", 120, 520, s=0.6)]
    for i in its[:-1]:
        w = 780 * i["v"] / tot; out += [box(x, 300, w, 90, fill={"clk→Q": "#0077b6", "logic": "#6a3fd6", "setup": "#ffc857"}.get(i["label"], "#0077b6"), at=i.get("at")), txt(x + w / 2, 270, i["label"], s=24, at=i.get("at"))]; x += w
    return out + [box(120, 160, 780, 60, color="green", sw=5, at=2), txt(510, 190, "clock period", s=28, color="green", at=2)]


def P_fab(e, v):
    return chain([("wafer", "wafer", {"n": 6}), ("bulb", "EUV light", {"on": True}), ("block", "etch", {"text": "⇣"}), ("chip", "chip", {"text": ""})])


def P_latch(e, v):
    return [I("npn", 380, 280), I("npn", 620, 280, flip=True, color="red"), flow([(380, 120), (620, 440), (380, 120)], n=6, r=10, speed=8, color="red", at=1),
            txt(500, 520, "two parasitic transistors feed each other: short!", s=28, color="red", at=2)]


def P_finfet(e, v):
    return [box(150, 300, 200, 60, fill="#90caf9"), box(150, 250, 200, 50, fill="#ffcc80"), txt(250, 420, "planar", s=28),
            box(440, 200, 60, 160, fill="#90caf9", at=1), box(420, 180, 100, 30, fill="#ffcc80", at=1), box(420, 180, 20, 180, fill="#ffcc80", at=1), box(500, 180, 20, 180, fill="#ffcc80", at=1), txt(470, 420, "FinFET", s=28, at=1),
            box(700, 220, 120, 30, fill="#90caf9", at=2), box(700, 290, 120, 30, fill="#90caf9", at=2), box(680, 200, 160, 140, color="gold", sw=8, at=2), txt(760, 420, "GAA", s=28, at=2)]


def P_pmos(e, v):
    return [box(100, 150, 800, 70, fill="#f3f7fb"), flow([(110, 185), (890, 185)], n=8, r=12, speed=9, color="cyan", line=False), txt(500, 120, "electrons: fast", s=30, color="cyan"),
            box(100, 350, 800, 70, fill="#f3f7fb", at=1), flow([(110, 385), (890, 385)], n=8, r=12, speed=3, color="red", line=False, at=1), txt(500, 320, "holes: ~3× slower → make PMOS wider", s=30, color="red", at=1)]


def P_mic(e, v):
    return chain([("mic", "≈10 mV", {}), ("amp", "pre-amp", {"text": "×100"}), ("amp", "power amp", {}), ("speaker", "watts", {"on": True})], y=260) + \
           [sig((100, 470), (360, 470), cyc=2, amp=10, color="cyan", at=0), sig((380, 470), (900, 470), cyc=2, amp=70, color="green", at=1)]


def P_charger(e, v):
    return chain([("plug", "230 V AC", {}), ("block", "rectify", {"text": "≈"}), ("nmos", "100 kHz", {}), ("block", "transformer", {"text": "⧖"}), ("phone", "5 V", {})], y=260) + \
           [scope(60, 420, w=260, h=140, wave="sin", cyc=2, title="AC"), scope(370, 420, w=260, h=140, wave="square", cyc=8, title="chopped", at=2), scope(680, 420, w=260, h=140, wave="flat", dc=0.6, title="steady DC", at=3)]


def P_solar(e, v):
    return [box(200, 250, 600, 220, fill="#bbdefb", color="cyan"), line((200, 360), (800, 360), color="violet"), txt(500, 230, "PN junction", s=28),
            flow([(500, 0), (500, 330)], n=3, r=12, color="gold", speed=8, labels=["γ"]), I("charge", 450, 330, neg=True, r=20, at=1), I("charge", 550, 390, r=20, at=1),
            I("bulb", 900, 360, on=True, at=3), flow([(800, 300), (900, 300)], n=2, r=8, color="gold", at=3)]


def P_fet(e, v):
    return [I("npn", 280, 280), flow([(80, 280), (210, 280)], n=4, r=10, speed=5, color="red", at=1), txt(280, 420, "BJT: needs base current", s=26, color="red", at=1),
            I("nmos", 720, 280), txt(720, 420, "MOSFET: ≈ 0 gate current", s=26, color="green", at=2)]


def P_7805(e, v):
    return [I("battery", 150, 280, label="12 V"), I("chip", 500, 280, text="7805"), I("phone", 850, 280, label="5 V", at=1), line((200, 280), (440, 280)), line((560, 280), (800, 280), at=1),
            I("heat", 500, 150, at=2), txt(500, 480, "extra 7 V × 1 A burns as heat", s=32, color="red", at=2)]


def P_coax(e, v):
    return [box(150, 180, 700, 240, r=120, fill="#eceff1", color="dim"), box(150, 250, 700, 100, r=50, fill="#fff3e0", color="gold"), line((150, 300), (850, 300), color="gold", w=10),
            txt(500, 140, "50 Ω: between best power and lowest loss", s=30, color="hi", at=1)]


def P_faraday(e, v):
    return [radio(80, 300, r=500, n=5, speed=4), box(500, 150, 300, 300, color="dim", sw=6, dash=True), I("phone", 650, 300, s=0.8),
            *[I("charge", 500, 180 + k * 60, neg=True, r=12, at=1) for k in range(5)], txt(650, 500, "no field inside", s=30, color="green", at=2)]


def P_train(e, v):
    return [line((60, 90), (940, 90), color="gold", w=6), I("train", 500, 330, s=1.6), line((450, 90), (450, 280), color="dim"),
            chain([("block", "25 kV", {"text": "AC"}), ("block", "rectifier", {"text": "DC", "at": 1}), ("block", "inverter", {"text": "VFD", "at": 2}), ("motor", "motor", {"at": 2})], y=520)]


def P_ups(e, v):
    return chain([("battery", "12 V", {}), ("nmos", "H-bridge", {}), ("block", "×19", {"text": "230 V"}), ("fan", "fan", {})], y=240) + \
           [scope(60, 420, w=380, h=150, wave="flat", dc=0.6, title="battery DC"), scope(560, 420, w=380, h=150, wave="sin", cyc=2, title="50 Hz AC out", at=1)]


def P_mcb(e, v):
    return [box(380, 80, 240, 440, fill="#fff", color="dim"), I("res", 500, 200, len=180, hot=True, at=0, label="bimetal bends", ly=-50), I("magnet", 500, 360, at=1, s=0.8),
            txt(500, 460, "coil yanks it open", s=26, color="violet", at=1), arrow((640, 300), (780, 300), label="trip!", color="red", at=2)]


def P_dma(e, v):
    return [I("chip", 160, 150, text="CPU"), I("chip", 500, 420, text="DMA"), I("chip", 160, 420, text="RAM"), I("chip", 840, 420, text="disk"),
            flow([(220, 420), (780, 420)], labels=["data"], n=3, speed=6, line=False, at=1), txt(600, 150, "CPU free for other work", s=30, color="green", at=1)]


def P_int(e, v):
    return [I("block", 160, 200, text="key", bw=120, bh=80), I("chip", 500, 200, text="CPU"), arrow((220, 200), (430, 200), label="IRQ!", color="red", at=1),
            I("stack", 820, 330, items=["PC"], at=2, s=0.7), txt(500, 480, "save, run handler, return", s=30, color="hi", at=2)]


def P_wash(e, v):
    return chain([("block", "sensors", {"text": "💧"}), ("chip", "MCU", {"text": "MCU"}), ("motor", "drum", {})], y=280)


def P_imp(e, v):
    n = nums(e); r, x = (n + [3, 4])[:2]; k = 380 / max(r, x)
    return [line((200, 520), (200 + r * k, 520), color="cyan", w=10), txt(200 + r * k / 2, 565, "R", s=36, color="cyan"),
            line((200 + r * k, 520), (200 + r * k, 520 - x * k), color="red", w=10, at=0), txt(240 + r * k, 520 - x * k / 2, "X L", s=36, color="red"),
            line((200, 520), (200 + r * k, 520 - x * k), color="hi", w=12, at=1), txt(150 + r * k / 2, 470 - x * k / 2, "|Z|", s=40, color="hi", at=1),
            txt(260, 490, "θ", s=36, color="violet", at=1)]


def P_univ(e, v):
    return []  # keep table


PICS = {
    "555 monostable": P_555m, "BJT DC bias": P_bjt, "CE amplifier gain": P_ce, "CMRR": P_cmrr, "MOSFET drain current": P_mos,
    "Free-space path loss": P_fspl, "PCM bit rate": P_pcm, "Quantization SNR": P_qsnr, "Thermal noise floor": P_noise,
    "Negative feedback gain": P_fb, "Cruise control": P_cruise, "Drone PID": P_drone, "Stability from poles": P_poles,
    "Binary to decimal": P_bin, "Two's complement": P_2s, "Boolean algebra": P_bool, "Flash ADC": P_flash, "Flip-flops for a counter": P_ffcount,
    "Hamming code": P_hamm, "Number of Boolean functions": P_nfunc, "Ripple-carry adder delay": P_rca, "Seven-segment display": P_7seg,
    "Traffic light FSM": P_traffic, "XOR parity": P_xorpar,
    "Coulomb's law": P_coul, "Half-wave dipole": P_dipole, "Parallel-plate capacitor": P_cap, "Radar range": P_radar, "Reflection and VSWR": P_vswr,
    "Wave in a dielectric": P_eta, "Coaxial cable": P_coax, "Faraday cage": P_faraday,
    "Building memory from chips": P_mchips, "DDR bandwidth": P_ddr, "DRAM refresh": P_refresh, "Memory organisation": P_morg, "Page table size": P_ptab,
    "Memory hierarchy": P_hier, "SSD flash": P_ssd,
    "8051 timer delay": P_8051, "ADC resolution": P_adc, "Address lines": P_addr, "Amdahl's law": P_amdahl, "Average memory access time": P_amat,
    "CPU execution time": P_cpi, "Stack pointer": P_stack, "DMA": P_dma, "Interrupts": P_int, "Microcontroller in a washing machine": P_wash,
    "Energy in a capacitor": P_capE, "Impedance": P_imp, "Identical resistors": P_npar, "Power in a resistor": P_power_r, "Overloaded extension board": P_ext, "Wheatstone bridge": P_wheat,
    "Battery backup time": P_batt, "Boost converter": P_boost, "Electricity units": P_kwh, "Induction motor slip": P_slip, "Motor power from torque": P_mpow,
    "Synchronous speed": P_ns, "Three-phase voltages": P_3ph, "Power factor": P_pf, "How an electric train moves": P_train, "Inverter / UPS": P_ups, "MCB trip": P_mcb,
    "FFT frequency resolution": P_dft, "Final value theorem": P_fvt, "Impulse sifting": P_sift, "Linear convolution length": P_conv, "System properties": P_prop,
    "Z-domain stability": P_zstab, "JPEG": P_jpeg, "Shazam": P_shazam,
    "CMOS transistor count": P_cmos, "Die yield": P_yield, "Dynamic power": P_pdyn, "Hold time check": P_hold, "Moore's law": P_moore, "Setup timing slack": P_slack,
    "How a chip is made": P_fab, "Latch-up": P_latch, "FinFET": P_finfet, "Why PMOS is wider": P_pmos,
    "Microphone amplifier": P_mic, "Phone charger inside": P_charger, "Solar cell": P_solar, "Why MOSFETs won": P_fet, "7805 regulator": P_7805,
}



# ------------------------------------------------------------------ drawn devices for what used to be tables
def _last(e):
    return e["beats"][-1]["step"]


def P_ff(e, v):
    m = re.match(r"(\w+) flip-flop, Q = (\d), inputs (.+?)\. Q after", e["beats"][0]["show"]) or re.match(r"(\w+) flip-flop, Q = (\d), inputs (.+?)\. Q after", e["yt"]["title"])
    t, q, inp = m.group(1), m.group(2), m.group(3)
    ins = [[a.split("=")[0].strip(), a.split("=")[1].strip()] for a in inp.split(",")]
    qn = e["answer"].split("=")[1].strip(); A = _last(e)
    why = {"0 0": "hold", "0 1": "reset", "1 0": "set"}
    rule = {"JK": {"00": "J=K=0 → hold", "01": "K=1 → reset to 0", "10": "J=1 → set to 1", "11": "J=K=1 → toggle"}, "SR": {"10": "S=1 → set to 1"},
            "D": {"0": "Q copies D", "1": "Q copies D"}, "T": {"0": "T=0 → hold", "1": "T=1 → toggle"}}[t]["".join(b for _, b in ins)]
    return [I("ff", 520, 360, t=t, ins=ins, q=q, s=1.4, until=A - 1), I("ff", 520, 360, t=t, ins=ins, q=qn, edge=True, s=1.4, at=A, pop=False),
            txt(500, 740, rule, s=56, color="violet", at=2), txt(925, 210, "Q now", s=30, color="dim", until=A - 1), txt(925, 210, "after ↑", s=30, color="hi", at=A)]


def P_dec(e, v):
    _, _, n, val = e["id"].split("_"); n, val = int(n), int(val); A = _last(e)
    b = format(val, f"0{n}b")
    return [I("dec", 470, 450, n=n, bits=b, lit=-1, until=A - 1), I("dec", 470, 450, n=n, bits=b, lit=val, at=A, pop=False),
            txt(150, 450 + (n * 90) / 2 + 40, f"= {val}", s=48, color="violet", at=3)]


def P_univ(e, v):
    _, _, gate, tgt = e["id"].split("_"); cnt = int(e["answer"].split()[0]); A = _last(e)
    w = min(200, 900 / cnt)
    out = [I("gate", 300, 130, gt=tgt, s=1.3), txt(560, 130, "=", s=80), txt(760, 130, f"? × {gate}", s=60, color="violet", until=A - 1),
           I("gate", 330, 390, gt=gate, s=1.2, at=1), line((150, 390), (200, 390), at=1), line((200, 340), (200, 440), at=1),
           line((200, 340), (262, 340), at=1), line((200, 440), (262, 440), at=1), txt(720, 390, "= NOT", s=48, color="violet", at=1)]
    out += [I("gate", 500 - (cnt - 1) * w / 2 + i * w, 680, gt=gate, s=min(1.0, w / 170), at=A) for i in range(cnt)]
    out += [txt(760, 130, f"{cnt} × {gate}", s=60, color="hi", at=A)]
    return out


def P_pipe(e, v):
    _, _, k, n = e["id"].split("_"); k, n = int(k), int(n); A = _last(e)
    rows = 4; cols = k + rows - 1; cw = min(120, 860 / cols); ch = 90; x0 = 500 - cols * cw / 2; y0 = 120
    cols_c = ["cyan", "violet", "gold", "green", "red", "dim"]
    out = [txt(x0 + c * cw + cw / 2, y0 - 40, str(c + 1), s=28, color="dim") for c in range(cols)]
    for r in range(rows):
        out.append(txt(x0 - 50, y0 + r * ch + ch / 2, f"I{r + 1}", s=34, color="text", at=1 if r == 0 else 2))
        for st in range(k):
            out.append(box(x0 + (r + st) * cw + 4, y0 + r * ch + 6, cw - 8, ch - 12, fill=cols_c[st % 6], color=cols_c[st % 6], op=0.85, r=12, at=1 if r == 0 else 2))
            out.append(txt(x0 + (r + st) * cw + cw / 2, y0 + r * ch + ch / 2, f"S{st + 1}", s=min(30, cw * 0.35), color="#ffffff", at=1 if r == 0 else 2))
    out += [arrow((x0 + (k - 1) * cw + cw / 2, y0 + rows * ch + 90), (x0 + (k - 1) * cw + cw / 2, y0 + rows * ch + 10), color="hi", at=1),
            txt(x0 + (k - 1) * cw + cw / 2, y0 + rows * ch + 120, f"first done: {k}", s=34, color="hi", at=1),
            txt(500, 700, "then +1 instruction every cycle", s=40, color="violet", at=2), txt(500, 800, f"{k} + {n} − 1 = ?", s=56, color="text", at=3, until=A - 1),
            txt(500, 800, f"{k} + {n} − 1 = {k + n - 1}", s=56, color="hi", at=A)]
    return out


def P_uart(e, v):
    data = "10000010"  # 'A' = 0x41 sent LSB first
    bits = ["0"] + list(data) + ["1"]; w = 88; x0 = 500 - 9 * w / 2
    cols = ["red"] + ["cyan"] * 8 + ["green"]
    out = [I("bit", x0 + i * w, 200, v=b, s=0.95, at=1) for i, b in enumerate(bits)]
    out += [box(x0 + i * w - 42, 145, 84, 110, color=cols[i], sw=5, at=1) for i in range(10)]
    out += [txt(x0, 100, "start", s=28, color="red", at=1), txt(x0 + 4.5 * w, 100, "8 data bits", s=30, color="cyan", at=1), txt(x0 + 9 * w, 100, "stop", s=28, color="green", at=1)]
    out += [scope(60, 330, w=880, h=180, wave="bits", bits="1" + "".join(bits) + "11", cyc=1, still=True, title="on the wire", at=0)]
    out += [I("laptop", 130, 680, s=0.9), I("chip", 870, 680, text="MCU", s=0.9), flow([(230, 680), (780, 680)], n=2, labels=["10 bits"], speed=4, at=0),
            txt(500, 600, "10 bits ÷ baud", s=40, color="violet", at=2)]
    return out


def P_dmap(e, v):
    _, _, kb, blk, addr = e["id"].split("_"); kb, blk, addr = int(kb), int(blk), int(addr); A = _last(e)
    off = int(math.log2(blk)); idx = int(math.log2(kb * 1024 // blk)); tag = addr - idx - off
    W = 900; x0 = 50; y = 160; px = W / addr
    parts = [("tag", tag, "violet", A), ("index", idx, "cyan", 2), ("offset", off, "gold", 1)]
    out = [box(x0, y, W, 120, color="dim", sw=4), txt(500, 80, f"{addr}-bit address", s=36, color="dim")]
    x = x0
    for nm, b, c, at in parts:
        out += [box(x + 3, y + 3, b * px - 6, 114, fill=c, color=c, op=0.85, r=10, at=at), txt(x + b * px / 2, y + 60, str(b), s=52, color="#ffffff", at=at),
                txt(x + b * px / 2, y + 170, nm, s=32, color=c, at=at)]
        x += b * px
    rows = 8; ys = 420
    out += [box(300, ys + r * 50, 400, 44, fill="#e8eef6", color="line", r=8, at=2) for r in range(rows)]
    out += [box(300, ys + 3 * 50, 400, 44, fill="cyan", color="cyan", op=0.5, r=8, at=2), arrow((180, ys + 3 * 50 + 22), (295, ys + 3 * 50 + 22), color="cyan", at=2, label="index → line", ls=26),
            txt(500, ys + rows * 50 + 40, f"{kb * 1024 // blk} lines × {blk} bytes", s=32, color="dim", at=2)]
    return out


def P_gray(e, v):
    def row(bs, y, flip, at):
        return [I("bit", 420 + i * 100, y, v=c, s=0.9, at=at, hl=list(range(at, 9)) if i in flip else None) for i, c in enumerate(bs)]
    return [I("wheel", 140, 380, spin=2, s=1.2),
            txt(800, 120, "3 → 4", s=44, color="dim", at=1), *row("011", 230, [], 1), *row("100", 350, [0, 1, 2], 1), txt(760, 440, "binary: all 3 bits flip ✗", s=34, color="red", at=1),
            *row("010", 560, [], 2), *row("110", 680, [0], 2), txt(760, 770, "Gray: 1 bit flips ✓", s=36, color="green", at=2)]


def P_dennard(e, v):
    sc = float(e["id"].split("_")[-1]); A = _last(e)
    return [I("chip", 280, 300, text="", s=2.0), txt(280, 520, "before", s=32, color="dim"),
            I("chip", 720, 300, text="", s=2.0 / sc, at=1), txt(720, 520, f"÷{e['id'].split('_')[-1]} every side", s=32, color="violet", at=1),
            I("heat", 280, 650, s=1.2, at=3), I("heat", 720, 650, s=1.2, at=3), txt(500, 800, "heat per mm² = ?", s=44, until=A - 1, at=3),
            txt(500, 800, "heat per mm²: same", s=48, color="hi", at=A)]


def P_rom(e, v):
    return [I("chip", 180, 230, text="ROM", s=1.3), txt(180, 360, "written once", s=30, color="dim"), I("radioset", 180, 520, s=0.8),
            I("chip", 500, 230, text="EEPROM", cs=22, s=1.3, at=1), txt(500, 360, "byte by byte", s=30, color="violet", at=1), I("gauge", 500, 520, value=0.6, at=1),
            I("chip", 820, 230, text="Flash", s=1.3, at=2), txt(820, 360, "big blocks", s=30, color="cyan", at=2), I("laptop", 820, 520, s=0.9, at=2)]


PICS.update({"SR flip-flop": P_ff, "JK flip-flop": P_ff, "D flip-flop": P_ff, "T flip-flop": P_ff, "2:4 decoder": P_dec, "3:8 decoder": P_dec, "4:16 decoder": P_dec,
             "Universal gates": P_univ, "Pipelining": P_pipe, "UART byte time": P_uart, "Direct-mapped cache bits": P_dmap, "Gray code": P_gray,
             "Dennard scaling": P_dennard, "ROM vs EEPROM vs Flash": P_rom})

def apply(queue):
    done = 0
    for e in queue:
        v = e["visual"]; fn = PICS.get(e["topic"])
        if v.get("kind") not in TEXT_KINDS or not fn:
            continue
        pic = [x for x in fn(e, v) if x]
        items = pic + (caption(v) if v.get("kind") == "steps" else [])
        e["visual"] = {"kind": "scene", "items": items}
        done += 1
    return done
