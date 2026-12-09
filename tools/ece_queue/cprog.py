"""C output puzzles. Every program here is well-defined C (no undefined behaviour), and build.py
compiles and runs each one with gcc to check the printed answer."""
import shutil, subprocess, tempfile, os
from .core import add

PROGRAMS = []   # (id, level, topic, hook, lines, output, explain, cta)


def P(id, level, topic, hook, body, out, explain, cta, pre=()):
    lines = ["#include <stdio.h>"] + list(pre) + ["int main() {"] + ["  " + l for l in body] + ["}"]
    PROGRAMS.append((id, level, topic, hook, lines, out, explain, cta))


def gen():
    for a, b in [(7, 2), (-7, 2), (9, 4), (1, 3), (17, 5)]:
        P(f"c_div_{a}_{b}".replace("-", "m"), "y1", "Integer division", f"What does this print? {a} / {b} in C.",
          [f"int a = {a}, b = {b};", 'printf("%d %d", a / b, a % b);'], f"{int(a / b)} {a - b * int(a / b)}",
          [("int / int → int, truncated toward 0", "Both are integers, so C does integer division and truncates toward zero."), ("% gives the remainder with the sign of a", "The percent operator gives the remainder. a equals b times quotient plus remainder.")],
          "What changes if a is a float?")
    for v in [255, 200, 127]:
        P(f"c_uchar_{v}", "y2", "unsigned char overflow", f"unsigned char x = {v}; x = x + 1; What's x?",
          [f"unsigned char x = {v};", "x = x + 1;", 'printf("%d", x);'], str((v + 1) % 256),
          [("unsigned char holds 0 … 255", "An unsigned char has 8 bits: zero to 255."), ("Unsigned wraps modulo 256", "Unsigned arithmetic wraps around modulo 256. This is well-defined in C.")],
          "What about signed char 127 + 1?")
    for a, b in [(5, 3), (12, 10), (6, 9), (15, 1)]:
        P(f"c_bit_{a}_{b}", "y1", "Bitwise operators", f"printf(\"%d %d %d\", {a} & {b}, {a} | {b}, {a} ^ {b}); Output?",
          [f"int x = {a}, y = {b};", 'printf("%d %d %d",', '       x & y, x | y, x ^ y);'], f"{a & b} {a | b} {a ^ b}",
          [(f"{a} = {a:04b}, {b} = {b:04b}", f"Write them in binary: {a:04b} and {b:04b}."), ("&: both 1 · |: either · ^: different", "AND needs both ones, OR either, XOR keeps bits that differ.")],
          f"What is {a} << 2?")
    for n in [3, 4, 5, 1]:
        P(f"c_shift_{n}", "y1", "Shift operators", f"What is 1 << {n} and 100 >> {n} in C?",
          ["int x = 1, y = 100;", f"int a = x << {n};", f"int b = y >> {n};", 'printf("%d %d", a, b);'], f"{1 << n} {100 >> n}",
          [("<< n multiplies by 2ⁿ", f"Shifting left by {n} multiplies by two to the {n}."), (">> n divides by 2ⁿ, drops the fraction", "Shifting right divides, dropping the remainder.")],
          "Why do embedded engineers love shifts?")
    for n in [5, 10, 0, 3]:
        cnt = sum(1 for i in range(0, n, 2))
        P(f"c_loop_{n}", "y1", "Loop count", f"How many times does this print 'hi'? (n = {n})",
          [f"int n = {n}, c = 0;", "for (int i = 0; i < n; i += 2)", "  c++;", 'printf("%d", c);'], str(cnt),
          [("i = 0, 2, 4 … while i < n", f"i starts at zero and goes up by two while it's less than {n}."), ("Count the values", "Count them.")],
          "Change < to <=. Now?")
    for n in [5, 4, 6]:
        f = 1
        for i in range(2, n + 1): f *= i
        P(f"c_fact_{n}", "y2", "Recursion", f"Recursive function: f({n}) = ? where f(n) = n * f(n-1), f(1) = 1",
          [f"int r = f({n});", 'printf("%d", r);'], str(f),
          [("Each call waits for the smaller one", "Each call waits for f of n minus one, until n is one."), ("Multiply on the way back", f"Then they multiply back up: that's {n} factorial.")],
          f"How many calls are on the stack at the deepest point?", pre=["int f(int n) {", "  return n <= 1 ? 1 : n * f(n - 1);", "}"])
    for k in [3, 5]:
        P(f"c_static_{k}", "y2", "static variables", f"A function with a static counter is called {k} times. What does the last call print?",
          [f"for (int i = 1; i < {k}; i++) count();", 'printf("%d", count());'], str(k),
          [("static keeps its value between calls", "A static local is created once and keeps its value between calls."), (f"Increments each call", f"So after {k} calls it has counted to {k}.")],
          "What if c were not static?", pre=["int count(void) {", "  static int c = 0;", "  return ++c;", "}"])
    for x in [0, 5]:
        out = "B" if x == 0 else "A"
        P(f"c_short_{x}", "y2", "Short-circuit evaluation", f"int x = {x}; if (x != 0 && 10 / x > 1) printf(\"A\"); else printf(\"B\"); Output?",
          [f"int x = {x};", "if (x != 0 && 10 / x > 1)", '  printf("A");', "else", '  printf("B");'], out,
          [("&& stops at the first false", "With AND, if the left side is false, C never evaluates the right side."), ("So no divide-by-zero", "That's why x not equal zero comes first: it protects the division." if x == 0 else f"Here x is {x}, so 10 over {x} is {10 // x}, which is greater than one.")],
          "What if the order is swapped?")
    for v in [2, 3]:
        outs = {2: "23d", 3: "3d"}
        P(f"c_switch_{v}", "y2", "switch fall-through", f"switch({v}) with no breaks. What prints?",
          [f"int v = {v};", "switch (v) {", '  case 1: printf("1");', '  case 2: printf("2");', '  case 3: printf("3");', '  default: printf("d");', "}"], outs[v],
          [("Jump to the matching case", f"switch jumps to case {v}."), ("No break → falls through", "Without break, it keeps running every case below it, including default.")],
          "Where would you add break?")
    for i in [1, 3]:
        arr = [10, 20, 30, 40, 50]
        P(f"c_ptr_{i}", "y2", "Pointer arithmetic", f"int a[] = {{10,20,30,40,50}}; int *p = a; What is *(p + {i}) + 1?",
          ["int a[] = {10, 20, 30, 40, 50};", "int *p = a;", f'printf("%d", *(p + {i}) + 1);'], str(arr[i] + 1),
          [(f"p + {i} → a[{i}]", f"p plus {i} points to element {i}, not byte {i}. Pointer math counts in elements."), (f"*(p+{i}) = {arr[i]}, then + 1", "Dereference it, then add one.")],
          f"What is *p + {i}?")
    for a in [5, 10]:
        P(f"c_prepost_{a}", "y1", "Pre vs post increment", f"int a = {a}; int b = a++; int c = ++a; Print a, b, c.",
          [f"int a = {a};", "int b = a++;", "int c = ++a;", 'printf("%d %d %d", a, b, c);'], f"{a + 2} {a} {a + 2}",
          [("a++ gives the OLD value, then adds", f"b gets the old value {a}, then a becomes {a + 1}."), ("++a adds FIRST", f"++a makes a {a + 2} first, and c gets {a + 2}.")],
          "Why is a = a++ a bad idea?")
    for n in [6, 10, 1]:
        c = bin(n).count("1")
        P(f"c_popcount_{n}", "y2", "Counting set bits", f"What does this print for n = {n}? (n &= n - 1 trick)",
          [f"int n = {n}, c = 0;", "while (n) { n &= n - 1; c++; }", 'printf("%d", c);'], str(c),
          [("n & (n−1) clears the lowest 1 bit", "n and n minus one clears the lowest set bit every time."), (f"{n} = {n:b}", f"{n} in binary is {' '.join(f'{n:b}')}. Count the ones.")],
          "What does n & (n − 1) == 0 test?")
    for a, b in [(48, 18), (17, 5), (100, 75)]:
        import math as _m
        P(f"c_gcd_{a}_{b}", "y2", "Euclid's GCD loop", f"Euclid's loop with a = {a}, b = {b}. What prints?",
          [f"int a = {a}, b = {b};", "while (b) {", "  int t = a % b;", "  a = b; b = t;", "}", 'printf("%d", a);'], str(_m.gcd(a, b)),
          [("Replace (a, b) by (b, a % b)", "Each step replaces a, b with b and a mod b."), ("Stops when b = 0", "When b hits zero, a is the greatest common divisor.")],
          "How many loop iterations did it take?")
    P("c_array_sum", "y1", "Array loop", "int a[5] = {1, 2, 3}; Sum of all 5 elements?",
      ["int a[5] = {1, 2, 3};", "int s = 0;", "for (int i = 0; i < 5; i++) s += a[i];", 'printf("%d", s);'], "6",
      [("Missing initializers become 0", "When you initialize only part of an array, the rest are set to zero."), ("1 + 2 + 3 + 0 + 0", "So the sum is one plus two plus three.")], "What if a[5] were not initialized at all?")
    P("c_comma", "y3", "Comma operator", "int x = (1, 2, 3); printf(\"%d\", x); Output?",
      ["int x = (1, 2, 3);", 'printf("%d", x);'], "3",
      [("Comma operator evaluates left to right", "Inside parentheses, the comma is an operator. It evaluates each part left to right."), ("Value = the last one", "The result is the last value.")], "What is int y = 1, 2; ?")
    P("c_sizeof_arr", "y2", "sizeof an array", "char s[] = \"GATE\"; printf(\"%zu\", sizeof(s)); Output?",
      ['char s[] = "GATE";', 'printf("%zu", sizeof(s));'], "5",
      [("4 letters + the hidden '\\0'", "A string literal ends with a hidden null character."), ("sizeof counts all bytes", "So the array holds five chars, and sizeof a char is always one.")], "What does strlen(s) return?")
    P("c_ternary", "y1", "Ternary operator", "int x = 7; printf(\"%s\", x % 2 ? \"odd\" : \"even\"); Output?",
      ["int x = 7;", 'printf("%s", x % 2 ? "odd" : "even");'], "odd",
      [("x % 2 = 1 → true", "Seven mod two is one, and any non-zero value is true in C."), ("? picks the first option", "So the ternary picks the first string.")], "Rewrite it with if-else.")
    P("c_char_math", "y1", "char arithmetic", "printf(\"%c\", 'A' + 2); Output?", ["char c = 'A';", "c = c + 2;", 'printf("%c", c);'], "C",
      [("chars are small integers", "In C a char is just a number: A is 65 in ASCII."), ("65 + 2 = 67 = 'C'", "65 plus two is 67, printed as a character.")], "What does 'a' - 'A' give?")
    P("c_while_sum", "y1", "while loop", "int i = 1, s = 0; while (i <= 4) { s += i; i++; } printf(\"%d\", s);",
      ["int i = 1, s = 0;", "while (i <= 4) {", "  s += i;", "  i++;", "}", 'printf("%d", s);'], "10",
      [("Adds 1 + 2 + 3 + 4", "The loop adds one, two, three and four."), ("Stops when i = 5", "It stops when i reaches five.")], "Change it to do-while with i = 5. Output?")
    P("c_float_eq", "y3", "float comparison", "float x = 0.1; if (x == 0.1) printf(\"yes\"); else printf(\"no\"); Output?",
      ["float x = 0.1;", 'if (x == 0.1) printf("yes");', 'else printf("no");'], "no",
      [("0.1 can't be stored exactly in binary", "0.1 has no exact binary form. As a float it's rounded to 24 bits."), ("0.1 alone is a double", "But the literal 0.1 is a double, rounded to 53 bits. They differ, so the comparison is false.")],
      "How should you compare floats?")
    P("c_macro", "y3", "Macro pitfall", "#define SQ(x) x*x … printf(\"%d\", SQ(2+3)); Output?",
      ["int r = SQ(2+3);", 'printf("%d", r);'], "11",
      [("Macros paste text, not values", "A macro just pastes text. SQ of two plus three becomes two plus three times two plus three."), ("2 + 3×2 + 3 = 11", "Multiplication first: two plus six plus three.")], "Fix the macro.", pre=["#define SQ(x) x*x"])


