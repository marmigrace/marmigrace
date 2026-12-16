# Good things we collect

A short, honest list of outside tools, repos and ideas we looked at, with a verdict for each. It is a record of decisions, not an endorsement list. Nothing here is installed because it is listed.

## How to add an entry

1. Vet it read-only first. Use `gh api` or the web view. Do not clone, install or run it.
2. Record these facts: licence (SPDX), maintainer (person or organisation), last push date, stars and open issues, and what it executes (install scripts, hooks, `npx`, `curl | sh`, network calls, files it writes outside its own folder).
3. Pick one verdict:
   - **adopted**: we use it as is.
   - **trial**: only in a throwaway container, pinned to a commit, network off where possible.
   - **idea only**: we read it and reimplement the idea ourselves.
   - **skipped**: not useful or not safe enough. Say why.
   - **index**: a list that points to other things.
4. Write who decided and when (the owner approves any new dependency).
5. Mark anything you could not check as `unverified`. Do not guess.
6. Add one table row. Keep the "what it gives us" cell to one line.

Rules that apply to every entry: no new dependency without owner approval, delivery by draft PR only, the owner merges, and an independent reviewer checks the exact head commit.

## In use

Tools we actually use today. Repo URLs were checked with `gh api` on 2026-12-16 (all public). Versions come from the local plugin install record. CLI tools have no recorded pin (unverified).

