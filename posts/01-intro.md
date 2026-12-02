This post wasn't published from the LinkedIn app.

It was published by a Python script I wrote, using LinkedIn's official API.

Over the last month I've been sharing my Inventory Manager DevOps journey phase by phase. Posting manually every time made me realise: this is a repeated task. And repeated tasks are exactly what DevOps engineers automate.

So I started a small side project: a LinkedIn auto-poster.

What's working today:
✅ A LinkedIn developer app with the Share on LinkedIn permission
✅ An OAuth access token kept in an environment variable, never in the code
✅ A Python script that reads a post from a Markdown file and publishes it through the Posts API
✅ A dry-run mode, so I can preview every post before it goes live

What I learned along the way:
→ Git Bash and PowerShell set environment variables differently
→ In Bash, a backslash in a Windows path is an escape character, not a folder separator
→ LinkedIn treats characters like ( ) and @ as formatting, so the text has to be escaped or the post gets cut off

What's next:
The posts will live in a GitHub repo, and a GitHub Actions workflow will publish them on a schedule, with the token stored in GitHub Secrets.

I'll share the repo once the pipeline is running.

Have you automated something small in your own workflow? I'd love to hear what it was.

#DevOps #Python #GitHubActions #Automation #LearningInPublic
