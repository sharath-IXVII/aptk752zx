import math
from .core import add


def run():
    add("mem_dram", "memory", "real", "RAM is DRAM", "Your laptop's 16 GB RAM: what is ONE bit made of?",
        {"kind": "mem", "cell": "dram"},
        [("1 transistor + 1 capacitor", "Each bit of DRAM is one transistor and one tiny capacitor."), ("Charged = 1, empty = 0", "A charged capacitor is a one. Empty is a zero."),
         ("It leaks: refreshed every 64 ms", "The charge leaks away, so the chip refreshes every row about every 64 milliseconds. That's the D, dynamic.")],
        "A capacitor (DRAM: 1T1C)", "Why is DRAM cheaper per bit than SRAM?", puzzle=False)
    add("mem_sram", "memory", "real", "Cache is SRAM", "The CPU's cache: how is ONE bit stored?",
        {"kind": "mem", "cell": "sram"},
        [("Two inverters in a loop", "Each SRAM bit is two inverters feeding each other: a latch. Plus two access transistors. Six transistors."),
         ("No refresh, very fast", "It holds the bit as long as power is on, no refresh, and reads in under a nanosecond.")],
        "A 6-transistor latch (SRAM)", "Why not build all RAM from SRAM?", puzzle=False)
    # memory organisation puzzles
    for words, width in [(1024, 8), (4096, 16), (65536, 8), (2 ** 20, 32), (512, 4), (16384, 8)]:
        a = int(math.log2(words)); bits = words * width
        add(f"mem_org_{words}_{width}", "memory", "y2", "Memory organisation", f"A {words}×{width} memory chip. Address lines? Data lines? Total bits?",
            {"kind": "steps", "lines": [{"t": f"{words} words → log₂ = {a} address lines", "at": 1}, {"t": f"{width} bits/word → {width} data lines", "at": 2}, {"t": f"total = {words} × {width} = {bits:,} bits", "at": 3, "box": True}]},
            [("Words → address lines", f"{words} words need log base two of {words}: {a} address lines."), ("Width → data lines", f"Each word is {width} bits, so {width} data lines."),
             ("Size = words × width", "Total bits is words times width.")],
            f"{a} address, {width} data, {bits:,} bits", "How many such chips for 4 times the size?", question="?")
    for (tw, tb), (cw, cb) in [((32768, 8), (8192, 4)), ((65536, 16), (16384, 8)), ((4096, 8), (1024, 1)), ((1 << 20, 8), (1 << 18, 4)), ((2048, 16), (1024, 8)), ((16384, 32), (4096, 8))]:
        n = (tw // cw) * (tb // cb)
        add(f"mem_chips_{tw}_{tb}_{cw}_{cb}", "memory", "gate", "Building memory from chips", f"How many {cw}×{cb} chips make a {tw}×{tb} memory?",
            {"kind": "steps", "lines": [{"t": f"depth: {tw} / {cw} = {tw // cw}", "at": 1}, {"t": f"width: {tb} / {cb} = {tb // cb}", "at": 2}, {"t": f"{tw // cw} × {tb // cb} = {n} chips", "at": 3, "box": True}]},
            [("Stack for more words", f"For more words, stack chips in rows: {tw // cw} rows."), ("Place side by side for wider words", f"For wider words, put chips side by side: {tb // cb} per row."),
             ("Multiply", "Multiply.")],
            f"{n} chips", "What extra chip decides which row is active?", question="Chips = ?")
    for gb, ms, rows in [(8, 64, 8192), (16, 32, 8192), (4, 32, 4096), (2, 64, 4096)]:
        t = ms * 1000 / rows
        add(f"mem_refresh_{gb}_{rows}", "memory", "gate", "DRAM refresh", f"DRAM bank: {rows} rows, all refreshed every {ms} ms. How often is one row refreshed?",
            {"kind": "steps", "lines": [{"t": f"{ms} ms / {rows} rows", "at": 1}, {"t": f"= {t:.3g} µs", "at": 2, "box": True}]},
            [("Rows refreshed one at a time", "Rows are refreshed one by one, spread evenly."), ("Interval = period / rows", "Divide the refresh period by the number of rows.")],
            f"Every {t:.3g} µs", "Why does refresh cost performance?", question="Interval = ?")
    rw = [("mem_rw_ssd", "SSD flash", "Your SSD keeps data with the power off. How does a flash cell remember?",
           {"kind": "blocks", "items": [{"label": "Control gate", "at": 0}, {"label": "Floating gate", "sub": "trapped electrons = bit", "at": 1}, {"label": "Oxide", "sub": "insulates for years", "at": 1}, {"label": "Channel", "at": 2}]},
           [("A MOSFET with an extra floating gate", "A flash cell is a MOSFET with an extra floating gate, fully surrounded by oxide."), ("Trapped electrons shift the threshold", "Electrons pushed in by tunnelling stay trapped for years and shift the threshold voltage. That's the bit.")],
           "Charge trapped on a floating gate", "Why does flash wear out after many writes?"),
          ("mem_rw_rom", "ROM vs EEPROM vs Flash", "Your TV remote's code, your BIOS, your photos: which memory stores each?",
           {"kind": "table", "head": ["Type", "Rewrite?", "Use"], "rows": [["Mask ROM", "never", "remote, toys"], ["EEPROM", "byte by byte", "settings"], ["Flash", "block erase", "BIOS, SSD, photos"]], "row_at": [0, 1, 2]},
           [("Mask ROM: written at the factory", "Mask ROM is wired at the factory, cheapest in millions."), ("EEPROM: bytes; Flash: big blocks", "EEPROM rewrites single bytes, for settings. Flash erases whole blocks, which makes it dense and cheap.")],
           "ROM, EEPROM, Flash", "What does 'non-volatile' mean?"),
          ("mem_rw_hier", "Memory hierarchy", "Registers, cache, RAM, SSD: why does a computer need 4 kinds of memory?",
           {"kind": "bars", "log": True, "items": [{"label": "Register", "v": 0.3, "txt": "0.3 ns", "at": 0}, {"label": "L1 cache", "v": 1, "txt": "1 ns", "at": 0}, {"label": "DRAM", "v": 80, "txt": "80 ns", "at": 1}, {"label": "SSD", "v": 80000, "txt": "80 µs", "at": 2, "color": "#ff5d5d"}]},
           [("Fast memory is small and expensive", "Fast memory is expensive and small. Cheap memory is big and slow."), ("Keep what you use often close", "So the CPU keeps what it's using right now in registers and cache, the rest in RAM and storage.")],
           "Speed vs cost vs size trade-off", "What is 'locality of reference'?")]
    for id, topic, hook, v, ex, ans, cta in rw:
        add(id, "memory", "real", topic, hook, v, ex, ans, cta, puzzle=False)