def _short(a):
    a = str(a).split()[0]
    return "0x…" + a[-4:] if a.startswith("0x") and len(a) > 6 else a


def trace(lines):
    """run the program under gdb; returns [(shown_line_index, [[name, value, addr, type, size], ...]), ...]"""
    import json, os, subprocess, tempfile
    d = tempfile.mkdtemp(); src = os.path.join(d, "p.c"); exe = os.path.join(d, "p"); js = os.path.join(d, "t.json")
    open(src, "w").write("\n".join(lines) + "\n")
    subprocess.run(["gcc", "-g", "-O0", src, "-o", exe], check=True, capture_output=True)
    here = os.path.join(os.path.dirname(__file__), "gdb_trace.py")
    subprocess.run(["gdb", "-q", "-batch", "-ex", f"python OUT={js!r}", "-x", here, exe], capture_output=True, timeout=60)
    return [(ln - 2, snap) for ln, snap in json.load(open(js))]


def cells(snap, seen, prev):
    out = []
    for name, val, addr, typ, size, fn in snap or []:
        label = name if fn == "main" else f"{fn}: {name}"
        static = not addr.startswith("0x7ff")
        if static:
            label = f"static {name}"
        if name not in seen:
            continue
        if not addr.startswith("0x"):
            continue
        if val == "?":
            out.append({"n": label, "v": "?", "a": _short(addr), "t": typ, "ch": False, "s": static}); continue
        if val.startswith("{"):
            parts = [x.strip() for x in val.strip("{}").split(",")]; base = int(addr, 16); es = size // max(1, len(parts))
            for k, pv in enumerate(parts[:8]):
                nm = f"{label}[{k}]"; out.append({"n": nm, "v": pv, "a": _short(hex(base + k * es)), "t": typ.split()[0], "ch": prev.get(nm) not in (None, pv)})
            continue
        v = val.split(" <")[0]
        if "unsigned char" in typ:
            v = v.split()[0]
        if v.startswith("0x"):
            tgt = [n for n, _, a, *_ in snap if a == v.split()[0]]
            v = ("→ " + tgt[0]) if tgt else _short(v)
        out.append({"n": label, "v": v, "a": _short(addr), "t": typ, "ch": prev.get(label) not in (None, v), "s": static})
    return out


