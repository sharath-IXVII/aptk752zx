"""Tiny helpers for building animated 'scene' visuals (drawn devices + moving waveforms)."""


def scene(*items):
    out = []
    for it in items:
        if isinstance(it, list):
            out += it
        elif it:
            out.append(it)
    return {"kind": "scene", "items": out}


def I(o, x, y, **k):            # drawn device / symbol
    return {"o": o, "x": x, "y": y, **k}


def sig(a, b, **k):             # travelling waveform from a to b
    return {"o": "sig", "from": list(a), "to": list(b), **k}


def scope(x, y, **k):           # oscilloscope screen
    return {"o": "scope", "x": x, "y": y, **k}


def radio(x, y, **k):           # radio waves leaving an antenna
    return {"o": "radio", "from": [x, y], **k}


def flow(path, **k):            # packets / charges moving along a path
    return {"o": "flow", "path": [list(p) for p in path], **k}


def txt(x, y, t, **k):
    return {"o": "txt", "x": x, "y": y, "t": t, **k}


def big(t, x=500, y=450, **k):  # result tag that pops in
    return {"o": "big", "x": x, "y": y, "t": t, **k}


def arrow(a, b, **k):
    return {"o": "arrow", "from": list(a), "to": list(b), **k}


def line(*pts, **k):
    return {"o": "line", "pts": [list(p) for p in pts], **k}


def box(x, y, w, h, **k):
    return {"o": "box", "x": x, "y": y, "w": w, "h": h, **k}


def sub(v, x=0, y=0, w=1000, h=900, **k):   # embed another visual kind (constellation, plot, table ...)
    return {"o": "vis", "v": v, "x": x, "y": y, "w": w, "h": h, **k}


def noise(x, y, w, h, **k):
    return {"o": "noise", "x": x, "y": y, "w": w, "h": h, **k}
