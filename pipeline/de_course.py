"""Digital Electronics playlist: finished lessons and Shorts of sharath11yr/gptk755blend -> YouTube and Instagram.

  python -m pipeline.de_course course     upload the next finished lessons at LESSON_TIMES (IST): first the whole Analog playlist, then the rest of Digital
                                          (the owner swapped them on 31 December 2026: Digital waits after lesson 16 until every Analog lesson is uploaded)
  python -m pipeline.de_course gate       the same for the playlist of solved GATE questions, one a day at GATE_TIMES (IST)
  python -m pipeline.de_course shorts     upload the next finished Shorts of lessons that are already scheduled, at SHORT_TIMES (IST)
  python -m pipeline.de_course reels      post every Short whose YouTube time has passed to Instagram (Instagram cannot schedule)
  python -m pipeline.de_course facebook   the same for the Facebook page (META_PAGE_ID, META_PAGE_TOKEN); without them it does nothing
  python -m pipeline.de_course report     what is scheduled

A lesson lives in the release course-<ep> (mp4, thumb.jpg, info.json, video.key; the key is written last, after all checks).
The Shorts of a lesson live in the release shorts-<ep> (<id>.mp4 and shorts.json; written after all checks).
state/de_course.json remembers everything, so nothing is uploaded twice. HOLD=1 (or "hold": true in the state) stops all uploads."""
import datetime as dt, hashlib, json, os, subprocess, sys
from pathlib import Path
from zoneinfo import ZoneInfo

STATE = Path("state/de_course.json"); SRC = "sharath11yr/gptk755blend"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
LEAD = dt.timedelta(hours=float(os.getenv("LEAD_HOURS") or 5))  # time left to look at a video before it is public


def load(): return json.loads(STATE.read_text()) if STATE.exists() else {"hold": False, "lessons": {}, "shorts": {}}
def save(s): STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False))


def fresh():
    """the newest list from GitHub must be the one we work with, else videos are uploaded twice (25 December 2026)"""
    r = subprocess.run("git fetch -q origin main && git show origin/main:state/de_course.json", shell=True, capture_output=True, text=True)
    if r.returncode: print("::error::cannot read the newest list, so nothing is uploaded"); sys.exit(1)
    new, old = json.loads(r.stdout), load(); miss = [k for g in ("lessons", "analog", "shorts", "gate", "gate_shorts", "films") for k, v in new.get(g, {}).items() if old.get(g, {}).get(k, {}).get("id") != v["id"] or (v.get("ig") and not old.get(g, {}).get(k, {}).get("ig")) or (v.get("fb") and not old.get(g, {}).get(k, {}).get("fb"))]
    if miss: print(f"::error::this run has an old list (without {miss}), so nothing is uploaded"); sys.exit(1)


def fetch(tag, name, dest="dl") -> Path | None:
    Path(dest).mkdir(exist_ok=True); f = Path(dest) / name
    r = subprocess.run(["gh", "release", "download", tag, "-R", SRC, "-p", name, "-D", dest, "--clobber"], capture_output=True, text=True)
    return f if r.returncode == 0 and f.exists() else None


