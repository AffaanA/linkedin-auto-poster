"""
post_to_linkedin.py - publish a text post to your own LinkedIn profile
using LinkedIn's official Posts API.

Usage (PowerShell):
    $env:LINKEDIN_TOKEN = "AQXChnojQgq5z3vCCcESwfFPaNRlV7b_IU1SWNJQ9DvDTQuLs6f-ikIDuVCxmNJBWjMwHsqoFhLYO-CU_yFJPkhYGGlzeGaVsKrVo7ciwv_o4_Wf8lLSJK0fRdVSgabq4ZigRpndIhYmGI2ocgBE2HyBtP0VoIfkXj8XZTNyyNELGQ8wYCw2xB9rdD5gITsv80nB6LzrOfTfsJi0uo7efMLrzllfKnJC2BL8cWOiFMNAXf0Jf5REzwZIZPl11bEV_rVhAczSh8vXjv5pkX20h-l-DedfeXpO-JVsuTYuk406240wjrkqieJtlvNVECRMnBYlAA8NnSP-IcxEDWojKZ9cbfbxfA"
    python post_to_linkedin.py posts\test.md            # dry run: shows what would be posted
    python post_to_linkedin.py posts\test.md --publish  # actually posts it
"""

import os
import sys

import requests

# LinkedIn API versions are monthly (YYYYMM) and each stays active for about a year.
# If you get a "version not active" error, change this to a recent month.
LINKEDIN_VERSION = "202610"

API_BASE = "https://api.linkedin.com"


def get_token():
    token = os.environ.get("LINKEDIN_TOKEN")
    if not token:
        sys.exit("ERROR: LINKEDIN_TOKEN is not set. Run:  $env:LINKEDIN_TOKEN = \"your-token\"")
    return token


def get_person_urn(token):
    """Ask LinkedIn who owns this token. Returns e.g. 'urn:li:person:AbC123'."""
    resp = requests.get(
        f"{API_BASE}/v2/userinfo",
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )
    if resp.status_code != 200:
        sys.exit(f"ERROR getting profile ({resp.status_code}): {resp.text}")
    data = resp.json()
    print(f"Authenticated as: {data.get('name')}")
    return f"urn:li:person:{data['sub']}"


def escape_text(text):
    """LinkedIn treats some characters as special formatting. Without escaping,
    a post can get cut off at the first '(' for example. '#' is left alone
    so hashtags keep working."""
    for ch in ["\\", "|", "{", "}", "@", "[", "]", "(", ")", "<", ">", "*", "_", "~"]:
        text = text.replace(ch, "\\" + ch)
    return text


def publish_post(token, author_urn, text):
    body = {
        "author": author_urn,
        "commentary": escape_text(text),
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": [],
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False,
    }
    resp = requests.post(
        f"{API_BASE}/rest/posts",
        headers={
            "Authorization": f"Bearer {token}",
            "LinkedIn-Version": LINKEDIN_VERSION,
            "X-Restli-Protocol-Version": "2.0.0",
            "Content-Type": "application/json",
        },
        json=body,
        timeout=30,
    )
    if resp.status_code != 201:
        sys.exit(f"ERROR publishing ({resp.status_code}): {resp.text}")
    post_id = resp.headers.get("x-restli-id")
    print(f"Published! Post ID: {post_id}")
    print(f"View it: https://www.linkedin.com/feed/update/{post_id}/")


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python post_to_linkedin.py <post-file> [--publish]")

    post_file = sys.argv[1]
    really_publish = "--publish" in sys.argv

    with open(post_file, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        sys.exit(f"ERROR: {post_file} is empty")

    token = get_token()
    author = get_person_urn(token)

    print("-" * 50)
    print(text)
    print("-" * 50)
    print(f"{len(text)} characters (LinkedIn limit: 3000)")

    if not really_publish:
        print("\nDRY RUN - nothing was posted. Add --publish to post for real.")
        return

    publish_post(token, author, text)


if __name__ == "__main__":
    main()

