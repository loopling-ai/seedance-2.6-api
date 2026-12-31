# Seedance 2.6 API pricing

loopling sells the Seedance 2.6 API pay as you go, with no subscription: <!-- prices:start line model=seedance-2.6 -->$0.1690 a second at 720p, $0.4790 at 1080p and $0.7783 at 4K<!-- prices:end -->, sound included. Seedance 2.6 Flash costs <!-- prices:start line model=seedance-2.6-flash -->$0.0384 a second at 480p, $0.0781 at 720p and $0.1571 at 1080p<!-- prices:end -->.

## A clip

<!-- prices:start ladder model=seedance-2.6 seconds=4,5,8,10,15,20,30 -->
| Clip | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: |
| 4 s | $0.68 | $1.92 | $3.12 |
| 5 s | $0.85 | $2.40 | $3.90 |
| 8 s | $1.36 | $3.84 | $6.23 |
| 10 s | $1.69 | $4.79 | $7.79 |
| 15 s | $2.54 | $7.19 | $11.68 |
| 20 s | $3.38 | $9.58 | $15.57 |
| 30 s | $5.07 | $14.37 | $23.35 |

Seedance 2.6, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026.
<!-- prices:end -->

<!-- prices:start ladder model=seedance-2.6-flash seconds=4,5,8,10,15,20,30 -->
| Clip | 480p | 720p | 1080p |
| --- | ---: | ---: | ---: |
| 4 s | $0.16 | $0.32 | $0.63 |
| 5 s | $0.20 | $0.40 | $0.79 |
| 8 s | $0.31 | $0.63 | $1.26 |
| 10 s | $0.39 | $0.79 | $1.58 |
| 15 s | $0.58 | $1.18 | $2.36 |
| 20 s | $0.77 | $1.57 | $3.15 |
| 30 s | $1.16 | $2.35 | $4.72 |

Seedance 2.6 Flash, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026.
<!-- prices:end -->

Text, frames, reference images and sounds all cost this. A failed clip costs nothing.

## Beside the official price

<!-- prices:start official models=seedance-2.6,seedance-2.6-flash -->
| Model | Resolution | Official price | loopling | Below official |
| --- | --- | ---: | ---: | ---: |
| Seedance 2.6 | 720p | $0.2527 | $0.1690 | 33% |
| Seedance 2.6 | 1080p | $0.6221 | $0.4790 | 23% |
| Seedance 2.6 | 4K | $1.0109 | $0.7783 | 23% |
| Seedance 2.6 Flash | 480p | $0.0500 | $0.0384 | 23% |
| Seedance 2.6 Flash | 720p | $0.1015 | $0.0781 | 23% |
| Seedance 2.6 Flash | 1080p | $0.2041 | $0.1571 | 23% |

US dollars per second of video, audio included. Ours from [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026; the official prices from the makers' own pages, read December 27, 2026.
<!-- prices:end -->

## With a reference video, an extend or an edit

A video you send is billed too, and every second of that clip bills at a lower rate: <!-- prices:start line model=seedance-2.6 rate=with_video -->$0.1164 a second at 720p, $0.2881 at 1080p and $0.4790 at 4K<!-- prices:end --> on Seedance 2.6, <!-- prices:start line model=seedance-2.6-flash rate=with_video -->$0.0236 a second at 480p, $0.0465 at 720p and $0.0935 at 1080p<!-- prices:end --> on 2.6 Flash.

| At 720p on Seedance 2.6 | Seconds billed | Price |
| --- | --- | ---: |
| 5 s with a 10 s reference video | 5 + 10 | <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=15 rate=with_video -->$1.75<!-- prices:end --> |
| 10 s with a 3 s reference video | 10 + 7 | <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=17 rate=with_video -->$1.98<!-- prices:end --> |
| Extend by 5 s | 5 + 4 | <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=9 rate=with_video -->$1.05<!-- prices:end --> |
| Edit a 6 s clip | 6 + 6 | <!-- prices:start cost model=seedance-2.6 resolution=720p seconds=12 rate=with_video -->$1.40<!-- prices:end --> |

A reference video counts for at least two thirds of the clip, rounded up to a whole second. An extend sends the source's last 2 seconds alone, counted the same way. An edit bills the source's seconds and the result's.

## What a budget buys

<!-- prices:start money models=seedance-2.6,seedance-2.6-flash usd=100 -->
| Model | 480p | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: | ---: |
| Seedance 2.6 | – | 591 s | 208 s | 128 s |
| Seedance 2.6 Flash | 2,604 s | 1,280 s | 636 s | – |

Whole seconds of video $100 buys. From [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026.
<!-- prices:end -->

## Read the price in code

```python
import math

import requests

model = requests.get("https://loopling.ai/v1/models/seedance-2.6").json()
for resolution, rate in model["pricing"]["usd_payg_per_second"].items():
    clip = math.ceil(round(rate * 30 * 100, 6)) / 100  # rounded up to the cent, once a clip
    print(resolution, f"${rate} a second", f"${clip:.2f} for 30 seconds")
```

No key needed. When a clip is charged, and how the rounding goes: [Pricing, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/pricing.md#when-you-are-charged).
