"""Schedule a LinkedIn post with the Post Yaps API, in Python.

Saves a LinkedIn draft with optional images (several images become a multi-image post) and,
with --schedule, schedules it for the time you give.

    python linkedin_post.py --caption "We shipped dark mode today." \\
        --image https://example.com/screenshot.png --at 2026-12-20T09:00:00Z --schedule

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected LinkedIn
profile. LinkedIn settings: https://post.yaps.ai/docs/platforms/#linkedin
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("--caption", required=True, help="up to 3,000 characters")
parser.add_argument("--image", action="append", default=[])
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

linkedin = next((c for c in client.channels.list().channels if c.provider == "linkedin" and not c.disabled), None)
if linkedin is None:
    raise SystemExit("Connect a LinkedIn profile in Post Yaps first.")

media_ids = [client.media.from_url(url).id for url in args.image]

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [linkedin.id],
    "mediaIds": media_ids,
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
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
