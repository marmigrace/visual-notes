# Agent instructions

Shared instructions for coding agents in this repository. Tool-specific files (`CLAUDE.md`, `.github/copilot-instructions.md`) point here.

## Start here

Read [Start here](https://marmigrace.github.io/engineering-standards/start-here/) before you change anything. In short:

1. **Intake first.** No work starts without an open issue raised through intake (the `intake` skill, or the [intake steps](https://marmigrace.github.io/engineering-standards/delivery/linked-issues/#raising-issues-through-intake)). Related issues share a `bundle:<name>` label.
2. **One ready issue at a time.** Take a `status:ready` issue with the `work-an-issue` skill or claim it by hand. Then branch from the default branch.
3. **Names and code.** Follow [naming](https://marmigrace.github.io/engineering-standards/delivery/naming-and-versioning/) and the [language profiles](https://marmigrace.github.io/engineering-standards/delivery/language-profiles/) for the files in this repository.
4. **Check before you push.** This repository has no single check command yet (baseline BL-04). Until it does, run `python3 <engineering-standards>/scripts/baseline_report.py --path . --tiers core` from a clone of engineering-standards. CI runs the same baseline check on every pull request.
5. **Pull request.** Draft PR into the default branch, fill in the template, one `Closes #n` line per issue. Never merge your own PR.
6. **Skills.** The shared [skill groups](https://marmigrace.github.io/engineering-standards/ai/shared-skills/) for this repository's type are turned on in `.claude/settings.json`. Install them once per clone.

## Project facts

- Repository type and level: Documentation or notes, level 1 (Standard shell). See [repository structure](https://marmigrace.github.io/engineering-standards/delivery/repository-structure/).

## Commands

- Setup: none
- Check: `python3 scripts/check.py` (everything that runs offline; CI adds the baseline check)
- Test: none: notes and media only

## Do not touch without approval

Ask a person before changing these, even when the issue seems to need it:

- CI and deploy workflows (`.github/workflows/`)
- Licence files
- Authentication, authorisation, cryptography, identity and network policy, wherever they appear
- Generated or vendored files

Add no new third-party dependency without approval.
