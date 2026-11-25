# Changelog

## 0.2.0 - Unreleased

Proposed version for the separated core pack. Not published; publication requires separate approval.

- Document the common browser installation and upgrade contract verified against MojDoktor and RasporedVoznji; retain the CLI-only starter boundary.

- Validate the core pack on PHP 8.2 and 8.4 and generate the native Laravel skeleton in CI. No automatic release publishing.

- **Breaking:** Move SMTP, PWA, Web Push and optional-module selection helpers to [Project Plugins](https://github.com/Trawis/project-plugins/tree/main/php) (PHP plugins 0.1.0) without changing their runtime interfaces, paths or namespaces.
- Retain the password and email validation helpers. The core pack is now `php-seed-v<version>-core.zip` with a `.sha256` sidecar and an empty `modules.json` module list; build and validate it independently.
- Add a standalone Vanilla PHP single-admin starter with CLI setup, SQLite and session/CSRF protection; exercise setup and login from the actual archive.
- Add a native Laravel 13 skeleton recipe, without duplicating framework authentication.

## 0.1.0

- Initial PHP installer module selection, password helpers, SMTP, PWA and Web Push components.
- Selective source ZIP and build-only CI.