| Name | GitHub repo | What we use it for | Version / pin | Licence |
|---|---|---|---|---|
| Official plugin marketplace (code-review, commit-commands, security-guidance, github, frontend-design and others) | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Review, commit and security-hint plugins | code-review 1.0.1, commit-commands 1.0.1, security-guidance 2.0.27 | Apache-2.0 |
| ecc (Everything Claude Code) | [affaan-m/ECC](https://github.com/affaan-m/ECC) | Specialist agents, skills and hooks | 2.2.3 | MIT |
| superpowers | [obra/superpowers](https://github.com/obra/superpowers) | Planning, debugging and TDD skills. Installed via the official marketplace; source repo inferred | 7.0.2 | MIT |
| tdd-guard | [nizos/tdd-guard](https://github.com/nizos/tdd-guard) | Hook that enforces test-first work | 1.3.0 | MIT |
| caveman | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Terse output mode | 5.1.0 | Apache-2.0 |
| claude-mem | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Memory across sessions | 17.2.4 | Apache-2.0 |
| pstack | [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) | Review and workflow skills | 0.9.176 | MIT |
| agent-skills | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Engineering practice skills | 0.6.19 | MIT |
| Trail of Bits skills | [trailofbits/skills](https://github.com/trailofbits/skills) | Security review and analysis skills | pinned by commit in plugin record | CC-BY-SA-4.0 |
| GitHub CLI (`gh`) | [cli/cli](https://github.com/cli/cli) | PRs and repo reads | unverified | MIT |
| Terraform | [hashicorp/terraform](https://github.com/hashicorp/terraform) | Infrastructure as code | unverified | non-standard (API reports NOASSERTION); check before reuse |
| Azure CLI | [Azure/azure-cli](https://github.com/Azure/azure-cli) | Azure operations | unverified | MIT |
| Open Policy Agent | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Policy checks | unverified | Apache-2.0 |
| Checkov | [bridgecrewio/checkov](https://github.com/bridgecrewio/checkov) | IaC scanning | unverified | Apache-2.0 |
| ShellCheck | [koalaman/shellcheck](https://github.com/koalaman/shellcheck) | Shell script lint | unverified | GPL-3.0 |
| uv | [astral-sh/uv](https://github.com/astral-sh/uv) | Python environments and runs | unverified | Apache-2.0 |

No MCP servers are declared in the engineering repos' project settings (checked 2026-12-16).

## Entries

Dates are when we assessed the entry (YYYY-MM-DD).

| Name / link | What it gives us | Licence | Verdict | Added | Where we used it |
|---|---|---|---|---|---|
| [Department of Internal Arguments](https://github.com/ChiefGyk3D/department-of-internal-arguments) | Best idea source: reviewer-persona evals, sha256 drift markers, a CI `--check` gate, revert-the-fix mutation check. Its own docs say its 28 evals were never run against a model. | Apache-2.0 | idea only | 2026-12-16 | Ideas feed our own Python checkers. Its pre-commit hook downloads gitleaks with curl, so we do not copy that hook. |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | Index of Claude Code tools, used as the source for the shortlist. | none declared (GitHub reports NOASSERTION) | index | 2026-12-16 | Link only. With no declared licence we do not copy its text. |
| [claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) (shanraisshan) | Curated index of practices. Individual maintainer, about 70k stars, last push 2026-12-15 (as of 2026-12-16). Links to official docs, staff posts and opinion. | MIT | idea only (8-item adopt-list drafted) | 2026-12-16 | Gap analysis against our standards, with a cost and risk check per item. Which items the owner has approved: unverified. |
| [Markdoc](https://github.com/markdoc/markdoc) | Tag-based Markdown extension. | MIT | skipped | 2026-12-16 | Needs a Node renderer, and literal tags show up as text on GitHub. |
| [Badges4-README.md-Profile](https://github.com/alexandresanlim/Badges4-README.md-Profile) | Ready-made badge snippets. | MIT | adopted | 2026-12-16 | Used for the badges on our profile README. |
| [SkillSpector](https://github.com/NVIDIA/SkillSpector) (NVIDIA) | Static scan of skills and MCP configs, 71 patterns, SARIF output. Large dependency tree. It calls OSV.dev and can use an LLM stage. | Apache-2.0 | trial | 2026-12-16 | Not yet run. Plan: throwaway container, network off, `--no-llm`, then port the best rules. |
| [Claude Code Safety Net](https://github.com/kenryu42/claude-code-safety-net) | PreToolUse hook that blocks destructive git and file commands. Runs on every command. | MIT | trial (read code first) | 2026-12-16 | Not yet used. Read the source and pin a commit before any trial. Fallback: port its rule list to our own hook. |
| [ccusage](https://github.com/ccusage/ccusage) | Usage and cost by day, session and 5-hour block. | MIT | idea only | 2026-12-16 | `npx` runs unpinned remote code over local transcripts. We would sum the usage fields with our own stdlib script instead. |
| [Gryph](https://github.com/safedep/gryph) | Hook policy in YAML plus an audit log. | Apache-2.0 | skipped | 2026-12-16 | `curl \| sh` installer, edits global settings, sits in the permission path. We may reuse the YAML policy shape. |
| [Ctxlint](https://github.com/ctxlint/Ctxlint) | Lints context files for stale references. | MIT | skipped | 2026-12-16 | Last push 2026-04-13, and the idea is covered by a short checker. |
| [BlockWatch](https://github.com/mennanov/blockwatch) | Checks that linked files change together. | MIT | idea only | 2026-12-16 | A 40-line Python co-change check does the same job. |
| [Schliff](https://github.com/Zandereins/schliff) | Deterministic score for instruction files. Small project, one maintainer. | MIT | idea only | 2026-12-16 | We may reimplement 5 to 8 structural checks. Revisit if it gains users. |
| [ECC-tutorial](https://github.com/az9713/ECC-tutorial) (az9713) | Docs and a runnable demo that shows the three ECC layers (skill, agent, hook) catching five planted bugs. A detached copy of upstream ECC, last push 2026-09-17. | MIT | idea only | 2026-12-16 | Read the demo write-up and concept docs. We already use the ECC plugin, so we install nothing from this repo. |

## Notes

- Star counts and push dates change. Treat them as a snapshot at the date added.
- We did not check the licences of nested dependencies, or whether any tool contacts the network beyond what its README says.
- Consider whether the verdict still holds when a tool changes owner, adds a hook, or changes its install method.
