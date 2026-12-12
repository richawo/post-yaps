"""Post a TikTok photo carousel (slideshow) with the Post Yaps API, in Python.

Imports 1 to 35 images from public HTTPS URLs in the order given, saves a TikTok draft and,
with --schedule, schedules it. Without --privacy the carousel goes to the creator's TikTok
inbox to finish in the app. For Direct Post, pass the privacy level the creator chose and
--music-consent once they have agreed to TikTok's Music Usage Confirmation.

    python tiktok_carousel.py https://example.com/1.jpg https://example.com/2.jpg \\
        --caption "3 study habits that stuck" --privacy SELF_ONLY --music-consent --schedule

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected TikTok
account. TikTok settings: https://post.yaps.ai/docs/platforms/#tiktok
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("image_urls", nargs="+")
parser.add_argument("--caption", default="")
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--privacy", choices=["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"])
parser.add_argument("--music-consent", action="store_true")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

tiktok = next((c for c in client.channels.list().channels if c.provider == "tiktok" and not c.disabled), None)
if tiktok is None:
    raise SystemExit("Connect a TikTok account in Post Yaps first.")

media_ids = [client.media.from_url(url).id for url in args.image_urls]

if args.privacy:
    settings = {"content_posting_method": "DIRECT_POST", "privacy_level": args.privacy, "musicConsent": args.music_consent}
else:
    settings = {"content_posting_method": "UPLOAD"}  # the creator's TikTok inbox

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [tiktok.id],
    "mediaIds": media_ids,
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": [{"channelId": tiktok.id, "settings": settings}],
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
