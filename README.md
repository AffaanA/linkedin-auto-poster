# LinkedIn Auto-Poster

Publishes LinkedIn posts from Markdown files using LinkedIn's official Posts API.

## How it works
- Posts live in `posts/` as Markdown files
- `post_to_linkedin.py` reads a post and publishes it via the API
- The access token is read from the `LINKEDIN_TOKEN` environment variable (never stored in code)

## Usage
    pip install -r requirements.txt
    export LINKEDIN_TOKEN="..."
    python post_to_linkedin.py posts/01-intro.md            # dry run
    python post_to_linkedin.py posts/01-intro.md --publish  # publish

## Roadmap
- [x] Publish from a local script
- [ ] Scheduled publishing with GitHub Actions
- [ ] Token stored in GitHub Secrets
