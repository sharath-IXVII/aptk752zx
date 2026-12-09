import random
from .core import add

G = {"NOT": lambda v: 1 - v[0], "BUF": lambda v: v[0], "AND": lambda v: int(all(v)), "OR": lambda v: int(any(v)),
     "NAND": lambda v: 1 - int(all(v)), "NOR": lambda v: 1 - int(any(v)), "XOR": lambda v: sum(v) % 2, "XNOR": lambda v: 1 - sum(v) % 2}


def run():
    # 1. NOT / buffer chains
    for n, x in [(10, 1), (7, 0), (15, 1), (100, 0), (64, 1), (99, 0), (21, 1), (1001, 1)]:
        out = x if n % 2 == 0 else 1 - x
        add(f"dig_notchain_{n}_{x}", "digital", "y1", "NOT gates in series", f"{n} NOT gates in series. Input is {x}. What comes out?",
            {"kind": "chain", "gate": "NOT", "n": min(n, 10), "input": x, "run_at": 1},
            [(f"Each NOT flips the bit: {x} → {1 - x} → {x} …", "Every NOT gate simply flips the bit. One becomes zero, zero becomes one."),
             ("Even number of flips = back to start", f"Two flips cancel out. So only the count matters: is {n} even or odd?"),
             (f"{n} is {'even' if n % 2 == 0 else 'odd'}", f"{n} is {'even, so the flips cancel' if n % 2 == 0 else 'odd, so one flip is left over'}.")],
            f"Output = {out}", f"What if each gate has 2 ns delay? When does the output settle?",
            question=f"{n} NOTs, input {x}: output?",
            answer_say=f"The output is {out}.", cta_say=f"If each gate has two nanoseconds of delay, when does the output settle?")
    for n, tp in [(10, 2), (50, 1), (8, 5), (20, 3)]:
        add(f"dig_bufchain_{n}_{tp}", "digital", "y2", "Buffers and propagation delay", f"{n} buffers in series, {tp} ns each. Output and delay?",
            {"kind": "chain", "gate": "BUF", "n": min(n, 10), "input": 1, "run_at": 1},
            [("A buffer does not change the bit", "A buffer does not change the logic value. One in, one out. So the output equals the input."),
             (f"But every buffer adds {tp} ns", f"Why use it then? To drive long wires and many loads. But each one adds {tp} nanoseconds of delay."),
             (f"Total delay = {n} × {tp} ns", f"Delays in series add up: {n} times {tp}.")],
            f"Output = input, after {n * tp} ns", "Why does a clock tree in a chip use buffers?",
            question=f"{n} buffers × {tp} ns?", answer_say=f"The output equals the input, but it arrives {n * tp} nanoseconds later.")
    # 2. XOR parity chains
    for n in [3, 4, 5, 8, 9]:
        add(f"dig_xorpar_{n}", "digital", "y2", "XOR parity", f"{n} inputs, all equal to 1, go into an XOR chain. Output?",
            {"kind": "steps", "lines": [{"t": " ⊕ ".join(["1"] * n), "at": 0, "s": 70}, {"t": f"{n} ones → {'odd' if n % 2 else 'even'}", "at": 2}, {"t": f"= {n % 2}", "at": 3, "box": True}]} if n > 4 else
            {"kind": "logic", "inputs": [{"n": f"x{i + 1}", "v": 1} for i in range(min(n, 4))],
             "gates": ([{"id": "g1", "t": "XOR", "ins": ["x1", "x2"]}] + ([{"id": "g2", "t": "XOR", "ins": ["g1", "x3"]}] if min(n, 4) > 2 else []) + ([{"id": "g3", "t": "XOR", "ins": ["g2", "x4"]}] if min(n, 4) > 3 else [])), "show_at": 1},
            [("XOR = 1 when an odd number of inputs are 1", "An XOR gate outputs one when an odd number of its inputs are one. Chain them and you get a parity checker."),
             (f"Count the ones: {n}", f"Here {n} inputs are one, and {n} is {'odd' if n % 2 else 'even'}."),
             ("This is the parity bit in UART and RAM", "This is exactly how a parity bit catches a flipped bit in serial links and memory.")],
            f"Output = {n % 2}", "Can parity detect two flipped bits?", question=f"XOR of {n} ones?")
    # 3. random small networks
    rng = random.Random(7)
    names = ["NAND", "NOR", "AND", "OR", "XOR", "XNOR"]
    for k in range(20):
        a, b, c = rng.randint(0, 1), rng.randint(0, 1), rng.randint(0, 1)
        t1, t2, t3 = rng.choice(names), rng.choice(names), rng.choice(names)
        v1 = G[t1]([a, b]); v2 = G[t2]([b, c]); y = G[t3]([v1, v2])
        add(f"dig_net_{k}", "digital", "y1" if k % 2 else "y2", "Logic circuit puzzle", f"{t1}, {t2}, then {t3}. A={a}, B={b}, C={c}. Find Y!",
            {"kind": "logic", "inputs": [{"n": "A", "v": a}, {"n": "B", "v": b}, {"n": "C", "v": c}],
             "gates": [{"id": "g1", "t": t1, "ins": ["A", "B"]}, {"id": "g2", "t": t2, "ins": ["B", "C"]}, {"id": "g3", "t": t3, "ins": ["g1", "g2"]}], "show_at": 2},
            [(f"Gate 1: {t1}({a},{b})", f"Work left to right. The first gate is {t1} of A and B."),
             (f"{t1}({a},{b}) = {v1}   {t2}({b},{c}) = {v2}", f"{t1} of {a} and {b} gives {v1}. The second gate, {t2} of {b} and {c}, gives {v2}."),
             (f"Last gate: {t3}({v1},{v2})", f"Now the last gate, {t3}, sees {v1} and {v2}.")],
            f"Y = {y}", f"What is Y if C flips to {1 - c}?", question="Y = ?")
    # 4. universal gates
    for gate, items in [("NAND", [("NOT", 1), ("AND", 2), ("OR", 3), ("XOR", 4)]), ("NOR", [("NOT", 1), ("OR", 2), ("AND", 3), ("XOR", 5)])]:
        for tgt, cnt in items[1:]:
            add(f"dig_univ_{gate}_{tgt}", "digital", "y2", "Universal gates", f"Minimum {gate} gates to build an {tgt} gate?",
                {"kind": "table", "head": ["Build", f"{gate}s"], "rows": [[t, c] for t, c in items], "row_at": [1, 2, 3, 4], "hl_row": [t for t, _ in items].index(tgt), "hl_at": 4},
                [(f"{gate} with inputs tied = NOT", f"Tie both inputs of a {gate} together and you get a NOT gate. That costs one gate."),
                 ("Then combine", f"{'AND is NAND followed by a NOT: two gates. OR is NOT on each input, then NAND: three.' if gate == 'NAND' else 'OR is NOR followed by a NOT: two gates. AND is NOT on each input, then NOR: three.'}"),
                 ("XOR is the expensive one", f"XOR needs the most: the minimum is {items[3][1]} {gate} gates.")],
                f"{cnt} {gate} gates", f"Why do chip designers love {gate}?", question=f"{tgt} from {gate}s?")
    # 5. MUX: real world + puzzles
    add("dig_mux_phone", "digital", "real", "Multiplexer in your phone", "On your phone you pick option A or B. What chip decides?",
        {"kind": "mux", "n": 2, "labels": ["Option A", "Option B"], "sel": 1, "sel_at": 2, "out": "Screen"},
        [("Two signals, one output", "Your phone has many signals but one path to the screen, speaker or radio."),
         ("Select bit S0 = 1 → pick input 1", "A multiplexer uses a select bit. Tap B, the processor sets S zero to one, and input one is connected through."),
         ("Y = S'·A + S·B", "Inside, it's just gates: Y equals not S and A, or S and B.")],
        "A multiplexer (MUX)", "How many select lines does a 16-input MUX need?", puzzle=False,
        answer_say="That's a multiplexer.", cta_say="How many select lines does a sixteen input mux need?")
    for n, sel in [(4, 2), (4, 1), (8, 5), (8, 3), (4, 3), (8, 6)]:
        bits = n.bit_length() - 1; sb = format(sel, f"0{bits}b")
        labels = [f"I{i}" for i in range(n)]
        add(f"dig_mux_{n}_{sel}", "digital", "y2", f"{n}:1 multiplexer", f"{n}:1 MUX, select lines = {sb}. Which input reaches Y?",
            {"kind": "mux", "n": n, "labels": labels, "sel": sel, "sel_at": 2, "out": "Y"},
            [(f"{n} inputs need {bits} select bits", f"A {n} to one mux needs {bits} select lines, because two to the power {bits} is {n}."),
             (f"Read {sb} as binary", f"Read the select lines as a binary number: {' '.join(sb)}."),
             (f"{sb}₂ = {sel}", f"That's {sel} in decimal.")],
            f"Y = I{sel}", f"Which select code picks I{n - 1}?", question=f"S = {sb} → Y = ?")
    for f_name, minterms in [("XOR", [1, 2]), ("majority of A,B,C", None)]:
        pass
    add("dig_mux_func", "digital", "gate", "MUX as a function generator", "Make ANY 2-input logic function with one 4:1 MUX. How?",
        {"kind": "mux", "n": 4, "labels": ["0", "1", "1", "0"], "sel": 2, "sel_at": 2, "out": "A⊕B"},
        [("Connect A, B to the select lines", "Put A and B on the select lines. Now each input pin is one row of the truth table."),
         ("Write the truth table on the inputs", "Tie each input to zero or one: zero, one, one, zero."),
         ("AB = 10 → I2 = 1", "With A one and B zero, input two is picked, which is one.")],
        "Inputs 0,1,1,0 make XOR", "Which inputs make a NAND?", puzzle=False, answer_say="Zero, one, one, zero makes an XOR gate.")
    # 6. decoders
    for n, v in [(3, 5), (3, 2), (2, 3), (4, 11), (3, 7), (4, 6)]:
        outs = 2 ** n
        add(f"dig_dec_{n}_{v}", "digital", "y2", f"{n}:{outs} decoder", f"A {n}-to-{outs} decoder gets input {format(v, f'0{n}b')}. Which output goes high?",
            {"kind": "table", "head": ["Input", "Active output"], "rows": [[format(i, f'0{n}b'), f"Y{i}"] for i in range(min(outs, 8))], "row_at": [1] * min(outs, 8), "hl_row": v if v < 8 else 7, "hl_at": 3},
            [(f"{n} inputs → {outs} outputs", f"A decoder turns an {n} bit code into one of {outs} lines. Exactly one goes high."),
             ("Used for memory chip select", "This is how a processor picks one memory chip from many: the address goes into a decoder."),
             (f"{format(v, f'0{n}b')}₂ = {v}", f"The input {' '.join(format(v, f'0{n}b'))} is {v} in decimal.")],
            f"Y{v} goes high", f"How many outputs does a 5-input decoder have?", question=f"{format(v, f'0{n}b')} → ?")
    # 7. counters
    for mod, start, clk in [(10, 0, 23), (6, 0, 17), (8, 3, 13), (12, 0, 50), (5, 2, 9), (16, 9, 30), (7, 0, 100), (10, 4, 37)]:
        r = clk % mod; st = [(start + i) % mod for i in range(r + 1)]; fin = (start + clk) % mod
        bits = max(1, (mod - 1).bit_length())
        add(f"dig_mod_{mod}_{start}_{clk}", "digital", "y2", f"Mod-{mod} counter", f"A mod-{mod} counter starts at {start}. State after {clk} clocks?",
            {"kind": "counter", "bits": bits, "states": st, "run_at": 3, "skip": clk - r},
            [(f"Mod-{mod}: counts 0 … {mod - 1}, then wraps", f"A mod {mod} counter counts zero to {mod - 1}, then goes back to zero."),
             (f"So only {clk} mod {mod} matters", f"Every {mod} clocks it comes back to the same state. So divide {clk} by {mod}, keep the remainder: {clk % mod}."),
             (f"{start} + {clk % mod} = {start + clk % mod} → wrap", f"Start at {start}, move {clk % mod} more steps, wrapping past {mod - 1}.")],
            f"State = {fin} ({format(fin, f'0{bits}b')})", f"How many flip-flops does a mod-{mod} counter need?", question=f"Start {start}, {clk} clocks?")
    for n, clk in [(4, 6), (4, 9), (3, 7), (5, 12)]:
        st = [1 << (n - 1)]
        for _ in range(min(clk, 12)):
            v = st[-1]; st.append(((v >> 1) | ((v & 1) << (n - 1))))
        fin = st[min(clk, 12)] if clk <= 12 else None
        add(f"dig_ring_{n}_{clk}", "digital", "y2", "Ring counter", f"{n}-bit ring counter starts at {format(1 << (n - 1), f'0{n}b')}. After {clk} clocks?",
            {"kind": "counter", "bits": n, "states": st, "run_at": 1},
            [("One 1 circulates through the flip-flops", "In a ring counter the last flip-flop feeds the first, so a single one goes round and round."),
             (f"It repeats every {n} clocks", f"With {n} flip-flops, it repeats every {n} clocks. {clk} mod {n} is {clk % n}."),
             (f"Shift right {clk % n} times", f"So just shift right {clk % n} times.")],
            f"{format(fin, f'0{n}b')}", f"How many states does a {n}-bit Johnson counter have?", question=f"After {clk} clocks?")
    for n, clk in [(3, 4), (4, 5), (4, 11), (3, 8)]:
        st = [0]
        for _ in range(min(clk, 12)):
            v = st[-1]; msb_in = 1 - (v & 1); st.append((v >> 1) | (msb_in << (n - 1)))
        add(f"dig_johnson_{n}_{clk}", "digital", "gate", "Johnson counter", f"{n}-bit Johnson counter from {'0' * n}. State after {clk} clocks?",
            {"kind": "counter", "bits": n, "states": st, "run_at": 1},
            [("Inverted last bit is fed back", "A Johnson, or twisted ring, counter feeds back the inverted last bit."),
             (f"{2 * n} states, not {2 ** n}", f"It fills with ones, then with zeros, so it has two times {n}, that's {2 * n} states."),
             (f"{clk} mod {2 * n} = {clk % (2 * n)}", f"{clk} clocks is the same as {clk % (2 * n)}.")],
            f"{format(st[clk], f'0{n}b')}", "Why is a Johnson counter glitch-free to decode?", question=f"After {clk} clocks?")
    # 8. flip-flop next state
    ff = [("JK", "J=1, K=1", 0, 1, "toggles"), ("JK", "J=1, K=1", 1, 0, "toggles"), ("JK", "J=0, K=1", 1, 0, "resets"), ("JK", "J=1, K=0", 0, 1, "sets"),
          ("JK", "J=0, K=0", 1, 1, "holds"), ("D", "D=0", 1, 0, "copies D"), ("T", "T=1", 1, 0, "toggles"), ("T", "T=0", 0, 0, "holds"),
          ("SR", "S=1, R=0", 0, 1, "sets"), ("D", "D=1", 0, 1, "copies D")]
    for k, (t, inp, q, qn, why) in enumerate(ff):
        rows = {"JK": [["0 0", "Q"], ["0 1", "0"], ["1 0", "1"], ["1 1", "Q'"]], "D": [["0", "0"], ["1", "1"]], "T": [["0", "Q"], ["1", "Q'"]],
                "SR": [["0 0", "Q"], ["0 1", "0"], ["1 0", "1"], ["1 1", "invalid"]]}[t]
        add(f"dig_ff_{k}", "digital", "y2", f"{t} flip-flop", f"{t} flip-flop, Q = {q}, inputs {inp}. Q after the clock edge?",
            {"kind": "table", "head": ["Inputs", "Q next"], "rows": rows, "row_at": [1] * len(rows), "hl_row": {"JK": {"J=0, K=0": 0, "J=0, K=1": 1, "J=1, K=0": 2, "J=1, K=1": 3}, "D": {"D=0": 0, "D=1": 1}, "T": {"T=0": 0, "T=1": 1}, "SR": {"S=1, R=0": 2}}[t][inp], "hl_at": 2},
            [(f"Read the {t} table", f"A flip-flop only changes on the clock edge. Here is the {t} table."),
             (f"{inp} → it {why}", f"With {inp.replace('=', ' equals ')}, it {why}."),
             (f"Q was {q}", f"Q was {q} before the edge.")],
            f"Q = {qn}", "What makes JK better than SR?", question=f"Q next = ?")
    for n in [10, 60, 100, 1000, 24, 365]:
        b = (n - 1).bit_length()
        add(f"dig_ffcount_{n}", "digital", "y1", "Flip-flops for a counter", f"Minimum flip-flops to count 0 to {n - 1}?",
            {"kind": "steps", "lines": [{"t": f"need {n} states", "at": 1}, {"t": f"2^{b - 1} = {2 ** (b - 1)} < {n}", "at": 2}, {"t": f"2^{b} = {2 ** b} ≥ {n}", "at": 2}, {"t": f"{b} flip-flops", "at": 3, "box": True}]},
            [(f"{n} different states", f"Counting zero to {n - 1} means {n} different states."),
             (f"n flip-flops hold 2ⁿ states", f"Each flip-flop stores one bit, so n flip-flops give two to the n states. {2 ** (b - 1)} is too few."),
             (f"2^{b} = {2 ** b}", f"Two to the {b} is {2 ** b}, enough.")],
            f"{b} flip-flops", f"How many states are left unused?", question=f"0 … {n - 1}?")
    for n, tp in [(4, 10), (8, 5), (6, 20), (10, 2)]:
        f = 1e3 / (n * tp)
        add(f"dig_ripple_{n}_{tp}", "digital", "gate", "Ripple counter speed", f"{n}-bit ripple counter, {tp} ns per flip-flop. Max clock frequency?",
            {"kind": "counter", "bits": min(n, 5), "states": list(range(13)), "run_at": 1},
            [("Each flip-flop clocks the next", "In a ripple counter, each flip-flop's output is the clock of the next one."),
             (f"Worst delay = {n} × {tp} = {n * tp} ns", f"So the last bit settles after all {n} delays: {n * tp} nanoseconds."),
             ("f max = 1 / total delay", "The next clock must wait for that.")],
            f"f max = {f:.3g} MHz", "How does a synchronous counter fix this?", question="f max = ?")
    # 9. number systems
    for v in [-1, -128, 127, -5, -100]:
        code = format(v & 0xFF, "08b")
        add(f"dig_2s_{v}", "digital", "y1", "Two's complement", f"How is {v} stored in an 8-bit register?",
            {"kind": "steps", "lines": [{"t": f"+{abs(v)} = {format(abs(v) & 0xFF, '08b')}" if v != -128 else "+128 doesn't fit!", "at": 1}, {"t": "invert all bits, add 1", "at": 2}, {"t": f"{v} = {code}", "at": 3, "box": True}]} if v < 0 else
            {"kind": "steps", "lines": [{"t": "8-bit signed range", "at": 1}, {"t": "−128 … +127", "at": 2}, {"t": f"{v} = {code}", "at": 3, "box": True}]},
            [("Computers use two's complement", "Every CPU stores negative numbers in two's complement."),
             ("Invert the bits, then add 1" if v < 0 else "Top bit 0 means positive", "Write the positive number, flip every bit, then add one." if v < 0 else "Positive numbers just start with a zero."),
             ("Top bit = sign", "The top bit tells you the sign.")],
            code, "What is 8-bit 127 + 1?", question=f"{v} in 8 bits?", answer_say=" ".join(code))
    for b in ["101101", "11111111", "1000000000", "1100100", "100000"]:
        add(f"dig_bin_{b}", "digital", "y1", "Binary to decimal", f"Convert {b} to decimal in 5 seconds.",
            {"kind": "steps", "lines": [{"t": b, "at": 0, "s": 90}] + [{"t": " + ".join(str(2 ** i) for i, c in enumerate(reversed(b)) if c == "1"), "at": 1}, {"t": f"= {int(b, 2)}", "at": 2, "box": True}]},
            [("Each bit is a power of 2", "Each position is a power of two, starting from one on the right."),
             ("Add the weights of the 1s", "Add up the weights where the bit is one.")],
            f"{int(b, 2)}", f"What is {int(b, 2)} in hex?", question=f"{b} = ?")
    # 10. boolean identities
    for k, (lhs, rhs, why) in enumerate([("A + AB", "A", "If A is 1 the result is 1, if A is 0 both terms are 0"),
                                         ("A + A'B", "A + B", "A' B only matters when A is 0, and then it's just B"),
                                         ("(A + B)(A + C)", "A + BC", "distributive law of OR over AND"),
                                         ("(A·B)'", "A' + B'", "De Morgan: break the bar, change the sign"),
                                         ("AB + AB' ", "A", "B or not B is always 1"),
                                         ("A ⊕ A", "0", "XOR of equal bits is 0")]):
        add(f"dig_bool_{k}", "digital", "y1", "Boolean algebra", f"Simplify: {lhs} = ?",
            {"kind": "steps", "lines": [{"t": lhs, "at": 0, "s": 90}, {"t": why, "at": 1, "s": 38}, {"t": f"= {rhs}", "at": 2, "box": True, "s": 90}]},
            [("Think in cases", f"Try it case by case: {why}.")], f"{lhs} = {rhs}", "Draw it: how many gates did you save?", question="Simplify")
    # 11. real-world digital
    rw = [
        ("dig_rw_7seg", "Seven-segment display", "How does a calculator show digits with just 7 lines?",
         {"kind": "blocks", "items": [{"label": "Key press", "sub": "binary code 0101", "at": 0}, {"label": "BCD to 7-segment decoder", "sub": "logic gates", "at": 1}, {"label": "a b c d e f g", "sub": "segments ON: a c d f g", "at": 2}]},
         [("Digit stored as 4-bit BCD", "The calculator stores each digit as a four bit code: five is zero one zero one."), ("A decoder lights the segments", "A decoder chip turns those four bits into seven outputs, one per segment. For five: a, c, d, f and g.")],
         "A BCD-to-7-segment decoder", "Which segments light up for 8?"),
        ("dig_rw_debounce", "Switch bounce", "Press a button once. The chip may count it 10 times. Why?",
         {"kind": "plot", "x": [0, 1], "y": [-0.2, 1.3], "curves": [{"fn": "pts", "pts": [[0, 0], [0.2, 0], [0.21, 1], [0.24, 0], [0.27, 1], [0.3, 0.1], [0.33, 1], [0.36, 0.3], [0.4, 1], [1, 1]], "at": 0, "color": "#ff5d5d"}], "xl": "time (ms)", "yl": "switch"},
         [("Metal contacts bounce", "Metal contacts physically bounce for a few milliseconds, making and breaking contact."), ("Fix: RC filter + Schmitt trigger, or wait 20 ms in code", "Fix it with an RC filter and a Schmitt trigger, or in software: read again after twenty milliseconds.")],
         "Contact bounce → debouncing", "Which flip-flop debounces a switch?"),
        ("dig_rw_gray", "Gray code", "Why does a rotary knob use Gray code, not binary?",
         {"kind": "table", "head": ["Pos", "Binary", "Gray"], "rows": [["0", "000", "000"], ["1", "001", "001"], ["2", "010", "011"], ["3", "011", "010"], ["4", "100", "110"]], "row_at": [0, 0, 0, 1, 1], "hl_row": 4, "hl_at": 2},
         [("Binary 3 → 4 flips all 3 bits", "Going from three to four in binary flips all three bits. Sensors never flip them at exactly the same instant."), ("Gray: only 1 bit changes", "Gray code changes only one bit per step, so a half-way reading is never wrong.")],
         "Only one bit changes per step", "Gray code of 5?"),
        ("dig_rw_traffic", "Traffic light FSM", "What digital circuit runs a traffic light?",
         {"kind": "blocks", "dir": "across", "items": [{"label": "RED", "sub": "30 s", "at": 0, "color": "#ff5d5d"}, {"label": "GREEN", "sub": "25 s", "at": 1, "color": "#3ddc84"}, {"label": "YELLOW", "sub": "5 s", "at": 2, "color": "#ffc857"}]},
         [("States + a timer", "It's a finite state machine: red, green, yellow, each held by a timer count."), ("Flip-flops hold the state", "Two flip-flops store which state it's in. Logic decides the next state when the timer ends.")],
         "A finite state machine", "How many flip-flops for 3 states?"),
        ("dig_rw_halfadder", "Half adder", "Your calculator adds 1 + 1. Which two gates do it?",
         {"kind": "logic", "inputs": [{"n": "A", "v": 1}, {"n": "B", "v": 1}], "gates": [{"id": "S", "t": "XOR", "ins": ["A", "B"]}, {"id": "C", "t": "AND", "ins": ["A", "B"]}], "show_at": 1},
         [("Sum = A XOR B", "The sum bit is A XOR B. One plus one gives sum zero."), ("Carry = A AND B", "The carry is A AND B, which is one. So one plus one is binary one zero: two.")],
         "XOR + AND = half adder", "Gates in a full adder?"),
        ("dig_rw_clock", "Why CPUs need a clock", "Why does a 3 GHz CPU need a clock at all?",
         {"kind": "plot", "x": [0, 4], "y": [-0.3, 1.3], "curves": [{"fn": "pulse", "freq": 1, "amp": 1, "at": 0}], "xl": "time", "yl": "CLK"},
         [("Gates have different delays", "Every gate path has a different delay, so signals arrive at different times."), ("Flip-flops capture only on the edge", "The clock edge says: now everything has settled, capture it. Three gigahertz means a new edge every 0.33 nanoseconds.")],
         "To sync all flip-flops", "Period of a 3 GHz clock?"),
    ]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "digital", "real", topic, hook, v, ex, ans, cta, puzzle=False)
