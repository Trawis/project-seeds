# PHP Seed

Framework-neutral PHP application foundation, based on [repo-seed](https://github.com/Trawis/repo-seed) development guidance. The existing password and email validation helpers are the first core component. The source pack includes a small [Vanilla PHP starter](templates/vanilla/README.md) with a CLI setup and single-admin login, and a [native Laravel starter recipe](templates/laravel/README.md). The pack itself is not a deployable application.

Optional SMTP, PWA, Web Push and their module-selection UI belong to [php-plugins](https://github.com/Trawis/php-plugins). Their paths and namespaces are unchanged; obtain an approved plugin package separately at development/build time.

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

The Vanilla PHP starter uses SQLite and CLI initialization. The Laravel recipe uses Laravel 13 and its native skeleton, not a complete admin installer. Existing consumers are unaffected. Existing consumer deployments do not change. A new release version is required before publishing the separated core package.

For shared-hosting applications, see the [verified browser installer reference contract](docs/INSTALLER-CONTRACT.md). This contract is not implemented by the current CLI starter.
