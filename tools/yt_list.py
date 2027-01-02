"""Read only: every video of the channel with its state. Titles of videos that are not public stay out of the (public) log."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client

yt = _client(); known = {}
for f in ("course", "ece_feed", "story_shorts"):
    p = Path(f"state/{f}.json")
    for k, v in (json.loads(p.read_text()).get("done", {}) if p.exists() else {}).items():
        known[v["id"]] = f"{f}:{k}"
for h in json.loads(Path("state/history.json").read_text()): known.setdefault(h.get("youtube_id"), "notebooklm")
for p in Path("state").glob("oneshot*.json"): known[json.loads(p.read_text()).get("id")] = p.stem
ch = yt.channels().list(part="contentDetails,statistics", mine=True).execute()["items"][0]
print("CHANNEL", ch["statistics"]); ids, page = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=ch["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50, pageToken=page).execute()
    ids += [x["contentDetails"]["videoId"] for x in r["items"]]; page = r.get("nextPageToken")
    if not page: break
for i in range(0, len(ids), 50):
    for v in yt.videos().list(part="snippet,status,statistics,contentDetails", id=",".join(ids[i:i + 50])).execute()["items"]:
        s, st = v["snippet"], v["status"]; pub = st["privacyStatus"] == "public"; t = s["title"]
        print("|".join(["V", v["id"], st["privacyStatus"], st.get("publishAt", "-"), s["publishedAt"][:10], v["contentDetails"].get("duration", "-"), v["statistics"].get("viewCount", "0"), v["statistics"].get("likeCount", "0"), v["statistics"].get("commentCount", "0"), known.get(v["id"], "-"), t if pub else ("[not public] analog" if re.search("analog", t + s.get("description", ""), re.I) else "[not public]")]))
page = None
while True:
    r = yt.playlists().list(part="snippet,contentDetails,status", mine=True, maxResults=50, pageToken=page).execute()
    for p in r["items"]: print("|".join(["P", p["id"], p["status"]["privacyStatus"], str(p["contentDetails"]["itemCount"]), p["snippet"]["title"] if p["status"]["privacyStatus"] == "public" else "[not public]"]))
    page = r.get("nextPageToken")
    if not page: break
# the newest public comments: only the text, without names
try:
    for c in yt.commentThreads().list(part="snippet", allThreadsRelatedToChannelId=yt.channels().list(part="id", mine=True).execute()["items"][0]["id"], order="time", maxResults=40, textFormat="plainText").execute()["items"]:
        s = c["snippet"]["topLevelComment"]["snippet"]; print("|".join(["C", s.get("videoId", "-"), s["publishedAt"][:10], str(s["likeCount"]), str(c["snippet"]["totalReplyCount"]), s["textDisplay"].replace("\n", " ")[:300]]))
except Exception as e: print("C|cannot read comments:", type(e).__name__, str(getattr(e, "reason", ""))[:120])