def wanted(ep) -> str:  # the fingerprint of the lesson as it is written now (the same as videokey in course_queue.py); an older video is never uploaded
    d = json.loads(subprocess.run(["gh", "api", f"repos/{SRC}/contents/studio/explainer/episodes/course/{ep}.json", "-H", "Accept: application/vnd.github.raw"], check=True, capture_output=True, text=True).stdout)
    return hashlib.sha1(json.dumps([d["kokoro_voice"], d["speed"], d["beats"], d["sets"], d["chapters"], d.get("early")], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def slot(times: str, last: str | None, not_before: dt.datetime | None = None) -> dt.datetime:
    ts = sorted(tuple(map(int, t.split(":"))) for t in times.split(",")); after = dt.datetime.now(IST) + LEAD
    if last: after = max(after, dt.datetime.fromisoformat(last) + dt.timedelta(minutes=1))
    if not_before: after = max(after, not_before)
    day = after.astimezone(IST).date()
    while True:
        for hh, mm in ts:
            s = dt.datetime.combine(day, dt.time(hh, mm), IST)
            if s >= after: return s
        day += dt.timedelta(days=1)


def today(items) -> int:  # uploads of the current YouTube day (its daily limit starts again at midnight in California)
    day = lambda t: t.astimezone(ZoneInfo("America/Los_Angeles")).date()
    return sum(day(dt.datetime.fromisoformat(v["uploaded"])) == day(dt.datetime.now(IST)) for v in items.values())


def seconds(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout or 0)


def lessons(kind="lessons", plan_file="publish.json", word="Lesson", per_day="LESSONS_PER_RUN_DAY", n_day=2, times="LESSON_TIMES", default="11:00,18:00", also=()):
    from pipeline import youtube_upload as yt
    st = load(); mine = st.setdefault(kind, {}); plan = json.loads(subprocess.run(["gh", "api", f"repos/{SRC}/contents/studio/explainer/episodes/course/{plan_file}", "-H", "Accept: application/vnd.github.raw"], check=True, capture_output=True, text=True).stdout)
    both = lambda: {**mine, **{k: v for g in also for k, v in st.get(g, {}).items()}}  # playlists that share the same places in the day
    for L in plan:
        ep = L["ep"]
        if ep in mine: continue
        if not L.get("ready"): print(f"{word} {L['n']} is not approved yet: {ep}"); return
        if today(both()) >= int(os.getenv(per_day) or n_day): print(f"enough {kind} uploaded today"); return
        f, key = fetch(f"course-{ep}", "info.json"), fetch(f"course-{ep}", "video.key")
        if not f or not key or not json.loads(f.read_text())["key"] == key.read_text().strip() == wanted(ep): print(f"{word} {L['n']} is not finished yet: {ep}"); return  # keep the order
        info = json.loads(f.read_text()); video, thumb = fetch(f"course-{ep}", f"{ep}.mp4"), fetch(f"course-{ep}", "thumb.jpg")
        if abs(seconds(video) - info["seconds"]) > 2: print(f"::error::{ep}: wrong length"); sys.exit(1)
        when = slot(os.getenv(times) or default, max((v["publish"] for v in both().values()), default=None))
        os.environ["YT_PRIVACY"] = "public"; vid = yt.upload(video, thumb, info, publish_at=when)
        mine[ep] = {"id": vid, "n": L["n"], "title": info["title"], "publish": when.isoformat(), "uploaded": dt.datetime.now(IST).isoformat(), "key": info["key"]}; save(st)  # first remember it, then the playlist
        yt.add_to_playlist(vid, info["playlist"]); print(f"{word} {L['n']} https://youtu.be/{vid} public at {when:%d %b %H:%M} IST: {info['title']}"); video.unlink()


def course():
    lessons("analog", "publish_analog.json", "Analog lesson", also=("lessons",))
    plan = json.loads(subprocess.run(["gh", "api", f"repos/{SRC}/contents/studio/explainer/episodes/course/publish_analog.json", "-H", "Accept: application/vnd.github.raw"], check=True, capture_output=True, text=True).stdout)
    left = [L["ep"] for L in plan if L["ep"] not in load().get("analog", {})]
    if left or not plan: print(f"Digital waits: {len(left)} Analog lessons are still to come"); return
    lessons(also=("analog",))


def gate(): lessons("gate", "publish_gate.json", "GATE question", "GATE_PER_RUN_DAY", 1, "GATE_TIMES", "20:00")  # one solved GATE question a day (approved by the owner on 25 December 2026)


def all_shorts(st): return {**st["shorts"], **st.get("gate_shorts", {}), **st.get("films", {})}  # the Shorts of the lessons and of the GATE questions (the same objects as in st)


def next_short(st, times, lib, mine="shorts", of="lessons"):
    """The next Short: always from the lesson with the fewest Shorts online, so a new lesson soon gets one, and the older ones fill the other places. lib remembers the shorts.json of this run."""
    used = lambda ep: sum(v["ep"] == ep for v in st[mine].values()); free = slot(times, max((v["publish"] for v in st[mine].values()), default=None)); late = None
    for ep, L in sorted(st.get(of, {}).items(), key=lambda x: (used(x[0]), x[1]["n"])):
        if ep not in lib: f = fetch(f"shorts-{ep}", "shorts.json"); lib[ep] = json.loads(f.read_text()) if f else []
        s = next((s for s in lib[ep] if s["id"] not in st[mine] and not s.get("bad")), None)
        if not s: continue
        if dt.datetime.fromisoformat(L["publish"]) <= free: return ep, L, s, free
        when = slot(times, free.isoformat(), dt.datetime.fromisoformat(L["publish"]))  # never before its lesson
        if not late or when < late[3]: late = (ep, L, s, when)
    return late


def shorts(mine="shorts", of="lessons", per_day="SHORTS_PER_RUN_DAY", n_day=3, times="SHORT_TIMES", default="08:30,13:30,20:30", word="Full lesson"):
    from pipeline import youtube_upload as yt
    st = load(); st.setdefault(mine, {}); room = int(os.getenv(per_day) or n_day) - today(st[mine]); times = os.getenv(times) or default; lib = {}
    while True:
        if room <= 0: print("enough Shorts uploaded today"); return
        n = next_short(st, times, lib, mine, of)
        if not n: print("no more finished Shorts"); return
        ep, L, s, when = n; video = fetch(f"shorts-{ep}", s["id"] + ".mp4")
        if not video or not 10 < seconds(video) <= 60: print(f"::warning::{s['id']}: not there or longer than 60 s"); s["bad"] = 1; continue
        meta = {"title": s["title"][:100], "description": f"{s['desc']}\n\n{word}: https://youtu.be/{L['id']}\n\n#shorts #digitalelectronics #electronics", "tags": s.get("tags", []) + ["digital electronics", "electronics", "shorts"]}
        os.environ["YT_PRIVACY"] = "public"; vid = yt.upload(video, None, meta, publish_at=when); room -= 1
        st[mine][s["id"]] = {"id": vid, "ep": ep, "title": s["title"], "desc": s["desc"], "publish": when.isoformat(), "uploaded": dt.datetime.now(IST).isoformat()}; save(st)
        print(f"Short {s['id']} https://youtu.be/{vid} public at {when:%d %b %H:%M} IST: {s['title']}"); video.unlink()


def gate_shorts(): shorts("gate_shorts", "gate", "GATE_SHORTS_PER_RUN_DAY", 1, "GATE_SHORT_TIMES", "16:00", "The question solved step by step")  # one Short of a GATE question a day (asked for by the owner on 25 December 2026)


FILM_TIMES = {"te": "08:30", "kn": "10:30", "hi": "12:30", "en": "14:30"}   # one cartoon film a day, every language at its own time (IST)


def films():
    """The cartoon films (howto/): one film a day in four languages, approved by the owner on 28 December 2026. howto/films.json = the checked films in their order."""
    import importlib; from pipeline import youtube_upload as yt
    st = load(); mine = st.setdefault("films", {}); sys.path.insert(0, "howto"); room = int(os.getenv("FILMS_PER_RUN_DAY") or 8) - today(mine)
    for key in json.loads(Path("howto/films.json").read_text()):
        meta = importlib.import_module(f"words_{key}").META
        for lang in FILM_TIMES:
            k = f"{key}_{lang}"
            if k in mine: continue
            if room <= 0: print("enough films uploaded today"); return
            video = fetch(f"film-{key}", f"{lang}.mp4")
            if not video or not 20 < seconds(video) <= 178: print(f"::error::film {k} is missing or has a wrong length"); sys.exit(1)
            title, desc, tags = meta[lang]; own = slot(FILM_TIMES[lang], max((v["publish"] for v in mine.values() if v["lang"] == lang), default=None))
            day = max((v["publish"][:10] for v in mine.values() if v["ep"] == key), default=""); own = max(own, dt.datetime.fromisoformat(f"{day}T{FILM_TIMES[lang]}:00+05:30")) if day else own   # all languages on one day, if it can still be done
            os.environ["YT_PRIVACY"] = "public"; vid = yt.upload(video, None, {"title": title[:100], "description": f"{desc}\n\n{tags}", "tags": [q.strip("#") for q in tags.split()], "lang": lang}, publish_at=own); room -= 1
            mine[k] = {"id": vid, "ep": key, "lang": lang, "title": title, "desc": desc, "tags": tags, "publish": own.isoformat(), "uploaded": dt.datetime.now(IST).isoformat()}; save(st)
            print(f"Film {k} https://youtu.be/{vid} public at {own:%d %b %H:%M} IST: {title}"); video.unlink()


def place(key, s): return (f"film-{s['ep']}", f"{s['lang']}.mp4") if "lang" in s else (f"shorts-{s['ep']}", key + ".mp4")   # where the finished video is


def caption(s):
    if "lang" in s: return f"{s['title']}\n\n{s['desc']}\n\n{s['tags']} #getyr_ece #reels"
    return f"{s['title'].replace('#shorts', '').strip()}\n\n{s['desc']}\n\nThe full lesson is on our YouTube channel: GetYr ECE\n\n#digitalelectronics #electronics #ece #engineering #reels"


def reels():
    from pipeline import social
    if not social._enabled(): print("::error::no Instagram secrets"); sys.exit(1)
    st = load(); now = dt.datetime.now(IST); left = int(os.getenv("REELS_PER_RUN") or 2)
    social.renew_ig_token(st); save(st)  # the Instagram key lives 60 days; this renews it every 30
    for key, s in sorted(all_shorts(st).items(), key=lambda x: x[1]["publish"]):
        if s.get("ig") or dt.datetime.fromisoformat(s["publish"]) > now or s.get("ig_tries", 0) >= 5 or left <= 0: continue
        left -= 1
        try:
            f = fetch(*place(key, s)); f = social._ig_ready(f, 178)
            with social._PublicLink(f) as url: s["ig"] = social._instagram(url, caption(s))
            print("Instagram Reel posted:", key)
        except Exception as exc:  # noqa: BLE001 - tried again on the next run
            s["ig_tries"] = s.get("ig_tries", 0) + 1; print(f"::warning::Reel {key} failed (try {s['ig_tries']}): {exc}")
        save(st)


def fb_state(vid, key) -> tuple[str, str]:  # what Facebook says about an uploaded Reel: (done | error | busy, link or reason)
    import httpx
    j = httpx.get(f"https://graph.facebook.com/v21.0/{vid}", params={"fields": "status,permalink_url", "access_token": key}, timeout=30).json(); p = j.get("status", {})
    if p.get("video_status") == "ready" or p.get("publishing_phase", {}).get("status") == "complete": return "done", j.get("permalink_url", "")
    bad = [q for q in ("uploading_phase", "processing_phase", "publishing_phase") if p.get(q, {}).get("status") == "error"]
    return ("error", str({q: p[q] for q in bad})[:300]) if bad or p.get("video_status") == "error" else ("busy", "")


def facebook():
    import httpx, time
    page, key = (os.getenv("META_PAGE_ID") or "").strip(), (os.getenv("META_PAGE_TOKEN") or "").strip()
    if not page or not key: print("no Facebook page keys: nothing to do"); return
    G = f"https://graph.facebook.com/v21.0/{page}/video_reels"; st = load(); now = dt.datetime.now(IST); left = int(os.getenv("REELS_PER_RUN") or 2)

    def ok(r, step):
        if r.status_code >= 400: raise RuntimeError(f"{step}: {r.status_code} {r.text[:300]}")
        return r.json()
    for name, s in sorted(all_shorts(st).items(), key=lambda x: x[1]["publish"]):
        if s.get("fb") or dt.datetime.fromisoformat(s["publish"]) > now or s.get("fb_tries", 0) >= 5 or left <= 0: continue
        left -= 1
        try:
            if s.get("fb_vid") and fb_state(s["fb_vid"], key)[0] != "error": s["fb"] = s["fb_vid"]; save(st); continue  # the last run ended too early, but the Reel is there: never post twice
            from pipeline import social
            f = social._ig_ready(fetch(*place(name, s))); data = f.read_bytes()
            a = ok(httpx.post(G, timeout=60, data={"upload_phase": "start", "access_token": key}), "start")
            ok(httpx.post(a["upload_url"], timeout=600, content=data, headers={"Authorization": f"OAuth {key}", "offset": "0", "file_size": str(len(data))}), "upload")
            s["fb_vid"] = a["video_id"]; save(st)
            text = caption(s)
            ok(httpx.post(G, timeout=60, data={"upload_phase": "finish", "video_id": a["video_id"], "video_state": "PUBLISHED", "title": s["title"].replace("#shorts", "").strip(), "description": text, "access_token": key}), "publish")
            for _ in range(40):
                w, note = fb_state(a["video_id"], key)
                if w != "busy": break
                time.sleep(10)
            if w == "error": s.pop("fb_vid"); raise RuntimeError(note)
            s["fb"] = a["video_id"]; print("Facebook Reel posted:", name, note or "(still being processed)")
        except Exception as exc:  # noqa: BLE001 - tried again on the next run
            s["fb_tries"] = s.get("fb_tries", 0) + 1; print(f"::warning::Facebook {name} failed (try {s['fb_tries']}): {str(exc).replace(key, '***')}")
        save(st)


def report():
    st = load()
    for k in ("lessons", "analog", "shorts", "gate", "gate_shorts", "films"):
        for v in sorted(st.get(k, {}).values(), key=lambda v: v["publish"])[-12:]: print(k, v["publish"][:16], "https://youtu.be/" + v["id"], v["title"], "| on Instagram" if v.get("ig") else "", "| on Facebook" if v.get("fb") else "")


if __name__ == "__main__":
    if (load().get("hold") or os.getenv("HOLD") == "1") and sys.argv[1] != "report": print("on hold"); sys.exit(0)
    if sys.argv[1] != "report": fresh()
    {"course": course, "gate": gate, "shorts": shorts, "gate_shorts": gate_shorts, "films": films, "reels": reels, "facebook": facebook, "report": report}[sys.argv[1]]()
