# Seedance 2.6 API

Seedance 2.6 costs <!-- prices:start line model=seedance-2.6 -->$0.1690 a second at 720p, $0.4790 at 1080p and $0.7783 at 4K<!-- prices:end -->, pay as you go, audio included. Seedance 2.6 Flash costs <!-- prices:start line model=seedance-2.6-flash -->$0.0384 a second at 480p, $0.0781 at 720p and $0.1571 at 1080p<!-- prices:end -->. Pay as you go, Seedance 2.6 is <!-- prices:start below model=seedance-2.6 -->23% to 33%<!-- prices:end --> below official and 2.6 Flash <!-- prices:start below model=seedance-2.6-flash -->23%<!-- prices:end -->; from $5,000 of top-ups in 30 days, <!-- prices:start below model=seedance-2.6 tier=volume_20k -->29% to 33%<!-- prices:end --> and <!-- prices:start below model=seedance-2.6-flash tier=volume_20k -->29%<!-- prices:end -->.

**Same model. Less per second.**
Seedance 2.6 and 2.6 Flash by REST API: text, frames or references in, an MP4 with sound out, at up to 4K on 2.6 and 1080p on Flash. One key, three calls.

[Get a key](https://loopling.ai/developers/keys) · [Model page](https://loopling.ai/developers/models/seedance-2.6) · [Every price](https://loopling.ai/developers/pricing) · [API docs](https://loopling.ai/developers/docs/create-video-generation)

Every Seedance model in one place, with a guide for each task: [seedance-api](https://github.com/loopling-ai/seedance-api).

## Seedance 2.6 API price per second

<!-- prices:start table models=seedance-2.6,seedance-2.6-flash -->
| Model | `model` | 480p | 720p | 1080p | 4K | Length |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Seedance 2.6 | `seedance-2.6` | – | $0.1690 | $0.4790 | $0.7783 | 4–30 s |
| Seedance 2.6 Flash | `seedance-2.6-flash` | $0.0384 | $0.0781 | $0.1571 | – | 4–30 s |

US dollars per second of video, pay as you go, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

A 5-second Seedance 2.6 clip: <!-- prices:start clip5 model=seedance-2.6 -->$0.85 at 720p, $2.40 at 1080p and $3.90 at 4K<!-- prices:end -->. On Seedance 2.6 Flash: <!-- prices:start clip5 model=seedance-2.6-flash -->$0.20 at 480p, $0.40 at 720p and $0.79 at 1080p<!-- prices:end -->.
Text-to-video and image-to-video cost the same. With a reference video, a clip bills at <!-- prices:start line model=seedance-2.6 rate=with_video -->$0.1164 a second at 720p, $0.2881 at 1080p and $0.4790 at 4K<!-- prices:end --> on Seedance 2.6 and <!-- prices:start line model=seedance-2.6-flash rate=with_video -->$0.0236 a second at 480p, $0.0465 at 720p and $0.0935 at 1080p<!-- prices:end --> on Flash, for the clip's seconds plus the reference's: [how a clip is billed](https://loopling.ai/developers/docs/models#sec-billing).

<!-- prices:start volume model=seedance-2.6 -->
| Paid top-ups in the last 30 days | Below list | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: | ---: |
| Pay as you go | 23% to 33% | $0.1690 | $0.4790 | $0.7783 |
| From $1,000 | 26% to 33% | $0.1690 | $0.4603 | $0.7480 |
| From $5,000 | 29% to 33% | $0.1690 | $0.4416 | $0.7177 |

Seedance 2.6, US dollars per second. Rates by what the account paid in top-ups in the 30 days before each request, applied from the next request and stepping back when the sum falls under a line. From $20,000 a month: custom pricing, quoted in writing by email. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

<!-- prices:start volume model=seedance-2.6-flash -->
| Paid top-ups in the last 30 days | Below list | 480p | 720p | 1080p |
| --- | ---: | ---: | ---: | ---: |
| Pay as you go | 23% | $0.0384 | $0.0781 | $0.1571 |
| From $1,000 | 26% | $0.0369 | $0.0751 | $0.1510 |
| From $5,000 | 29% | $0.0354 | $0.0720 | $0.1449 |

Seedance 2.6 Flash, US dollars per second. Rates by what the account paid in top-ups in the 30 days before each request, applied from the next request and stepping back when the sum falls under a line. From $20,000 a month: custom pricing, quoted in writing by email. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

What a video costs at each length, and how the official token price turns into a price per second: [Seedance 2.6 API pricing](https://loopling.ai/developers/guides/seedance-2.6-api-pricing).

The live list, no key needed:

```bash
curl https://loopling.ai/v1/models
```

## At a glance

| | Seedance 2.6 | Seedance 2.6 Flash |
| --- | --- | --- |
| `model` | `seedance-2.6` | `seedance-2.6-flash` |
| Length | 4–30 s, whole seconds (5 when you leave it out) | The same |
| Resolution | `720p`, `1080p` or `4k` (`720p` when you leave it out) | `480p`, `720p` or `1080p` (`720p` when you leave it out) |
| Aspect ratio | `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `adaptive` | The same |
| Starts from | Text, a first frame, a first and a last frame, or references | The same |
| References | Up to 50: 30 images, 10 videos, 10 audio. Frames or references, not both | Up to 20: 10 images, 5 videos, 5 audio |
| Reference clips and sounds | 2–30 s each, 30 s of each in all | The same |
| Edit and extend | `task: "edit"` changes a clip, `task: "extend"` continues it. Both need a prompt, up to <!-- prices:start chars model=seedance-2.6 with=task -->14,600<!-- prices:end --> characters | The same |
| Prompt | Up to <!-- prices:start chars model=seedance-2.6 -->15,000<!-- prices:end --> characters. Optional with a first frame or an image or video reference | The same |
| Sound | On, unless you send `generate_audio: false` | The same |

## What it does not take

Each of these answers `400` before anything is charged, with a sentence that says what to send instead.

- No 480p on Seedance 2.6, and no 4K on Flash.
- No `draft`. Drafts are Seedance 2.5's: [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api).
- No frames and references in one request (`conflicting_references`).
- No `adaptive` ratio without a first frame.
- No reference clip or sound shorter than 2 seconds or longer than 30, and no more than 30 seconds of each in all.
- No watermark: `"watermark": true` is refused.

Every model's limits: [Models & pricing](https://loopling.ai/developers/docs/models).

## Quickstart

### Seedance 2.6 in Claude Code, Codex and Cursor

Add our MCP server, sign in with your browser, and ask for a clip in the chat, from words or from your own picture. You need no API key, only one top-up, from $10.

```bash
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp  # Claude Code
codex mcp add loopling --url https://loopling.ai/mcp  # Codex
```

Cursor, Gemini CLI, Claude's chat, and how to set what each may spend: [video generation MCP server](https://github.com/loopling-ai/video-generation-mcp).

### Seedance 2.6 from your own code

You need a loopling account with one completed top-up, then a key from [API keys](https://loopling.ai/developers/keys). Set it as `LOOPLING_API_KEY`.

As pasted, each quickstart makes one 4-second clip at 720p: <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=4 -->$0.68<!-- prices:end -->. Change `model` to `seedance-2.6-flash` and the same clip costs <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=4 -->$0.32<!-- prices:end -->.

### curl

```bash
# 1. Submit and keep the id (jq reads the JSON).
R=$(curl -s https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.6",
    "prompt": "A paper lantern drifting over a night harbour, slow dolly in",
    "aspect_ratio": "16:9",
    "resolution": "720p",
    "duration": 4
  }')
ID=$(echo "$R" | jq -r '.id // empty')
[ -n "$ID" ] || echo "$R"

# 2. Poll every 5 seconds while it is queued or running.
s=${ID:+queued}
while [ "$s" = queued ] || [ "$s" = running ]; do
  sleep 5
  s=$(curl -s https://loopling.ai/v1/video/generations/$ID \
    -H "Authorization: Bearer $LOOPLING_API_KEY" | jq -r '.status // .error.message')
done

# 3. Download the MP4, or say how it ended.
[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o lantern.mp4
[ -z "$ID" ] || [ "$s" = succeeded ] || echo "Generation $ID ended: $s"
```

### Python

```python
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

# 1. Submit
res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "seedance-2.6",
        "prompt": "A paper lantern drifting over a night harbour, slow dolly in",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 4,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]

# 2. Poll
while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

# 3. Download. The link is valid for 7 days.
with open("lantern.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
```

### Node

Node 18 or later. No package to install.

```javascript
import fs from 'node:fs'

const API = 'https://loopling.ai/v1/video/generations'
const key = process.env.LOOPLING_API_KEY
if (!key) throw new Error('Set LOOPLING_API_KEY first.')
const headers = { Authorization: `Bearer ${key}` }

// 1. Submit
const res = await fetch(API, {
  method: 'POST',
  headers: { ...headers, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'seedance-2.6',
    prompt: 'A paper lantern drifting over a night harbour, slow dolly in',
    aspect_ratio: '16:9',
    resolution: '720p',
    duration: 4,
  }),
})
const generation = await res.json()
if (!res.ok) throw new Error(generation.error?.message ?? `HTTP ${res.status}`)

// 2. Poll
let gen
for (;;) {
  const poll = await fetch(`${API}/${generation.id}`, { headers })
  gen = await poll.json()
  if (!poll.ok) throw new Error(gen.error?.message ?? `HTTP ${poll.status}`)
  if (gen.status === 'succeeded') break
  if (gen.status === 'failed' || gen.status === 'cancelled') throw new Error(gen.error?.message ?? gen.status)
  await new Promise((r) => setTimeout(r, 5000))
}

// 3. Download. The link is valid for 7 days.
const file = await fetch(gen.video.url)
await fs.promises.writeFile('lantern.mp4', Buffer.from(await file.arrayBuffer()))
```

### Image to video in Python

Send a public image URL as `first_frame_url`. The clip opens on it. Add `last_frame_url` to close on another.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
    json={
        "model": "seedance-2.6-flash",
        "prompt": "The paper boat drifts across the puddle as rain begins to fall and the neon reflections ripple",
        "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp",
        "resolution": "720p",
        "duration": 4,
    },
)
res.raise_for_status()
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 4 seconds at 720p on Seedance 2.6 Flash: <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=4 -->$0.32<!-- prices:end -->. The frame is a still we host; put your own link in its place.

Leave `aspect_ratio` out and the first frame sets the shape. A fixed ratio center-crops the frame to it.

### From reference images, in Python

Send public image URLs in `reference_image_urls` and say in the prompt what each one is. Images set subject and style; they cost nothing extra.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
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
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted: <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=4 -->$0.32<!-- prices:end -->.

### Extend a clip, in Python

Send the clip's public URL as `video_url`, with `"task": "extend"` and a prompt that says what happens next. The result is the new seconds, picking up where the source ends.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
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
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 4 new seconds at 720p: <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=7 rate=with_video -->$0.33<!-- prices:end -->. An extend bills its new seconds plus the source's last 2 seconds, counted as at least two thirds of the new seconds, at the with-reference rate: here 4 + 3. For an edit, send `"task": "edit"` and say what to change; it bills the source's seconds plus the result's.

## Examples

The same code as files: [`quickstart.sh`](examples/quickstart.sh), [`quickstart.py`](examples/quickstart.py), [`quickstart.mjs`](examples/quickstart.mjs), [`image_to_video.py`](examples/image_to_video.py), [`references_to_video.py`](examples/references_to_video.py) and [`extend_video.py`](examples/extend_video.py).

## Questions

### What is Seedance 2.6?

Seedance 2.6 is ByteDance's video model. It turns text, a first frame, a first and a last frame, or up to 50 references into a clip of 4–30 seconds at up to 4K, with sound on or off. Seedance 2.6 Flash does the same at a lower price, up to 1080p. On the loopling API, its model id is `seedance-2.6`.

### What does the Seedance 2.6 API cost per second?

Pay as you go, Seedance 2.6 costs <!-- prices:start line model=seedance-2.6 -->$0.1690 a second at 720p, $0.4790 at 1080p and $0.7783 at 4K<!-- prices:end -->. Each clip is billed per delivered second, rounded up to the cent once, with audio included.

### What is the lowest Seedance 2.6 API price on loopling?

It is <!-- prices:start below model=seedance-2.6 tier=volume_20k -->29% to 33%<!-- prices:end --> below official, from $5,000 of top-ups in the last 30 days. From $1,000 it is <!-- prices:start below model=seedance-2.6 tier=volume_5k -->26% to 33%<!-- prices:end -->, and pay as you go <!-- prices:start below model=seedance-2.6 -->23% to 33%<!-- prices:end -->. Every size at every rate: [the price table](#seedance-26-api-price-per-second).

### What does a 5-second or 10-second Seedance 2.6 video cost?

A 5-second clip costs <!-- prices:start clip model=seedance-2.6 seconds=5 -->$0.85 at 720p, $2.40 at 1080p and $3.90 at 4K<!-- prices:end -->. A 10-second clip costs <!-- prices:start clip model=seedance-2.6 seconds=10 -->$1.69 at 720p, $4.79 at 1080p and $7.79 at 4K<!-- prices:end -->. On Seedance 2.6 Flash: <!-- prices:start clip model=seedance-2.6-flash seconds=5 -->$0.20 at 480p, $0.40 at 720p and $0.79 at 1080p<!-- prices:end --> for 5 seconds, <!-- prices:start clip model=seedance-2.6-flash seconds=10 -->$0.39 at 480p, $0.79 at 720p and $1.58 at 1080p<!-- prices:end --> for 10. Pay as you go. Audio included. Each clip's total is rounded up to the cent once.

### What does a minute of Seedance 2.6 cost?

<!-- prices:start cost model=seedance-2.6 resolution=720p seconds=30 clips=2 -->$10.14<!-- prices:end --> at 720p and <!-- prices:start cost model=seedance-2.6 resolution=1080p seconds=30 clips=2 -->$28.74<!-- prices:end --> at 1080p, pay as you go, audio included. On Flash: <!-- prices:start cost model=seedance-2.6-flash resolution=720p seconds=30 clips=2 -->$4.70<!-- prices:end --> and <!-- prices:start cost model=seedance-2.6-flash resolution=1080p seconds=30 clips=2 -->$9.44<!-- prices:end -->. One clip runs up to 30 seconds, so a minute is two clips, each rounded up to the cent.

### What does $10 buy?

About <!-- prices:start buys model=seedance-2.6 usd=10 -->59 seconds at 720p, 20 at 1080p or 12 at 4K<!-- prices:end -->. $10 is the smallest top-up.

### How do I get a Seedance 2.6 API key?

Sign in at [loopling.ai](https://loopling.ai/developers/keys) with Google or an emailed link, make one top-up, and create a key. No waitlist and no contract. Then send `"model": "seedance-2.6"` to `POST /v1/video/generations`. Step by step: [Seedance 2.6 API access](https://loopling.ai/developers/guides/seedance-2.6-api-access).

### Seedance 2.6 Flash or Seedance 2.6?

Flash costs <!-- prices:start line model=seedance-2.6-flash -->$0.0384 a second at 480p, $0.0781 at 720p and $0.1571 at 1080p<!-- prices:end --> and takes up to 20 references. Seedance 2.6 takes up to 50. Both render 720p and 1080p; Seedance 2.6 adds 4K, Flash adds 480p. Both run 4–30 s, and extend and edit a clip.

### Seedance 2.6 or Seedance 2.5 on the API: what differs?

Seedance 2.6 renders <!-- prices:start sizes model=seedance-2.6 -->720p, 1080p and 4K<!-- prices:end -->; Seedance 2.5 renders <!-- prices:start sizes model=seedance-2.5 -->480p, 720p, 1080p and 4K<!-- prices:end -->. Both make clips of 4–30 seconds. Both take up to 50 references in one request (30 images, 10 videos, 10 audio). Both take the same tasks: generate, extend and edit. Seedance 2.5 can render a 480p draft first; Seedance 2.6 has no draft. Per second, pay as you go: at 720p <!-- prices:start rate model=seedance-2.6 resolution=720p -->$0.1690<!-- prices:end --> on Seedance 2.6 and <!-- prices:start rate model=seedance-2.5 resolution=720p -->$0.1745<!-- prices:end --> on Seedance 2.5; at 1080p <!-- prices:start rate model=seedance-2.6 resolution=1080p -->$0.4790<!-- prices:end --> and <!-- prices:start rate model=seedance-2.5 resolution=1080p -->$0.4150<!-- prices:end -->. Both are on the same key, with the same request; Seedance 2.5's examples: [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api).

### How long can a Seedance 2.6 clip be, and at what resolution?

4 to 30 seconds, in whole seconds, at `720p`, `1080p` or `4k` (on Flash `480p`, `720p` or `1080p`), in six fixed aspect ratios from `21:9` to `9:16`, or `adaptive` with a first frame.

### Can Seedance 2.6 extend or edit a video?

Yes, both models: send the clip as `video_url` with `"task": "extend"` or `"task": "edit"` and a prompt. [Extend a clip, in Python](#extend-a-clip-in-python).

### Can I call Seedance 2.6 from Python or ComfyUI?

Yes. From Python, send `POST /v1/video/generations` with `"model": "seedance-2.6"` and poll the id it returns: the [Python quickstart](#python) above is the whole script, and the [Python guide](https://loopling.ai/developers/docs/python) has more. In ComfyUI, the loopling Video nodes ([comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video)) list `seedance-2.6` and `seedance-2.6-flash` in their model dropdown and run on the same API key.

### How do I turn an image into a video in Python?

POST the image's public URL as `first_frame_url`, with `model` and `prompt`, then poll the generation as in the quickstart. It costs the same as text-to-video: [Image to video in Python](#image-to-video-in-python). Every model on this key that takes a picture, and its price a second: [Image to video API](https://loopling.ai/developers/guides/image-to-video-api).

### Can I use code written for the official Seedance 2.6 API?

Yes. Change the address and the key. The model's name and the rest of the request stay.

```bash
curl https://loopling.ai/api/v3/contents/generations/tasks \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2-6-261215",
    "content": [
      {"type": "text", "text": "A paper lantern drifting over a night harbour, slow dolly in"}
    ],
    "resolution": "720p",
    "ratio": "16:9",
    "duration": 8
  }'
```

Read the task at the same path with its `id` at the end, until `status` is `succeeded`. The clip is at `content.video_url`. As pasted: 8 seconds at 720p, <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=8 -->$1.36<!-- prices:end -->. What it reads and what it refuses: [Seedance format](https://loopling.ai/developers/docs/seedance-format).

### Can I use my OpenAI, OpenRouter, Replicate or fal code with Seedance 2.6?

Yes. With the OpenAI SDK, change three lines: the address, the key and the model.

```python
import os

from openai import OpenAI

client = OpenAI(base_url="https://loopling.ai/v1", api_key=os.environ["LOOPLING_API_KEY"])
video = client.videos.create_and_poll(
    model="seedance-2.6",
    prompt="A paper lantern drifting over a night harbour, slow dolly in",
    seconds="8",
    size="1280x720",
)
client.videos.download_content(video.id).write_to_file("lantern.mp4")
```

As pasted: 8 seconds at 720p, <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=8 -->$1.36<!-- prices:end -->. Code for [OpenRouter](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/openrouter-video-generation-alternative.md), [Replicate](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/replicate-alternative-for-video-generation.md) or [fal](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/fal-ai-alternative-for-video-generation.md) changes two, the address and the key, and the model keeps its name.

## What you don't pay for

- A failed generation. It reads `failed` with `ink_charged: 0`.
- A deposit or a processing fee.
- Credit that expires. Yours doesn't.

Clips carry no watermark and are kept until you delete them.

## Same key, other models

<!-- prices:start siblings self=seedance-2.6* -->
| Model | `model` | From, per second | Length | Code |
| --- | --- | ---: | --- | --- |
| PixVerse V7 | `pixverse-v7` | $0.0270 at 480p | 4–60 s | [pixverse-v7-api](https://github.com/loopling-ai/pixverse-v7-api) |
| Gemini Omni 1.2 Flash | `omni-1.2-flash` | $0.0535 at 720p | 3–15 s | [Model page](https://loopling.ai/developers/models/omni-1.2-flash) |
| Muse Video 2 | `muse-video-2` | $0.0616 at 720p | 4–30 s | [muse-video-2-api](https://github.com/loopling-ai/muse-video-2-api) |
| Kling 4.5 | `kling-4.5` | $0.0377 at 480p | 3–45 s | [kling-4.5-api](https://github.com/loopling-ai/kling-4.5-api) |
| Kling 4.0 | `kling-4.0` | $0.0905 at 720p | 4–30 s | [kling-4.0-api](https://github.com/loopling-ai/kling-4.0-api) |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| HappyWan | `happywan` | $0.0385 at 480p | 2–45 s | [happywan-api](https://github.com/loopling-ai/happywan-api) |
| MAGI-2 | `magi-2` | $0.0616 at 1080p | 4–30 s | [magi-2-api](https://github.com/loopling-ai/magi-2-api) |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.5 | `seedance-2.5` | $0.0775 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.0 | `seedance-2.0` | $0.0541 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0375 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |

All of them as ComfyUI nodes: [comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video). The finished film from your script or a brief, on the same key: [loopling 1.1](https://github.com/loopling-ai/ai-film-generator-api). From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

Images on the same key: Google's Nano Banana 3, from a prompt or up to 14 images of yours, at 1K or 2K: [nano-banana-3-api](https://github.com/loopling-ai/nano-banana-3-api).

---

loopling is an independent API provider, not affiliated with the models' makers.
