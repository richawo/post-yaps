"""Post to Bluesky with images and alt text with the Post Yaps API, in Python.

Imports up to 4 images from public HTTPS URLs, gives each the alt text you pass (in the same
order), saves a Bluesky draft and, with --schedule, schedules it.

    python bluesky_post.py --caption "New desk, who dis" \\
        --image https://example.com/desk.jpg --alt "A white desk by a window" --schedule

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected Bluesky
account. Bluesky settings: https://post.yaps.ai/docs/platforms/#bluesky
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("--caption", required=True, help="up to 300 characters")
parser.add_argument("--image", action="append", default=[])
parser.add_argument("--alt", action="append", default=[])
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()
if len(args.image) > 4:
    raise SystemExit("Bluesky takes up to 4 images.")

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

bluesky = next((c for c in client.channels.list().channels if c.provider == "bluesky" and not c.disabled), None)
if bluesky is None:
    raise SystemExit("Connect a Bluesky account in Post Yaps first.")

media_ids = []
alt_texts = {}
for index, url in enumerate(args.image):
    media_id = client.media.from_url(url).id
    media_ids.append(media_id)
    if index < len(args.alt):
        alt_texts[media_id] = args.alt[index]

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [bluesky.id],
    "mediaIds": media_ids,
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": [{"channelId": bluesky.id, "settings": {"altTexts": alt_texts}}],
})

print(f"Draft saved: {draft.post.id}")
for issue in draft.issues:
    print(f"To fix: {issue.message}")
if args.schedule and not draft.issues:
    # Scheduling publishes to the real account at the saved time.
    client.posts.schedule(draft.post.id, revision=draft.post.revision)
    print(f"Scheduled for {draft.post.scheduled_at}.")
elif not args.schedule:
    print("Not scheduled. Run again with --schedule, or schedule it in the Post Yaps app.")
