# Project Seeds

Independently usable application starters and native framework recipes. Each technology directory is a separate component with its own README, CHANGELOG, tests and CI workflow. Downstream projects copy a starter; they never depend on this repository at runtime.

Consolidated from php-seed, python-seed, unity-seed, web-seed and dotnet-seed. Exact source commits are listed in the root `README.md`; those repositories and their releases stay unchanged.

## Repository rules

- Keep directories independent. Do not add a shared runtime, generator, plugin loader, theme, API client or framework abstraction without a demonstrated need.
- Prefer native generators (Composer/Laravel, Vite, Angular CLI, create-next-app, Unity Hub, .NET SDK) over copied generated projects. Keep bootstrap CLI versions explicit in recipes and CI.
- Versions are per component (`php/VERSION`). There is no repository-wide version. No release, tag or publishing workflow without separate owner approval.
- Optional PHP modules (SMTP, PWA, Web Push) live in [project-plugins](https://github.com/Trawis/project-plugins), not here.
- Documentation is English; existing Croatian setup labels are preserved.
- GitHub Flow: feature branches from `main`, focused pull requests.

## Components

| Directory | Runtime | Validate from the directory | Notes |
|---|---|---|---|
| `php/` | PHP 8.2 minimum, 8.4 recommended | `php tests/smoke.php`, `python3 -m unittest discover -s tests -v`, `python3 tools/build-release.py` | See `php/AGENTS.md`. Core version 0.2.0 (proposed, unpublished). |
| `python/` | Python 3.14 in CI | in `templates/cli`: `python -m unittest discover -s tests -v`, `python -m py_compile main.py tests/test_main.py` | Standard library only; no third-party dependencies. |
| `unity/` | Unity Hub / editor (not in CI) | `python -m unittest discover -s tests -v` | See `unity/AGENTS.md`. |
| `web/` | Node 24 LTS baseline | CI generates and builds each recipe in a temporary directory | Static starter stays dependency-free. Commit lockfiles in generated applications, not generated projects here. |
| `dotnet/` | .NET 10 LTS SDK | `dotnet build dotnet/templates/<template>/<Project> -c Release` | Native SDK features only; nullable and implicit usings on. WinForms builds and runs on Windows only. No third-party packages. |

The old `v6.0.3` repo-seed-pack releases in python-seed and unity-seed predate those projects and are not Python or Unity packages.
