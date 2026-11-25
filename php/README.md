# PHP Seed

Framework-neutral PHP application foundation, based on [repo-seed](https://github.com/Trawis/repo-seed) development guidance. The existing password and email validation helpers are the first core component. The source pack includes a small [Vanilla PHP starter](templates/vanilla/README.md) with a CLI setup and single-admin login, and a [native Laravel starter recipe](templates/laravel/README.md). The pack itself is not a deployable application.

Optional SMTP, PWA, Web Push and their module-selection UI belong to [Project Plugins](https://github.com/Trawis/project-plugins/tree/main/php). Their paths and namespaces are unchanged; obtain an approved plugin package separately at development/build time.

## Build

PHP 8.4 recommended (8.2 minimum), with mbstring. Python 3.10+ is needed only for the source-pack builder.

```sh
python3 tools/build-release.py
python3 tools/build-release.py --modules none
php tests/smoke.php
python3 -m unittest discover -s tests -v
```

Both build commands produce the core source pack. Plugin selection has moved to the separate plugin builder; non-core selections are rejected here. Consumers own their application, install and lock their required Composer dependencies at build time, and bundle vendor/ in their deployable release. Never download executable code during web setup.

See [integration](docs/INTEGRATION.md), [changelog](CHANGELOG.md) and [security](SECURITY.md).

## Scope

The Vanilla PHP starter uses SQLite and CLI initialization. The Laravel recipe uses Laravel 13 and its native skeleton, not a complete admin installer. Existing consumer deployments do not change.

## Versioning and distribution

This component is versioned independently in [VERSION](VERSION). The separated core is proposed as 0.2.0, because removing the optional modules is a breaking change from the published [PHP Seed 0.1.0](https://github.com/Trawis/php-seed/releases/tag/v0.1.0) release, which stays unchanged. The intended distribution is the versioned source archive `php-seed-v<version>-core.zip` with its SHA-256 sidecar, verified with `sha256sum -c`. No release is published and CI does not publish automatically.

For shared-hosting applications, see the [verified browser installer reference contract](docs/INSTALLER-CONTRACT.md). This contract is not implemented by the current CLI starter.
