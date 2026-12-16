# Project Seeds

Small, independently usable application starters and native framework recipes. Copy one directory to start a new project. Nothing here is a runtime dependency of the projects you create, and there is no shared framework.

See the [ecosystem architecture and compatibility contract](https://github.com/Trawis/repo-seed/blob/main/docs/project/architecture.md)
for the boundaries between Repo Seed, Project Seeds, Project Plugins, and Project Tools.

## When to use it

Use a seed when you want a minimal, validated starting point that follows each platform's native tooling, such as Composer, Vite, the Angular CLI, create-next-app, Unity Hub or the .NET SDK, instead of a custom generator. If you need a full application framework, use that framework's own starter instead.

## Starters

| Technology | Contents | Requirements | Docs |
|---|---|---|---|
| [PHP](php/) | Password and email helpers, Vanilla single-admin starter, native Laravel 13 recipe | PHP 8.2+ (8.4 recommended); Laravel needs PHP 8.3+ and Composer | [README](php/README.md) · [integration](php/docs/INTEGRATION.md) · [changelog](php/CHANGELOG.md) |
| [Python](python/) | Standard-library CLI starter | Python 3.14 (validated in CI) | [README](python/README.md) · [changelog](python/CHANGELOG.md) |
| [Unity](unity/) | Native Unity Hub 2D/3D recipes and a source-control overlay | Unity Hub and editor | [README](unity/README.md) · [validation](unity/docs/VALIDATION.md) · [changelog](unity/CHANGELOG.md) |
| [Web](web/) | Dependency-free static starter and native TypeScript, React, Angular and Next.js recipes | Node.js 24 LTS for the framework recipes | [README](web/README.md) · [changelog](web/CHANGELOG.md) |
| [.NET](dotnet/) | Console, Class Library, ASP.NET Core Web API and WinForms starters | .NET 10 SDK; WinForms runs on Windows | [README](dotnet/README.md) · [changelog](dotnet/CHANGELOG.md) |

Optional PHP modules (SMTP, PWA, Web Push) are maintained separately in [Project Plugins](https://github.com/Trawis/project-plugins).

## Usage

1. Pick a starter and read its README.
2. Copy that directory, or run its native generator recipe, into a new repository.
3. Rename the sample project, namespaces and identifiers.
4. Run the starter's validation commands, listed in its README, before adding your own code.

Starters contain no credentials, production endpoints or deployment configuration. Configure those in your own project.

## Validation

Every starter's README states its runtime, setup or generation steps and validation commands. Each technology has a read-only workflow in [.github/workflows](.github/workflows/) that runs on pull requests and on `main`. Checks fit each technology, so they differ: a build, a smoke run, generated-project tests or file checks.

| Starter | Runtime | CI job | What CI proves | Not validated |
|---|---|---|---|---|
| [PHP core and Vanilla](php/templates/vanilla/) | PHP 8.2, 8.4 | `php.yml` / `build` | PHP lint, smoke test, pack builder tests, core pack build and checksum | Browser login flow, production web server |
| [Laravel](php/templates/laravel/) | PHP 8.4, Composer | `php.yml` / `laravel` | Native Laravel 13 skeleton generates with a lockfile and its tests pass | Application code, database, deployment |
| [Python CLI](python/templates/cli/) | Python 3.14, Linux and Windows | `python.yml` / `validate` | `--help`, a sample run, unit tests, compilation | Other Python versions |
| [Unity 2D](unity/templates/2d/), [3D](unity/templates/3d/) | Unity 6.3 (not in CI) | none | Not automated: a licensed Unity editor is required. Follow [validation](unity/docs/VALIDATION.md) by hand | Editor import, Play Mode, Edit Mode, player builds |
| [Unity overlay](unity/templates/common/) | Python, Git | `unity.yml` / `validate` | The ignore rules exclude caches and keep source and locks in a disposable repository | n/a |
| [Static web](web/templates/static/) | Any browser | `web.yml` / `static` | JavaScript syntax, and that the stylesheet and script the HTML links exist | Rendering in browsers |
| [TypeScript](web/templates/typescript/), [React](web/templates/react/), [Angular](web/templates/angular/), [Next.js](web/templates/nextjs/) | Node 24 LTS | `web.yml` / `framework` | The pinned generator runs in a clean directory, `npm ci` and `npm run build` succeed | Dependency versions resolved on other dates, hosting |
| [.NET Console](dotnet/templates/console/), [Library](dotnet/templates/library/) | .NET 10 SDK | `dotnet.yml` / `portable` | Release build, sample output and exit code, library smoke run | Unit-test framework (none is included) |
| [.NET Web API](dotnet/templates/webapi/) | .NET 10 SDK | `dotnet.yml` / `portable` | Publish, then `/health` and `/api/status` on loopback | TLS, authentication, storage |
| [.NET WinForms](dotnet/templates/winforms/) | .NET 10 SDK, Windows | `dotnet.yml` / `desktop` | Release build on Windows | Interactive desktop testing |

## Versions and distribution

Versions are per component, with no repository-wide version. The PHP core is versioned in [php/VERSION](php/VERSION) (0.2.0, unreleased). The intended distribution for packaged components is a versioned source ZIP with a SHA-256 sidecar. No releases have been published from this repository, and no workflow publishes automatically.

## Security

See [SECURITY.md](SECURITY.md) and each component's `SECURITY.md`. Starters are source starting points. Your application owns its authentication, authorization, secret storage and hosting configuration.

## Limitations

The starters are intentionally minimal. They are not complete applications, and they are not tested against any particular production deployment.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Coding agents start from [AGENTS.md](AGENTS.md) and [.agents/project.md](.agents/project.md). `php/` and `unity/` have scoped `AGENTS.md` files. Agent guidance is managed by [Repo Seed](https://github.com/Trawis/repo-seed) (library profile); update it only through its sync command.

## License

Each technology directory includes its own MIT `LICENSE` file.
