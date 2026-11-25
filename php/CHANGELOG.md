# Changelog

## Unreleased

- Document the common browser installation and upgrade contract verified against MojDoktor and RasporedVoznji; retain the CLI-only starter boundary.

- Validate the core pack on PHP 8.2 and 8.4; require both core and Laravel jobs before release publication.

- Move SMTP, PWA, Web Push and optional-module selection helpers to php-plugins without changing their runtime interfaces.
- Retain the password and email validation helpers and the existing core-pack format; build and validate the core pack independently.
- Add a standalone Vanilla PHP single-admin starter with CLI setup, SQLite and session/CSRF protection; exercise setup and login from the actual archive.
- Add a native Laravel 13 skeleton recipe, without duplicating framework authentication.

## 0.1.0

- Initial PHP installer module selection, password helpers, SMTP, PWA and Web Push components.
- Selective source ZIP and build-only CI.