def memory(lines, hl, nsteps):
    """RAM contents shown at each step: real values from gdb, '?' for variables not yet given a value."""
    import json, os, subprocess, tempfile, re
    d = tempfile.mkdtemp(); src = os.path.join(d, "p.c"); exe = os.path.join(d, "p"); js = os.path.join(d, "t.json")
    open(src, "w").write("\n".join(lines) + "\n")
    subprocess.run(["gcc", "-g", "-O0", src, "-o", exe], check=True, capture_output=True)
    subprocess.run(["gdb", "-q", "-batch", "-ex", f"python OUT={js!r}", "-x", os.path.join(os.path.dirname(__file__), "gdb_trace.py"), exe], capture_output=True, timeout=60)
    tr = [(ln - 2, sp, fn) for ln, sp, fn in json.load(open(js))]
    shown = [l for l in lines if not l.startswith("#include")]
    init = set(); states = []          # (line index just executed, cells) for every step of execution
    statics = {}
    for idx, sp, fn in tr:
        src_l = shown[idx] if 0 <= idx < len(shown) else ""
        if fn == "main":                # the line has fully run: variables named on it now hold real values
            for x in sp:
                if x[5] == "main" and re.search(r"\b" + re.escape(x[0]) + r"\b", src_l):
                    init.add(x[0])
        for x in sp:
            if not x[2].startswith("0x7ff"):
                statics[x[0]] = x
        vis = [x for x in sp if x[5] != "main" and x[2].startswith("0x7ff")] + [x for x in sp if x[5] == "main"]
        rows = []
        for x in vis:
            if x[5] == "main" and x[0] not in init:
                x = [x[0], "?", *x[2:]]
            rows.append(x)
        states.append((idx, rows + [x for x in statics.values() if x not in rows]))

    def cellify(rows, prev):
        return cells(rows, {r[0] for r in rows}, prev)

    mem = {"0": []}; prev = {}; pos = 0
    for k in range(1, nsteps + 1):
        tgt = max(hl.get(str(k), [-1]))
        j = next((i for i in range(pos, len(states)) if states[i][0] == tgt), None)
        if j is None:
            j = next((i for i in range(pos, len(states)) if states[i][0] in hl.get(str(k), [])), None)
        if j is None:
            j = pos if pos < len(states) else None
        if j is None:
            mem[str(k)] = mem[str(k - 1)]; continue
        if k == nsteps:                 # last explain step: show the moment the most frames are alive (recursion), else the last time this line ran
            js_ = [i for i in range(pos, len(states)) if states[i][0] in hl.get(str(k), [])]
            j = max(js_, key=lambda i: (len(states[i][1]), i))
        pos = j + 1
        c = cellify(states[j][1], prev); prev = {x["n"]: x["v"] for x in c}; mem[str(k)] = c
    rec = [i for i in range(len(states)) if sum(1 for r in states[i][1] if r[5] != "main" and r[2].startswith("0x7ff")) > 1]
    if rec:                             # recursion: the step that makes the call shows every frame stacked up
        deep = max(rec, key=lambda i: len(states[i][1]))
        kk = next((k for k in range(1, nsteps + 1) if states[deep][0] in hl.get(str(k), [])), 1)
        mem[str(kk)] = cellify(states[deep][1], {})
    last_main = next((s for i, s in reversed(states) if s and all(r[5] == "main" or not r[2].startswith("0x7ff") for r in s)), states[-1][1] if states else [])
    mem[str(nsteps + 1)] = cellify(last_main, prev)
    return mem


