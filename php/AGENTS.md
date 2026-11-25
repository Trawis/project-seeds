# AGENTS.md

Scoped instructions for `php/`. They add to the root `AGENTS.md` and `.agents/project.md`.

- The core contains framework-neutral foundations (`auth/`), the Vanilla PHP starter and the native Laravel recipe. Applications own routes, database, UI, authorization, sessions, CSRF, storage, configuration and installation lifecycle.
- The Vanilla starter is single-admin and CLI-initialized. Never expose an unauthenticated web setup, and keep `setup.php` and `var/` outside `public/`.
- Keep the core helpers and the Vanilla starter compatible with PHP 8.2. Laravel 13 needs PHP 8.3+.
- Components are copied at development or build time. No dynamic plugin loading, remote runtime downloads or mandatory shared service.
- Do not bundle private state (`var/`, databases, sessions) or generated dependencies (`vendor/`) in the source pack. `tools/build-release.py` uses an explicit file list; update it and `tests/test_packaging.py` together.
- PHP Seed 0.1.0 is a published, immutable release that included the optional modules. Never reuse 0.1.0. The separated core is 0.2.0 and is distributed as `php-seed-v<version>-core.zip` plus its `.sha256` sidecar. Publishing requires owner approval.
- `docs/INSTALLER-CONTRACT.md` is a reference contract for browser installers in consuming applications. It is not implemented by the starters; do not describe it as implemented.
