Two days ago I said I'd share the repo once my LinkedIn posting pipeline was running.

It's running. This post was published by GitHub Actions on a schedule, without me touching LinkedIn.

How it works:
✅ Posts are Markdown files waiting in a queue folder in a GitHub repo
✅ A cron-scheduled GitHub Actions workflow runs every Tuesday and Thursday
✅ A Python script publishes the next post through LinkedIn's official API
✅ The post file is moved to a published folder and committed back, so nothing is ever posted twice
✅ The access token lives in GitHub Secrets, and a final step alerts me before it expires

Things I learned building it:
→ GitHub Actions cron runs on UTC, so I had to convert my schedule from Pakistan time
→ Git doesn't track empty folders, so the queue folder needs a placeholder file
→ A dry-run option on manual runs means I can test the whole workflow without posting anything

It's a small project, but it uses the same ideas as real CI/CD: automation, scheduling, secrets management, and building in safety checks.

Repo: https://github.com/AffaanA/linkedin-auto-poster

What would you add next? I'm thinking about image support.

#DevOps #GitHubActions #CICD #Python #Automation #LearningInPublic
