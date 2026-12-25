"""One time, asked for by the owner on 25 December 2026: deletes the five second copies of 25 December. Cannot be undone.
A copy only goes if it is private, off the schedule, unknown to state/de_course.json, and has the same title and length as an original that is public or scheduled."""
import json, sys, time
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client
COPIES = {"eBC81iRDK0E": "de05_octal_and_decimal", "BI_bGEzOEbQ": "de06_binary_and_hexadecimal", "u90rkfTJobQ": "de02s_double", "M5RrUzarry8": "de03s_half", "YRYvoZ7Thlc": "de04s_three"}
raw = open("state/de_course.json").read(); st = json.loads(raw); known = {**st["lessons"], **st["shorts"]}; yt = _client(); bad = 0
look = lambda ids: {v["id"]: v for v in yt.videos().list(part="snippet,status,contentDetails", id=",".join(ids)).execute()["items"]}
main, copy = look([known[k]["id"] for k in COPIES.values()]), look(list(COPIES)); go = []
for i, k in COPIES.items():
    m, c = main.get(known[k]["id"]), copy.get(i)
    if not c: print("already gone", i, k); continue
    ok = m and i not in raw and m["id"] != i and c["status"]["privacyStatus"] == "private" and not c["status"].get("publishAt") and c["snippet"]["title"] == m["snippet"]["title"] and c["contentDetails"]["duration"] == m["contentDetails"]["duration"] and (m["status"]["privacyStatus"] == "public" or m["status"].get("publishAt"))
    if ok: go.append(i)
    else: print("::error::left alone", i, k); bad = 1
for i in go: yt.videos().delete(id=i).execute(); print("deleted", i, copy[i]["snippet"]["title"])
time.sleep(8); left = look(list(COPIES)); print("copies still there:", list(left))
for i, v in look([known[k]["id"] for k in COPIES.values()]).items(): print("original", i, v["status"]["privacyStatus"], v["status"].get("publishAt", "-"), v["snippet"]["title"])
sys.exit(bad or bool(left))
