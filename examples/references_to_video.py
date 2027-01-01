"""Seedance 2.6 Flash from reference images. Needs LOOPLING_API_KEY and the requests package.

Images set subject and style. Seedance 2.6 Flash takes up to 20 references (10 images, 5 videos, 5 audio);
Seedance 2.6 takes up to 50 (30 images, 10 videos, 10 audio). Reference images cost nothing extra;
a reference video's seconds bill with the clip's.
The two images here are ones we host: put your own links in their place.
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
        "prompt": "The hot-air balloon in the first image drifts along the sea cliff in the second at golden hour; its burner flares and gulls call below",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp",
        ],
        "aspect_ratio": "16:9",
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

with open("balloon-from-references.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
