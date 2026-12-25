"""Takes second copies of a video off the schedule: they stay on the channel as private videos, nothing is deleted.
25 December 2026: a run that had waited read an old list and uploaded five videos again. A copy is only touched if it is private,
has the same title as the video in state/de_course.json, and is not that video itself."""
import json, sys
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client

COPIES = {"eBC81iRDK0E": "de05_octal_and_decimal", "BI_bGEzOEbQ": "de06_binary_and_hexadecimal", "u90rkfTJobQ": "de02s_double", "M5RrUzarry8": "de03s_half", "YRYvoZ7Thlc": "de04s_three"}
st = json.load(open("state/de_course.json")); known = {**st["lessons"], **st["shorts"]}; yt = _client(); bad = 0
look = lambda ids: {v["id"]: v for v in yt.videos().list(part="snippet,status", id=",".join(ids)).execute()["items"]}
main = look([known[k]["id"] for k in COPIES.values()]); copy = look(list(COPIES))
for i, k in COPIES.items():
    m, c = main.get(known[k]["id"]), copy.get(i)
    if not m or not c or i == known[k]["id"] or c["status"]["privacyStatus"] != "private" or c["snippet"]["title"] != m["snippet"]["title"] or not m["status"].get("publishAt"): print("::error::left alone", i, k); bad = 1; continue
    if not c["status"].get("publishAt"): print("already off the schedule", i, k); continue
    s = {a: c["status"][a] for a in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids") if a in c["status"]}
    yt.videos().update(part="status", body={"id": i, "status": {**s, "privacyStatus": "private"}}).execute()
for i, v in {**look([known[k]["id"] for k in COPIES.values()]), **look(list(COPIES))}.items(): print("COPY" if i in COPIES else "main", i, v["status"]["privacyStatus"], v["status"].get("publishAt", "not scheduled"), v["snippet"]["title"])
# the copies also leave every playlist of the channel; the videos themselves stay
page = None; lists = []
while True:
    r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=page).execute(); lists += r["items"]; page = r.get("nextPageToken")
    if not page: break
for P in lists:
    if not P["snippet"]["title"].startswith("Digital Electronics: Complete Course"): continue
    page = None; items = []
    while True:
        r = yt.playlistItems().list(part="snippet", playlistId=P["id"], maxResults=50, pageToken=page).execute(); items += r["items"]; page = r.get("nextPageToken")
        if not page: break
    here = [x["snippet"]["resourceId"]["videoId"] for x in items]
    for x in items:
        v = x["snippet"]["resourceId"]["videoId"]
        if v in COPIES and known[COPIES[v]]["id"] in here: yt.playlistItems().delete(id=x["id"]).execute(); print("out of the playlist:", v, x["snippet"]["title"])
        else: print("in the playlist:", v, x["snippet"]["title"])
sys.exit(bad)
