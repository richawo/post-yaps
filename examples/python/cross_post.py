"""Post to every connected social account at once with the Post Yaps API, in Python.

Saves one draft for every connected account (up to 30), with an optional image and a shorter
caption for X and Bluesky, then lists what each network still needs. Networks with required
choices (TikTok privacy, YouTube visibility, the Pinterest board) report them as issues
instead of guessing. With --schedule it schedules once nothing is missing.

    python cross_post.py --caption "We shipped dark mode. Here is what changed and why..." \\
        --short "Dark mode is here." --image https://example.com/shot.png

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps).
Every network's rules: https://post.yaps.ai/docs/platforms/
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("--caption", required=True)
parser.add_argument("--short", help="used for X and Bluesky")
parser.add_argument("--image")
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

accounts = [c for c in client.channels.list().channels if not c.disabled][:30]
if not accounts:
    raise SystemExit("Connect at least one account in Post Yaps first.")

media_ids = [client.media.from_url(args.image).id] if args.image else []
overrides = [{"channelId": a.id, "caption": args.short} for a in accounts if args.short and a.provider in ("x", "bluesky")]

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [a.id for a in accounts],
    "mediaIds": media_ids,
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": overrides,
})

print(f"Draft saved for {len(accounts)} accounts: {draft.post.id}")
for issue in draft.issues:
    account = next((a for a in accounts if a.id == issue.channel_id), None)
    where = f" on {account.provider} ({account.name})" if account else ""
    print(f"To fix{where}: {issue.message}")
if args.schedule and not draft.issues:
    # Scheduling publishes to every real account at the saved time.
    client.posts.schedule(draft.post.id, revision=draft.post.revision)
    print(f"Scheduled for {draft.post.scheduled_at}.")
elif not args.schedule:
    print("Not scheduled. Fix the issues in the Post Yaps app, or run again with --schedule.")
