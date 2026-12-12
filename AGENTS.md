# Agent instructions

Shared instructions for coding agents in this repository. Tool-specific files (`CLAUDE.md`, `.github/copilot-instructions.md`) point here.

## Start here

Read [Start here](https://marmigrace.github.io/engineering-standards/start-here/) before you change anything. In short:

1. No work starts without an open issue raised through intake (the `intake` skill, or the [intake steps](https://marmigrace.github.io/engineering-standards/delivery/linked-issues/#raising-issues-through-intake)). Related issues share a `bundle:<name>` label.
2. Work one ready issue at a time. Take a `status:ready` issue with the `work-an-issue` skill or claim it by hand, then branch from the default branch.
3. Follow [naming](https://marmigrace.github.io/engineering-standards/delivery/naming-and-versioning/) and the [language profiles](https://marmigrace.github.io/engineering-standards/delivery/language-profiles/) for the files in this repository.
4. Check before you push. Run `python3 scripts/check.py`: it checks links, images and alt text, and that the certifications banner matches `data/certifications.json` (`python3 scripts/render_certifications.py` regenerates it). CI runs the baseline check on every pull request.
5. Open a draft PR into the default branch, fill in the template and add one `Closes #n` line per issue. Never merge your own PR.
6. Skills. The shared [skill groups](https://marmigrace.github.io/engineering-standards/ai/shared-skills/) for this repository's type are turned on in `.claude/settings.json`. Install them once per clone.

## Project facts

- Repository type and level: Documentation or notes, level 1 (Standard shell). See [repository structure](https://marmigrace.github.io/engineering-standards/delivery/repository-structure/).

## Commands

- Setup: none
- Check: `python3 scripts/check.py` (everything that runs offline; CI adds the baseline check)
- Test: none: profile README only
- Certifications: edit `data/certifications.json`, then run `python3 scripts/render_certifications.py`

## Do not touch without approval

Ask a person before changing these, even when the issue seems to need it:

- CI and deploy workflows (`.github/workflows/`)
- Authentication, authorisation, cryptography, identity and network policy, wherever they appear
- Generated or vendored files

Add no new third-party dependency without approval.
