"""
publish_next.py - publish the next post waiting in posts/queue/ and move it
to posts/published/ so it is never posted twice.

Posts are published in file-name order, so name them 02-..., 03-..., etc.

Set DRY_RUN=true to preview without posting.
"""

import os
import shutil
import sys
from pathlib import Path

from post_to_linkedin import get_person_urn, get_token, publish_post

QUEUE = Path("posts/queue")
PUBLISHED = Path("posts/published")


def main():
    queue = sorted(QUEUE.glob("*.md")) if QUEUE.exists() else []
    if not queue:
        print("Queue is empty - nothing to publish.")
        return

    post = queue[0]
    text = post.read_text(encoding="utf-8").strip()
    if not text:
        sys.exit(f"ERROR: {post} is empty")
    if len(text) > 3000:
        sys.exit(f"ERROR: {post} is {len(text)} characters (limit 3000)")

    dry_run = os.environ.get("DRY_RUN", "").lower() == "true"

    token = get_token()
    author = get_person_urn(token)

    print(f"Next post: {post.name} ({len(text)} characters, {len(queue) - 1} more in queue)")
    print("-" * 50)
    print(text)
    print("-" * 50)

    if dry_run:
        print("DRY RUN - nothing was posted.")
        return

    publish_post(token, author, text)

    PUBLISHED.mkdir(parents=True, exist_ok=True)
    shutil.move(str(post), str(PUBLISHED / post.name))
    print(f"Moved {post.name} to {PUBLISHED}/")


if __name__ == "__main__":
    main()
