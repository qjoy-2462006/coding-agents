---
name: deployment
description: Prepare a project for deployment and manage the full deploy lifecycle — initial deployment versus subsequent auto-deployments. Covers GitHub repo setup with gh CLI, deployment configuration files, pre-deploy final checks, and platform-specific steps (DigitalOcean App Platform with MCP, Vercel, or VPS + Nginx). Use when the user asks to deploy, publish, ship, put live, set up auto-deploy, prepare for production, or connect a repo to a hosting platform.
---

# Deployment Skill

Deployment is project- and domain-aware but not domain-specific. Read the
selected domain pack for data sensitivity, migrations, backups, transactions,
and operational requirements before choosing a platform.

## Repository workflow

For the current repository, use the documented workflow in GIT_WORKFLOW.md:
update develop, create a feature/area-description branch, make reviewable
Conventional Commits, push the feature branch, and merge through a pull
request into develop. Do not deploy unreviewed or known-broken work.

Prepare a project for deployment and drive it to a live state. Capture the
choices made (platform, region, database, domain, MCPs used) so future agents
don't have to re-derive everything from scratch.

## Scope decision (ask if unclear)

- **Frontend-only** → usually Vercel or static hosting + CDN.
- **Backend API** → PaaS (DigitalOcean App Platform, Railway, Render, Fly) or
  VPS + Nginx + PM2.
- **Full-stack with DB** → platform that supports all three, or split across
  services.
- **Mobile** → out of scope here; point the user to EAS / App Store / Play
  Store and Expo's skills (https://docs.expo.dev/skills/).

## Universal pre-flight (do this before ANY platform)

1. **Git repo clean** — `git status` must be clean. Follow GIT_WORKFLOW.md for
   the current repository: update `develop`, create a
   `feature/<area>-<description>` branch, push it, and merge through a
   reviewed pull request into `develop`. Deploy from the agreed integration
   branch unless the user says otherwise.
2. **README.md exists and is accurate** — project overview, setup, env vars,
   run commands. Platforms often surface it.
3. **`.gitignore` exists** — excludes `.env`, `node_modules`, `dist`, DB files,
   secrets. Real secrets live only in the platform's environment settings.
4. **`.env.example` exists** — lists every required env var with placeholder
   values. The user will copy this into the platform's env config.
5. **Build passes locally** — run the project's build command (`npm run build`,
   etc.) and fix failures before deploying.
6. **Tests pass locally** — run the relevant suite (see the `test` skill);
   don't deploy known-broken code.
7. **Ask the user for secrets** — JWT secrets, DB URLs, API keys, etc. Never
   bake them into the repo. For first-time deploys, explicitly ask:
   - Which branch to deploy?
   - Region preference? (book uses Singapore `sgp`)
   - Database: go straight to production DB, or start with a test/staging DB?
   - Domain: default platform domain first, or custom domain now?
   - CORS origins: lock down from `*` to the real frontend URL.

## Platform A — DigitalOcean App Platform (book's primary example)

Best when you want frontend + backend + managed DB with auto-deploy on GitHub
push, and you're willing to use DO's MCP for agent-driven management.

1. User creates the DO account, connects GitHub (grant access to only the
   specific repo, not all repos), and creates a Personal Access Token with
   Custom Scopes limited to Apps + Databases — user does the token creation
   themselves in the DO dashboard (Account → API); do not do this for them.
2. Configure DigitalOcean MCP in the agent using that token (see the
   `mcp-server-starter` skill and the selected project's documentation for MCP
   config patterns). Only add
   the MCPs needed: apps, databases, docs.
3. Generate deployment config — a `.do/app.yaml` (or equivalent) describing
   frontend static build + Nginx/CDN, backend Node service, database, env vars,
   and the GitHub source with auto-deploy enabled.
4. **Initial deployment** — distinct from auto-deploy: this is the one-time
   wiring of repo → app → database → env. Walk through it carefully, verify
   each service comes up, then run a smoke test on the live URL.
5. **Subsequent auto-deployments** — after the first deploy, a `git push` to
   the tracked branch triggers a rebuild + redeploy. No manual steps. If an
   update changes server env or config needs, call this skill again to adjust
   the deployment config.
6. **Record the outcome** — append a "Deployment Record" section (or update the
   skill's own reference) with: platform, region, repo/branch, services
   created, MCPs used, env vars set, live URLs, and any issues hit + fixes.

## Platform B — Vercel (simplest for frontend)

1. `gh auth login` must be done; create the repo with `gh repo create <name>
   --private --source=. --push` if not already on GitHub.
2. User connects GitHub to Vercel (vercel.com → Import → Continue with GitHub).
3. Import the repo; Vercel auto-detects Vite/Next/etc. Set any env vars in the
   Vercel dashboard.
4. Deploy → get a `*.vercel.app` URL. Later pushes to the tracked integration
   branch auto-deploy.
5. Optional: attach a custom domain from the Vercel dashboard.

## Platform C — VPS + Nginx (Book 2's manual approach)

Only when the user explicitly wants full control / their own server.

1. Provision a VPS (e.g. DigitalOcean Droplet): region near users, Ubuntu LTS,
   appropriate CPU/RAM, SSH key auth (not password if possible).
2. `ssh root@<ip>` → `apt update && apt install nginx` → verify default page.
3. Build the frontend locally (`npm run build` → `dist/`) and `scp`/`rsync` it
   to `/var/www/html/` (or the Nginx site's root).
4. Backend: install Node, run the built server under PM2, reverse-proxy it
   from Nginx. Configure HTTPS (certbot / Let's Encrypt).
5. This path has many manual steps — delegate each to the agent where possible,
   but the user must handle server credentials and DNS.

## Reporting

After any deploy, report: live URL(s), what was deployed (commit/branch),
platform, and any post-deploy verification done (HTTP 200, health endpoint,
login smoke test). If something failed, report the error and the fix applied —
do not silently retry forever.
