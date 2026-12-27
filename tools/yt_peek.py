"""Read only: titles and texts of named videos that are not public, printed encrypted because this log is public."""
import json, subprocess, sys
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client
yt = _client(); ids = sys.argv[1].split(); out = []
for i in range(0, len(ids), 50):
    for v in yt.videos().list(part="snippet,status,contentDetails,statistics", id=",".join(ids[i:i + 50])).execute()["items"]:
        s = v["snippet"]; out.append(dict(id=v["id"], title=s["title"], desc=s.get("description", "")[:400], tags=s.get("tags", [])[:8], at=s["publishedAt"], state=v["status"]["privacyStatus"], dur=v["contentDetails"].get("duration"), views=v["statistics"].get("viewCount")))
r = subprocess.run(["openssl", "smime", "-encrypt", "-aes256", "-outform", "PEM", "tools/log_cert.pem"], input=json.dumps(out).encode(), capture_output=True, check=True)
print(r.stdout.decode())
