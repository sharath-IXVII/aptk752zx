import math
from .core import add, eng, num


def size(n_bytes):
    for u, d in [("GB", 2 ** 30), ("MB", 2 ** 20), ("KB", 2 ** 10)]:
        if n_bytes >= d:
            return f"{n_bytes // d} {u}"
    return f"{n_bytes} bytes"


def run():
    # 1. address lines -> memory
    for a in [16, 20, 10, 32, 13, 24]:
        add(f"mic_addr_{a}", "micro", "y2", "Address lines", f"A processor has {a} address lines. How much memory can it address (byte-wide)?",
            {"kind": "steps", "lines": [{"t": f"{a} lines → 2^{a} addresses", "at": 1}, {"t": f"2^{a} = {2 ** a:,}", "at": 2}, {"t": f"= {size(2 ** a)}", "at": 3, "box": True}]},
            [("Each line is one address bit", "Each address line is one bit of the address."), (f"{a} bits → 2^{a} locations", f"{a} bits give two to the {a} different locations, {2 ** a:,}."),
             ("1 byte per location", "Each location holds one byte." + (" That's why the 8085 has 64 KB." if a == 16 else ""))],
            f"{size(2 ** a)}", "How many address lines for 1 MB?", question="Memory = ?")
    # 2. 8085 instruction puzzles (simulated)
    progs = [
        (["MVI A, 05H", "MVI B, 03H", "ADD B", "HLT"], lambda: 0x05 + 0x03),
        (["MVI A, FFH", "INR A", "HLT"], lambda: (0xFF + 1) & 0xFF),
        (["MVI A, 0FH", "ANI F0H", "HLT"], lambda: 0x0F & 0xF0),
        (["MVI A, 0AH", "RLC", "HLT"], lambda: ((0x0A << 1) | (0x0A >> 7)) & 0xFF),
        (["MVI A, 55H", "CMA", "HLT"], lambda: (~0x55) & 0xFF),
        (["MVI A, 09H", "MVI C, 04H", "SUB C", "HLT"], lambda: 0x09 - 0x04),
        (["MVI A, 3CH", "XRI FFH", "HLT"], lambda: 0x3C ^ 0xFF),
        (["MVI A, 81H", "RRC", "HLT"], lambda: ((0x81 >> 1) | ((0x81 & 1) << 7)) & 0xFF),
    ]
    expl = {"ADD": "ADD B adds B into the accumulator.", "INR": "INR A adds one. F F plus one overflows past 8 bits, back to zero, and sets the zero flag.",
            "ANI": "ANI is a bitwise AND with the immediate value. It masks the bits.", "RLC": "RLC rotates left: every bit moves up one, the top bit wraps to bit zero.",
            "CMA": "CMA complements, flipping every bit.", "SUB": "SUB C subtracts C from A.", "XRI": "XOR with F F flips every bit.", "RRC": "RRC rotates right: bit zero wraps to bit seven."}
    for k, (code, fnc) in enumerate(progs):
        res = fnc(); op = code[-2].split()[0]
        add(f"mic_8085_{k}", "micro", "y3", "8085 program output", f"8085: {' ; '.join(code[:-1])}. Accumulator = ?",
            {"kind": "code", "lines": code, "hl": {"1": list(range(len(code) - 2)), "2": [len(code) - 2]}, "out": f"A = {res:02X}H", "out_at": 4},
            [("MVI loads an immediate byte", "MVI loads a number into a register."), (code[-2], expl[op])],
            f"A = {res:02X}H ({res:08b})", "Which flags change after it?", question="A = ?", answer_say=f"A equals {' '.join(f'{res:02X}')} hex.")
    # 3. stack
    for sp, pushes, pops in [(0x2000, 3, 1), (0xFFFF, 2, 0), (0x4000, 1, 1), (0x3000, 4, 2)]:
        new = sp - 2 * pushes + 2 * pops
        add(f"mic_stack_{sp:X}_{pushes}_{pops}", "micro", "y3", "Stack pointer", f"SP = {sp:04X}H. {pushes} PUSH and {pops} POP instructions. New SP?",
            {"kind": "steps", "lines": [{"t": "PUSH: SP − 2", "at": 1}, {"t": "POP: SP + 2", "at": 1}, {"t": f"{sp:04X}H − {2 * pushes} + {2 * pops}", "at": 2}, {"t": f"SP = {new:04X}H", "at": 3, "box": True}]},
            [("8085 stack grows downward, 2 bytes per push", "The 8085 stack grows downward. Each PUSH stores a register pair: two bytes, so SP drops by two."), ("POP moves it back up", "Each POP adds two back.")],
            f"SP = {new:04X}H", "Why does the stack grow downward?", question="SP = ?")
    # 4. pipelining
    for k, n in [(5, 100), (4, 10), (5, 1000), (6, 20), (3, 50)]:
        cyc = k + n - 1; sp = n * k / cyc
        add(f"mic_pipe_{k}_{n}", "micro", "gate", "Pipelining", f"{k}-stage pipeline, {n} instructions, no stalls. Clock cycles? Speed-up?",
            {"kind": "table", "head": ["Cycle", "1", "2", "3", "4"], "rows": [["I1", "F", "D", "E", "W"], ["I2", "", "F", "D", "E"], ["I3", "", "", "F", "D"]], "row_at": [0, 1, 1]},
            [(f"First instruction takes {k} cycles", f"The first instruction needs all {k} stages."), ("Then one finishes every cycle", "After that, one instruction completes every cycle."),
             (f"Cycles = k + n − 1 = {cyc}", f"Total: {k} plus {n} minus one.")],
            f"{cyc} cycles, speed-up ≈ {num(sp)}×", "What breaks a pipeline? Name two hazards.", question="Cycles = ?")
    # 5. cache AMAT
    for h, tc, tm in [(0.9, 1, 100), (0.95, 2, 50), (0.99, 1, 200), (0.8, 5, 60), (0.98, 1, 100)]:
        amat = tc + (1 - h) * tm
        add(f"mic_amat_{h}_{tc}_{tm}", "micro", "gate", "Average memory access time", f"Cache hit {num(h * 100)}%, cache {tc} ns, miss penalty {tm} ns. Average access time?",
            {"kind": "bars", "items": [{"label": "Cache", "v": tc, "txt": f"{tc} ns", "at": 0}, {"label": "Miss cost", "v": tm, "txt": f"{tm} ns", "at": 1, "color": "#ff5d5d"}, {"label": "AMAT", "v": amat, "txt": f"{num(amat)} ns", "at": 3, "color": "#3ddc84"}]},
            [("AMAT = hit time + miss rate × penalty", "Average access time is hit time plus miss rate times miss penalty."), (f"miss rate = {num(1 - h)}", f"Miss rate is {num((1 - h) * 100)} percent."),
             (f"{tc} + {num(1 - h)} × {tm}", "Plug in.")],
            f"AMAT = {num(amat)} ns", "Is 1% more hit rate worth more than a faster cache?", question="AMAT = ?")
    # 6. 8051 timer delay
    for xtal, cnt in [(12e6, 50000), (11.0592e6, 65536), (12e6, 1000), (24e6, 10000)]:
        tm = 12 / xtal; d = tm * cnt
        add(f"mic_8051_{xtal:.0f}_{cnt}", "micro", "y3", "8051 timer delay", f"8051 with {num(xtal / 1e6, 6)} MHz crystal. Timer counts {cnt} times. Delay?",
            {"kind": "steps", "lines": [{"t": "1 machine cycle = 12 clocks", "at": 1}, {"t": f"= 12 / {num(xtal / 1e6, 6)} MHz = {eng(tm, 's')}", "at": 1}, {"t": f"{cnt} × {eng(tm, 's')}", "at": 2}, {"t": f"= {eng(d, 's')}", "at": 3, "box": True}]},
            [("Timer ticks once per machine cycle", "The classic 8051 timer ticks once per machine cycle, which is twelve oscillator clocks."), (f"Tick = {eng(tm, 's')}", f"So one tick is {eng(tm, 'seconds')}.")],
            f"Delay ≈ {eng(d, 's')}", "Why is 11.0592 MHz used for serial ports?", question="Delay = ?")
    rw = [("mic_rw_washing", "Microcontroller in a washing machine", "What's the brain inside a washing machine?",
           {"kind": "blocks", "items": [{"label": "Sensors", "sub": "water level, door, temp", "at": 0}, {"label": "Microcontroller", "sub": "CPU + RAM + flash + timers", "at": 1}, {"label": "Drivers", "sub": "motor, valve, heater", "at": 2}]},
           [("A whole computer on one chip", "A microcontroller: CPU, memory, timers and I O on a single chip."), ("Reads sensors, runs a state machine", "It reads sensors, steps through wash, rinse, spin, and drives the motor through power switches.")],
           "A microcontroller (MCU)", "Microprocessor vs microcontroller: one difference?"),
          ("mic_rw_interrupt", "Interrupts", "You press a key. How does the CPU notice instantly without checking every key?",
           {"kind": "blocks", "items": [{"label": "Key pressed", "at": 0}, {"label": "Interrupt line goes active", "at": 1}, {"label": "CPU saves PC on stack", "at": 2}, {"label": "Runs the ISR, returns", "at": 2}]},
           [("Polling wastes time", "Checking every key in a loop, polling, wastes CPU time."), ("Hardware raises an interrupt", "The keyboard raises an interrupt. The CPU finishes the current instruction, saves where it was, and jumps to the service routine.")],
           "Interrupts (ISR)", "Which 8085 interrupt can't be masked?"),
          ("mic_rw_dma", "DMA", "How does a phone copy a 1 GB video without freezing the CPU?",
           {"kind": "blocks", "items": [{"label": "CPU sets up the transfer", "at": 0}, {"label": "DMA controller moves data", "sub": "memory ↔ storage", "at": 1}, {"label": "Interrupt when done", "at": 2}]},
           [("Direct memory access", "A DMA controller takes over the bus and copies data by itself."), ("CPU is free meanwhile", "The CPU just sets it up, then does other work until the done interrupt.")],
           "DMA (direct memory access)", "What is 'cycle stealing'?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "micro", "real", topic, hook, v, ex, ans, cta, puzzle=False)
