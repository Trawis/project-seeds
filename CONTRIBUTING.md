# Contributing

1. Start from an updated `main` and use a `feature/<short-kebab-description>` branch with a focused pull request back to `main`.
2. Read [.agents/project.md](.agents/project.md) and the scoped `php/AGENTS.md` or `unity/AGENTS.md` when working there, then the affected component's README and `CONTRIBUTING.md`.
3. Keep components independent. Change one component's code, version and changelog together, and do not introduce a repository-wide version.
4. Run that component's validation (listed in `.agents/project.md`) and report anything not run, such as checks that need an SDK, editor or privileged host.
5. Do not add publishing, release or deployment automation without explicit owner approval.

## Adding or changing a starter

- [ ] The starter's README states the supported runtime and tool versions, setup or generation steps, validation commands and what is not validated.
- [ ] The technology's workflow builds or smoke-tests the starter, or the README explains why it cannot (for example, a licensed editor is needed).
- [ ] The validation table in the top-level [README](README.md#validation) lists the starter, its CI job and its limits.
- [ ] Generator recipes pin the generator version; generated projects are not committed here.
- [ ] The component's `CHANGELOG.md` is updated.

Agent guidance comes from [Repo Seed](https://github.com/Trawis/repo-seed) and is managed by `scripts/sync-docs.py`. Do not hand-edit managed files or `.repo-seed-state.json`; change project facts in `.agents/project.md` or a scoped `AGENTS.md`.
