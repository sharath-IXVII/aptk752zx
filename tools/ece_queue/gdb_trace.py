# gdb script: step through a program line by line and dump every frame's variables after each line
import gdb, json
out = []
gdb.execute("set pagination off"); gdb.execute("break main"); gdb.execute("run > /dev/null 2>&1")


def frame_vars(f):
    d = []; blk = f.block()
    while blk is not None:
        for s in blk:
            if s.is_variable or s.is_argument:
                try:
                    v = s.value(f); d.append([s.name, str(v), str(v.address).split()[0], str(v.type), v.type.sizeof, f.name()])
                except Exception:
                    pass
        if blk.function is not None:
            break
        blk = blk.superblock
    return d


def ours(f):
    try:
        st = f.find_sal().symtab
        return st is not None and st.filename.endswith("p.c")
    except Exception:
        return False


def snap():
    res = []; f = gdb.newest_frame()
    while f is not None:
        if f.name() in (None, "__libc_start_call_main", "__libc_start_main"):
            break
        if not ours(f):
            f = f.older(); continue
        res = frame_vars(f) + res if f.name() != "main" else res + frame_vars(f)
        if f.name() == "main":
            break
        f = f.older()
        while f is not None and not ours(f) and f.name() != "main":
            f = f.older()
    return res


for _ in range(400):
    try:
        f = gdb.selected_frame(); line = f.find_sal().line
    except gdb.error:
        break
    try:
        gdb.execute("step", to_string=True)
        g = gdb.selected_frame()
        n = 0
        while not ours(g) and g.name() not in (None, "__libc_start_call_main", "__libc_start_main", "exit") and n < 20:
            gdb.execute("finish", to_string=True); g = gdb.selected_frame(); n += 1
        if g.name() in (None, "__libc_start_call_main", "__libc_start_main", "exit"):
            break
        out.append([line, snap(), g.name()])
    except gdb.error:
        break
open(OUT, "w").write(json.dumps(out))
