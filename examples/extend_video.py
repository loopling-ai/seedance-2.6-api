"""Extend a clip on Seedance 2.6 Flash. Needs LOOPLING_API_KEY and the requests package.

video_url is the clip to continue: a public http(s) link to an MP4 or MOV of any length, up to 200 MB.
The result is the new seconds only (here 4), and it opens on the source's last frame.
An extend bills its new seconds alone, at the price of any clip.
For an edit, send "task": "edit" and say what to change: the result keeps the source's length.
The clip here is a 4-second one we host: put your own link in its place.
"""
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "seedance-2.6-flash",
        "task": "extend",
        "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        "prompt": "The balloon climbs past the cliff edge and the camera tilts up to follow it into the evening sky",
        "resolution": "720p",
        "duration": 4,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    if poll.status_code >= 429:  # on a 429 or a 5xx, read again
        time.sleep(5)
        continue
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("balloon-extended.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
