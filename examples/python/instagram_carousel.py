"""Post an Instagram carousel with the Post Yaps API, in Python.

Imports 2 to 10 images (or MP4 videos) from public HTTPS URLs in the order given, saves an
Instagram feed post and, with --schedule, schedules it. Works with Instagram professional
accounts connected to Post Yaps.

    python instagram_carousel.py https://example.com/1.jpg https://example.com/2.jpg \\
        --caption "Swipe for the full checklist" --schedule

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps).
Instagram settings: https://post.yaps.ai/docs/platforms/#instagram
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("media_urls", nargs="+")
parser.add_argument("--caption", default="")
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()
if not 2 <= len(args.media_urls) <= 10:
    raise SystemExit("Pass 2 to 10 image or video URLs.")

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

instagram = next((c for c in client.channels.list().channels if c.provider == "instagram" and not c.disabled), None)
if instagram is None:
    raise SystemExit("Connect an Instagram professional account in Post Yaps first.")

media_ids = [client.media.from_url(url).id for url in args.media_urls]

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [instagram.id],
    "mediaIds": media_ids,
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": [{"channelId": instagram.id, "settings": {"post_type": "post"}}],  # "story" takes one image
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
