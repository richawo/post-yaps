"""Post to X (Twitter) with images, or as a thread, with the Post Yaps API, in Python.

Saves an X draft with up to 4 images and, with --schedule, schedules it. With --thread a
caption longer than 280 characters is split into up to 10 replies (images go on the first
part). Thread delivery is new: check the result on X the first time you use it.

    python x_post.py --caption "Dark mode is here." --image https://example.com/shot.png --schedule
    python x_post.py --caption "$(cat thread.txt)" --thread --replies following

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected X account.
X settings: https://post.yaps.ai/docs/platforms/#x
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("--caption", required=True)
parser.add_argument("--image", action="append", default=[])
parser.add_argument("--thread", action="store_true")
parser.add_argument("--replies", default="everyone", choices=["everyone", "following", "mentionedUsers"])
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

x = next((c for c in client.channels.list().channels if c.provider == "x" and not c.disabled), None)
if x is None:
    raise SystemExit("Connect an X account in Post Yaps first.")

media_ids = [client.media.from_url(url).id for url in args.image]

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [x.id],
    "mediaIds": media_ids,
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": [{"channelId": x.id, "settings": {"thread": args.thread, "who_can_reply_post": args.replies}}],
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
