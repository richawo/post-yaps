"""Upload a YouTube Short (or any YouTube video) with the Post Yaps API, in Python.

Imports one MP4 from a public HTTPS URL, saves a YouTube draft with the title, visibility and
audience you choose, and, with --schedule, schedules it. A vertical video of up to three
minutes is published as a Short. YouTube needs the visibility and the "made for kids" answer
from the channel owner, so there are no defaults for either.

    python youtube_short.py https://example.com/short.mp4 --title "Dark mode in 30 seconds" \\
        --visibility unlisted --made-for-kids no --caption "#shorts" --schedule

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected YouTube
channel. YouTube settings: https://post.yaps.ai/docs/platforms/#youtube
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("video_url")
parser.add_argument("--title", required=True, help="2 to 100 characters")
parser.add_argument("--visibility", required=True, choices=["private", "unlisted", "public"])
parser.add_argument("--made-for-kids", required=True, choices=["yes", "no"])
parser.add_argument("--caption", default="", help="the video description")
parser.add_argument("--tag", action="append", default=[])
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

youtube = next((c for c in client.channels.list().channels if c.provider == "youtube" and not c.disabled), None)
if youtube is None:
    raise SystemExit("Connect a YouTube channel in Post Yaps first.")

video = client.media.from_url(args.video_url)

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [youtube.id],
    "mediaIds": [video.id],
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": [{
        "channelId": youtube.id,
        "settings": {"title": args.title, "type": args.visibility, "selfDeclaredMadeForKids": args.made_for_kids, "tags": args.tag},
    }],
})

print(f"Draft saved: {draft.post.id}")
for issue in draft.issues:
    print(f"To fix: {issue.message}")
if args.schedule and not draft.issues:
    # Scheduling publishes to the real channel at the saved time.
    client.posts.schedule(draft.post.id, revision=draft.post.revision)
    print(f"Scheduled for {draft.post.scheduled_at}.")
elif not args.schedule:
    print("Not scheduled. Run again with --schedule, or schedule it in the Post Yaps app.")
