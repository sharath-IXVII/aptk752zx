"""ECE Shorts: 2 a day for a year, cut from the full-course episodes (no Claude needed).
python -m pipeline.ece_shorts build <episodes_dir>              writes state/ece_shorts_queue.json (run once)
python -m pipeline.ece_shorts next <n>                          prints the next n queue keys not yet uploaded
python -m pipeline.ece_shorts make <key> <episodes_dir> <out>   writes a one-scene Short episode JSON
python -m pipeline.ece_shorts upload <key> <ep.json> <video>    uploads public #shorts at the next free slot
A key is "<course>/<file>.json#<scene index>". state/ece_shorts.json records every upload, so nothing repeats."""
import datetime as dt, json, os, re, sys
from pathlib import Path

QUEUE = Path("state/ece_shorts_queue.json"); STATE = Path("state/ece_shorts.json")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
COURSES = {"digfull": "Digital Electronics", "comfull": "Communication", "mpfull": "Microprocessors",
           "coafull": "Computer Architecture", "cfull": "C Programming", "vlsifull": "VLSI",
           "sigfull": "Signals and Systems", "netos": "Network Theory", "oneshot": "Analog Electronics"}
SKIP = {"lab-title", "lab-outro", "question", "cover", "outro", "title"}
MAX_WORDS = 135  # about 50 s of Kokoro speech, leaves room for the title and ending
load = lambda p, d: json.loads(p.read_text()) if p.exists() else d


def build(root: Path) -> None:
    per = {}
    for c in COURSES:
        keys = []
        for f in sorted((root / c).glob("*.json")):
            try:
                ep = json.loads(f.read_text())
            except Exception:
                continue
            if not isinstance(ep, dict):
                continue
            for i, s in enumerate(ep.get("scenes", [])):
                if s.get("type") not in SKIP and len(s.get("narration", "").split()) >= 35:
                    keys.append(f"{c}/{f.name}#{i}")
        per[c] = keys
    q, i = [], 0  # round-robin across courses so consecutive Shorts change subject
    while any(i < len(v) for v in per.values()):
        q += [v[i] for v in per.values() if i < len(v)]; i += 1
    old = load(QUEUE, [])
    q = old + [k for k in q if k not in set(old)]  # never reorder what is already queued
    QUEUE.parent.mkdir(exist_ok=True); QUEUE.write_text(json.dumps(q, indent=0))
    print(len(q), "Shorts queued", {c: len(v) for c, v in per.items()})


def trim(text: str) -> str:
    out = []
    for s in re.findall(r"[^.!?]+[.!?]+", text) or [text]:
        if len(" ".join(out + [s]).split()) > MAX_WORDS and out:
            break
        out.append(s.strip())
    return " ".join(out)


def make(key: str, root: Path, out: Path) -> None:
    path, idx = key.split("#"); course = path.split("/")[0]
    ep = json.loads((root / path).read_text()); s = dict(ep["scenes"][int(idx)])
    topic = s.get("chapter") or s.get("title") or ep.get("title", "")
    s["narration"] = trim(s["narration"])
    subject = COURSES[course]; numerical = s.get("type") == "numerical" and bool(s.get("given"))
    hook = f"{subject} in 60 seconds: {topic}." if not numerical else f"Can you solve this {subject} question? {topic}."
    title = (f"{topic} | {subject} {'Numerical' if numerical else 'Explained'} #shorts")
    if len(title) > 100:
        title = f"{topic[:100 - len(subject) - 12].rstrip()} | {subject} #shorts"
    short = {k: ep[k] for k in ("style", "theme", "badge", "engine", "kokoro_voice", "speed", "tag", "plain_titles") if k in ep}
    short.update({"title": topic, "cover": topic, "scenes": [s], "short_scenes": [
        {"type": "lab-title", "chapter": topic, "kicker": f"{subject.upper()} · ECE SHORTS", "title": topic.upper()[:48],
         "subtitle": "Numerical" if numerical else "From zero", "narration": hook},
        s,
        {"type": "lab-outro", "title": topic.upper()[:40], "lines": [], "cta": "Full course on our channel",
         "narration": f"Follow for a new E C E concept every day. The full {subject} course is on our channel."}],
        "yt": {"title": title,
               "description": f"{topic} — {subject} for ECE students, explained from zero in under a minute.\n"
                              f"Full {subject} course on our channel.\n#shorts #ECE #{subject.replace(' ', '')} #engineering #placements",
               "tags": ["shorts", "ece", subject.lower(), topic.lower()[:60], "engineering", "placement preparation"]}})
    out.write_text(json.dumps(short, indent=1)); print(title)


def slot(state) -> dt.datetime:
    times = [tuple(map(int, t.split(":"))) for t in (os.getenv("SHORT_TIMES") or "11:00,18:30").split(",")]
    after = dt.datetime.now(IST) + dt.timedelta(minutes=40)
    if state.get("last_slot"):
        after = max(after, dt.datetime.fromisoformat(state["last_slot"]) + dt.timedelta(minutes=1))
    day = after.date()
    while True:
        for hh, mm in times:
            s = dt.datetime.combine(day, dt.time(hh, mm), IST)
            if s >= after:
                return s
        day += dt.timedelta(days=1)


def upload(key: str, ep_path: Path, video: Path) -> None:
    from pipeline import youtube_upload as yt
    state = load(STATE, {"done": {}, "last_slot": None}); meta = json.loads(ep_path.read_text())["yt"]
    os.environ["YT_PRIVACY"] = "public"
    when = slot(state)
    vid = yt.upload(video, None, meta, publish_at=when)
    state["done"][key] = {"id": vid, "publish": when.isoformat(), "title": meta["title"]}; state["last_slot"] = when.isoformat()
    STATE.parent.mkdir(exist_ok=True); STATE.write_text(json.dumps(state, indent=1))
    print(f"https://youtu.be/{vid} publish={when.isoformat()}")


if __name__ == "__main__":
    import logging; logging.basicConfig(level=logging.INFO)
    cmd = sys.argv[1]
    if cmd == "build":
        build(Path(sys.argv[2]))
    elif cmd == "next":
        done = load(STATE, {"done": {}})["done"]
        print(json.dumps([k for k in load(QUEUE, []) if k not in done][: int(sys.argv[2])]))
    elif cmd == "make":
        make(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]))
    else:
        upload(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]))
