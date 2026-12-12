"""Create a Pinterest Pin with the Post Yaps API, in Python.

Imports one image from a public HTTPS URL, saves a Pin for the board you choose, with an
optional title, destination link and alt text, and, with --schedule, schedules it. Run it
without --board to list your public boards and their ids.

    python pinterest_pin.py https://example.com/pin.jpg
    python pinterest_pin.py https://example.com/pin.jpg --board 123456789 \\
        --title "Small desk setup ideas" --link https://example.com/desks --alt "A white desk by a window" --schedule

Needs POST_YAPS_API_KEY (create one on the Agents page in Post Yaps) and a connected Pinterest
account. Pinterest settings: https://post.yaps.ai/docs/platforms/#pinterest
"""

import argparse
import os
from datetime import datetime, time, timedelta, timezone

from post_yaps import DEFAULT_BASE_URL, PostYaps

parser = argparse.ArgumentParser()
parser.add_argument("image_url")
parser.add_argument("--board")
parser.add_argument("--title")
parser.add_argument("--link")
parser.add_argument("--alt")
parser.add_argument("--caption", default="", help="the Pin description, up to 800 characters")
parser.add_argument("--at", help="ISO 8601, for example 2026-12-20T09:00:00Z")
parser.add_argument("--schedule", action="store_true")
args = parser.parse_args()

tomorrow_at_nine = datetime.combine(datetime.now(timezone.utc).date() + timedelta(days=1), time(9), timezone.utc)
client = PostYaps(base_url=os.environ.get("POST_YAPS_BASE_URL", DEFAULT_BASE_URL))

pinterest = next((c for c in client.channels.list().channels if c.provider == "pinterest" and not c.disabled), None)
if pinterest is None:
    raise SystemExit("Connect a Pinterest account in Post Yaps first.")

if not args.board:
    print("Choose a board and pass its id with --board:")
    for board in client.channels.pinterest_boards(pinterest.id)["items"]:
        print(f"  {board['id']}  {board['name']}")
    raise SystemExit(0)

image = client.media.from_url(args.image_url)

settings = {"boardId": args.board}
if args.title:
    settings["title"] = args.title
if args.link:
    settings["link"] = args.link
if args.alt:
    settings["altText"] = args.alt

draft = client.posts.quick({
    "caption": args.caption,
    "channelIds": [pinterest.id],
    "mediaIds": [image.id],
    "scheduledAt": args.at or tomorrow_at_nine.isoformat().replace("+00:00", "Z"),
    "overrides": [{"channelId": pinterest.id, "settings": settings}],
})

print(f"Draft saved: {draft.post.id}")
for issue in draft.issues:
    print(f"To fix: {issue.message}")
if args.schedule and not draft.issues:
    # Scheduling publishes to the real board at the saved time.
    client.posts.schedule(draft.post.id, revision=draft.post.revision)
    print(f"Scheduled for {draft.post.scheduled_at}.")
elif not args.schedule:
    print("Not scheduled. Run again with --schedule, or schedule it in the Post Yaps app.")
