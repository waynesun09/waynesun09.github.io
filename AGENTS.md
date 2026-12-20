# AGENTS.md

Rules for any agent working in this repo. It serves a public GitHub Pages site, so everything committed here is public.

## What may be published

- Pages are built from a private source copy, then scrubbed into a public edition before they are committed here. Edit the source and rebuild; do not hand-edit only the public copy.
- Never publish: employer or internal product names, internal hostnames or URLs, colleague names, private repo names or local paths, security findings or advisories, billing, plan or token details, or private artifact links.
- Credit other people's work as theirs, without naming colleagues.
- Claims a reader could doubt carry a numbered citation. Private sources are described as "not public", never linked.
- Each page says it is AI-assisted and names the models that wrote and reviewed it.

## Before committing

- Run `pre-commit run --all-files`. The `check-public-content` hook blocks local paths, personal emails, private artifact links, and any pattern listed in `.sensitive-patterns.local`. That file is git-ignored and holds the private names; never commit it or copy its contents anywhere public.
- Render changed pages in a browser and look at every figure.

## Git

- Commit with `git commit -s`, as the GitHub noreply address set in this clone's git config. Never use a work email.
- Add an `Assisted-by:` trailer naming the AI models used; no `Co-Authored-By` trailers.
- History on `main` only moves forward: no force-push, no rewriting published commits, no branch or repo deletion. Deletes are the owner's manual step.
