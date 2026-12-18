import os
"""ECE Shorts feed: 2 new vertical Shorts a day from state/ece_feed_queue.json (731 pre-written scripts).
Each Short is rendered fresh by the EceShort composition in gptk755blend (9:16, its own script and
animation); nothing is cut from the long videos.

  python -m pipeline.ece_feed next N              JSON list of the next N ids not yet uploaded
  python -m pipeline.ece_feed sample N            JSON list of N varied ids for owner review (first unused per subject)
  python -m pipeline.ece_feed make ID out.json    writes the episode JSON for the renderer
  python -m pipeline.ece_feed upload ID ep.json video.mp4 [--private]
        public: scheduled at the next free ECE_SHORT_TIMES slot (IST); --private: sample for review,
        recorded under "samples" so the real feed still publishes it later.
state/ece_feed.json remembers every upload, so nothing repeats."""
import datetime as dt, json, os, sys
from pathlib import Path

QUEUE = Path("state/ece_feed_queue.json"); STATE = Path("state/ece_feed.json")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"done": {}, "samples": {}, "last_slot": None}


def queue():
    return json.loads(QUEUE.read_text())


def slot(state) -> dt.datetime:
    times = [tuple(map(int, t.split(":"))) for t in (os.getenv("ECE_SHORT_TIMES") or "09:00,20:00").split(",")]
    after = dt.datetime.now(IST) + dt.timedelta(minutes=30)
    if state.get("last_slot"):
        after = max(after, dt.datetime.fromisoformat(state["last_slot"]) + dt.timedelta(minutes=1))
    day = after.date()
    while True:
        for hh, mm in times:
            s = dt.datetime.combine(day, dt.time(hh, mm), IST)
            if s >= after:
                return s
        day += dt.timedelta(days=1)


def upload(key: str, ep_path: Path, video: Path, private: bool) -> None:
    from pipeline import youtube_upload as yt
    state = load(); ep = json.loads(ep_path.read_text()); meta = dict(ep["yt"])
    if private:
        os.environ["YT_PRIVACY"] = "private"
        vid = yt.upload(video, None, meta)
        state.setdefault("samples", {})[key] = {"id": vid, "at": dt.datetime.now(IST).isoformat()}
        print(f"PRIVATE sample https://youtu.be/{vid}  {meta['title']}")
    else:
        os.environ["YT_PRIVACY"] = "public"
        when = slot(state)
        vid = yt.upload(video, None, meta, publish_at=when)
        state["done"][key] = {"id": vid, "publish": when.isoformat()}; state["last_slot"] = when.isoformat()
        print(f"https://youtu.be/{vid} public at {when:%Y-%m-%d %H:%M} IST  {meta['title']}")
    STATE.write_text(json.dumps(state, indent=1))


def reels() -> None:
    """Instagram cannot schedule: post each Short as a Reel once its YouTube publish time has passed.
    The MP4 comes from the release ece-shorts. Any error is printed and retried next run."""
    import subprocess
    from pipeline import social
    if not social._enabled():
        print("No Instagram secrets - skipping Reels"); return
    state = load(); now = dt.datetime.now(IST); q = {x["id"]: x for x in queue()}
    posted, limit = 0, int(os.getenv("REELS_PER_RUN", "2"))  # don't flood Instagram with the backlog
    for key, rec in state["done"].items():
        if posted >= limit:
            break
        if rec.get("ig") or dt.datetime.fromisoformat(rec["publish"]) > now + dt.timedelta(minutes=5):
            continue
        posted += 1  # count every attempt, so one run never blocks for hours
        print(f"Reel {key}: uploading", flush=True)
        f = Path("".join(c if c.isalnum() or c in "_-" else "_" for c in key) + ".mp4")
        try:
            subprocess.run(["gh", "release", "download", os.getenv("TAG", "ece-shorts"), "-p", f.name, "--clobber"], check=True)
            meta = q[key]["yt"]; title = meta["title"].replace(" #shorts", "")
            caption = f"{title}\n\nComment your answer! 👇\nFull Shorts on YouTube: GetYr ECE\n\n#ece #electronics #engineering #gate #placements #reels"
            ready = social._ig_ready(f)
            try:  # direct upload first; Instagram often rejects it (ProcessingFailedError)
                if not os.getenv("IG_ACCESS_TOKEN"):
                    raise RuntimeError("no Instagram Login token")
                rec["ig"] = social._instagram_upload(ready, caption)
            except Exception as exc:  # noqa: BLE001 - backup: Instagram fetches a temporary public link
                print(f"direct upload failed ({exc}) - trying the public-link method")
                with social._PublicLink(ready) as url:
                    rec["ig"] = social._instagram(url, caption)
            print(f"Instagram Reel posted: {key}")
        except Exception as exc:  # noqa: BLE001 - retried next run
            print(f"::warning::Instagram Reel failed for {key}: {exc}")
        finally:
            f.unlink(missing_ok=True)
        STATE.write_text(json.dumps(state, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "reels":
        reels(); sys.exit(0)
    if cmd == "next":
        done = load()["done"]
        print(json.dumps([x["id"] for x in queue() if x["id"] not in done][: int(sys.argv[2])]))
    elif cmd == "sample":
        st = load(); seen, out = set(), []
        for x in queue():  # one per subject, mixing puzzle and real-world, as varied as possible
            if x["id"] in st["done"] or x["subject"] in seen:
                continue
            want_real = len(out) % 2 == 1
            if ("_rw_" in x["id"]) == want_real:
                seen.add(x["subject"]); out.append(x["id"])
            if len(out) == int(sys.argv[2]):
                break
        print(json.dumps(out))
    elif cmd == "batches":  # split the whole queue into N render batches (JSON list of comma-joined ids)
        only = [a for a in os.environ.get("ONLY", "").split(",") if a]
        ids = [x["id"] for x in queue() if not only or x["id"] in only]; n = min(int(sys.argv[2]), max(1, len(ids)))
        print(json.dumps([",".join(ids[i::n]) for i in range(n)]))
    elif cmd == "make":
        ep = next(x for x in queue() if x["id"] == sys.argv[2])
        Path(sys.argv[3]).write_text(json.dumps(ep, ensure_ascii=False))
    elif cmd == "upload":
        upload(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]), "--private" in sys.argv)
