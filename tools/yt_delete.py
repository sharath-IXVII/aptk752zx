"""Deletes exactly the videos named in a list file (id, why). A YouTube deletion cannot be undone, so the list is written by hand first."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client

L = json.loads(Path(sys.argv[1]).read_text()); yt = _client(); ids = [x["id"] for x in L]; there = {}
for i in range(0, len(ids), 50):
    for v in yt.videos().list(part="snippet,status", id=",".join(ids[i:i + 50])).execute()["items"]: there[v["id"]] = v
for x in L:
    v = there.get(x["id"])
    if not v: print("already gone", x["id"]); continue
    if x["title"] != "(not public)" and v["snippet"]["title"].strip() != x["title"].strip(): print("SKIPPED, other title", x["id"]); continue
    if x["why"].startswith("old Short") and v["status"]["privacyStatus"] != "private": print("SKIPPED, already public", x["id"]); continue
    yt.videos().delete(id=x["id"]).execute(); print("deleted", x["id"], x["why"])
left = [v["id"] for i in range(0, len(ids), 50) for v in yt.videos().list(part="id", id=",".join(ids[i:i + 50])).execute()["items"]]
print("still there:", left or "none")
