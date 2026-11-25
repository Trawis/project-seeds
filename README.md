# Project Seeds

Reusable application starters and native framework recipes. Each technology directory is independently usable and versioned. Run its build and test commands from that directory. Nothing here is a runtime dependency of the projects you create.

| Technology | Contents | Docs |
|---|---|---|
| [PHP](php/) | Core password and email helpers, Vanilla single-admin starter, native Laravel 13 recipe | [README](php/README.md) · [integration](php/docs/INTEGRATION.md) · [changelog](php/CHANGELOG.md) |
| [Python](python/) | Standard-library CLI starter | [README](python/README.md) · [changelog](python/CHANGELOG.md) |
| [Unity](unity/) | Native Unity Hub 2D/3D recipes and a source-control overlay | [README](unity/README.md) · [validation](unity/docs/VALIDATION.md) · [changelog](unity/CHANGELOG.md) |
| [Web](web/) | Dependency-free static starter and native TypeScript, React, Angular and Next.js recipes | [README](web/README.md) · [changelog](web/CHANGELOG.md) |
| [.NET](dotnet/) | .NET 10 Console, Class Library, ASP.NET Core Web API and WinForms starters | [README](dotnet/README.md) · [changelog](dotnet/CHANGELOG.md) |

Optional PHP modules (SMTP, PWA, Web Push) are maintained in [Project Plugins](https://github.com/Trawis/project-plugins).

## Versions and distribution

Versions are per component; there is no repository-wide version. PHP core: 0.2.0 (proposed, unpublished), see [php/VERSION](php/VERSION). The intended distribution for packaged components is a versioned source ZIP with a SHA-256 sidecar. No release is published, and no workflow publishes automatically. The published [PHP Seed 0.1.0](https://github.com/Trawis/php-seed/releases/tag/v0.1.0) release stays unchanged.

## Validation

Each technology has its own workflow in [.github/workflows](.github/workflows/) (`php.yml`, `python.yml`, `unity.yml`, `web.yml`, `dotnet.yml`). All are read-only (`contents: read`) and none publishes anything.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Coding agents start from [AGENTS.md](AGENTS.md) and [.agents/project.md](.agents/project.md). `php/` and `unity/` have scoped `AGENTS.md` files.

Repository guidance is managed by [Repo Seed](https://github.com/Trawis/repo-seed) 6.17.0 (library profile). Update it only through its sync command; never hand-edit `.repo-seed-state.json` or managed files.

## Provenance

Each directory was imported unchanged from the source below (Git blobs and file modes verified), then adapted only where documented in this repository's history. The source repositories, their pull requests and their releases are unchanged.

| Directory | Source |
|---|---|
| `php/` | [php-seed#3](https://github.com/Trawis/php-seed/pull/3) at `a9dfaf2a9deed64501808d0e45fc0086f397e2f6` |
| `python/` | [python-seed#2](https://github.com/Trawis/python-seed/pull/2) at `2b8769fe67d4f746cd53061652fd65afe8eb9a9c` |
| `unity/` | [unity-seed#2](https://github.com/Trawis/unity-seed/pull/2) at `a575f380dbfb54fc9c632898b82a3d13144a908a` |
| `web/` | [web-seed#1](https://github.com/Trawis/web-seed/pull/1) at `dfac114f3f969b16e36a28429c5b1bb41c931302` |
| `dotnet/` | [dotnet-seed#1](https://github.com/Trawis/dotnet-seed/pull/1) at `9c57675786a41af9ee9c46e30ee5973f0c0aa2b8` |

Changes after import: PHP core version 0.2.0 and links to Project Plugins (`php/`), and CI paths adapted to this layout. Repo Seed managed files, sync state and source `.github/` files were not copied; guidance was adopted fresh at the root.

## License

Licensing is per directory. `php/`, `python/` and `unity/` include MIT `LICENSE` files, which are preserved as imported. `web/` and `dotnet/` have no license file because their sources declared none. No license is granted for them here.
