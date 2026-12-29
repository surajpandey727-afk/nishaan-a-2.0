# Releasing to nishaan-a.com

The live site is the Vercel project `nishaan-a`. DNS is on Cloudflare and e-mail is Google; neither changes for a release. Pushing to GitHub updates the GitHub Pages preview only.

1. `python deploy/build_live.py` writes `dist/` (only the files the site uses, plus security headers, redirects, 404, robots and sitemap).
2. Once per computer: copy a `.vercel/project.json` for the project into `dist/.vercel/` (the build keeps it afterwards).
3. In `dist/`: `vercel deploy --prod --skip-domain --yes`, check it with `vercel inspect <url>`, then `vercel promote <id> --yes`.

Undo: `vercel promote <previous id> --yes`. Full offline backups are kept outside this repository.