def run():
    gen()
    for id, level, topic, hook, lines, out, ex, cta in PROGRAMS:
        hl = {str(i + 1): [] for i in range(len(ex))}
        start = lines.index("int main() {"); body = [i - 1 for i in range(start + 1, len(lines) - 1)]
        for k in range(len(ex)):
            hl[str(k + 1)] = body[k * len(body) // max(1, len(ex)): (k + 1) * len(body) // max(1, len(ex))] or body
        shown = [l for l in lines if not l.startswith("#include")]
        add(id, "c", level, topic, hook if len(hook) <= 110 else topic + ": what does it print?",
            {"kind": "cmem", "lines": shown, "hl": hl, "out": out, "out_at": len(ex) + 1, "mem": memory(lines, hl, len(ex))},
            [(a, b) for a, b in ex], f"Output: {out}", cta, question="Output?", answer_say=f"It prints {' '.join(out) if len(out) <= 3 else out}.")


def verify():
    """Compile and run every program; return list of mismatches (empty = all correct)."""
    if not PROGRAMS:
        gen()
    cc = shutil.which("gcc") or shutil.which("cc")
    if not cc:
        return ["no C compiler"]
    bad = []
    with tempfile.TemporaryDirectory() as d:
        for p in PROGRAMS:
            id, lines, out = p[0], p[4], p[5]
            fn = os.path.join(d, id + ".c"); open(fn, "w").write("\n".join(lines) + "\n")
            r = subprocess.run([cc, "-std=c11", "-w", "-o", fn[:-2], fn], capture_output=True, text=True)
            if r.returncode:
                bad.append(f"{id}: compile error {r.stderr[:200]}"); continue
            got = subprocess.run([fn[:-2]], capture_output=True, text=True).stdout
            if got != out:
                bad.append(f"{id}: expected {out!r} got {got!r}")
    return bad
