"""Build state/ece_feed_queue.json: every ECE Short script, checked and interleaved by subject.
  python -m tools.ece_queue.build            (writes the queue, prints counts)
Answers are computed in each subject module; this script re-checks structure, uniqueness and length."""
import importlib, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path
from . import core

MODULES = ["digital", "analog", "network", "comm", "micro", "memory", "cprog", "vlsi", "signals", "control", "power", "em", "extra"]


def main(out="state/ece_feed_queue.json", target=730):
    for m in MODULES:
        importlib.import_module(f"tools.ece_queue.{m}").run()
    q = core.QUEUE
    from .pictures import apply
    print('pictures:', apply(q))
    for e in q:
        e['visual'] = core.clean(e['visual'])
    ids = Counter(x["id"] for x in q); dup = [k for k, v in ids.items() if v > 1]
    hooks = Counter(x["beats"][0]["show"] for x in q); duph = [k for k, v in hooks.items() if v > 1]
    assert not dup, f"duplicate ids {dup}"; assert not duph, f"duplicate hooks {duph}"
    for x in q:
        assert x["beats"][-1]["role"] == "cta" and x["beats"][-2]["role"] == "answer"
        assert x["visual"].get("kind"), x["id"]
    # interleave: round-robin over subjects (shuffled inside each subject, seeded) so neighbours differ
    rng = random.Random(2026); by = defaultdict(list)
    for x in q:
        by[x["subject"]].append(x)
    for v in by.values():
        rng.shuffle(v)
    order, subs = [], list(by)
    while any(by.values()):
        rng.shuffle(subs)
        for s in subs:
            if by[s]:
                order.append(by[s].pop())
    print({s: c for s, c in Counter(x["subject"] for x in q).items()}, "total", len(q))
    if len(order) < target:
        print(f"WARNING: only {len(order)} scripts, target {target}", file=sys.stderr)
    Path(out).write_text(json.dumps(order, ensure_ascii=False, indent=0))
    return order


if __name__ == "__main__":
    main(*sys.argv[1:2])
