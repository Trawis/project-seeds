# Browser installer reference contract

Status: reference guidance for consuming applications that need a browser-based installer. It is not implemented in PHP Seed. The Vanilla starter uses CLI initialization, and the Laravel starter is a native skeleton recipe. Neither provides a browser installer.

## When to use it

Use this contract when a consuming application must be installed on shared hosting without server-side Composer or SSH access, and therefore needs a first-run setup page. It describes presentation and acceptance requirements, not a common database or deployment implementation. Do not impose this hosting profile on every PHP project.

## Hosting profile

- Build an application-specific ZIP with VERSION, BUILD_ID, required runtime dependencies and locked Composer dependencies. Verify its checksum. Do not include private configuration, runtime state or test fixtures.
- Set the document root strictly to public/. Keep configuration, runtime data and implementation outside it; verify private paths are not served.
- The hosting owner temporarily restricts access before initial provisioning. CSRF is not proof of hosting ownership.
- Fresh setup runs in the browser, validates input, initializes the chosen database and first administrator, and records completion only after required checks pass. Persist a durable bootstrap latch so deleting accounts never reopens first setup. Preserve recoverable private state on failure.
- Upgrades require existing administrator credentials and backup confirmation, reject downgrades, apply only pending migrations, and preserve existing configuration, administrator, data and private keys.
- Never download executable code during installation. Verify external delivery and actual hosting separately.

## Presentation and behavior

A fresh installer can be organized in three sections: database, administrator and additional functions. Keep hosting instructions in documentation, not in the form. Use visible, accessible labels, an optional administrator display name, email and password confirmation. Server-side password validation must enforce a minimum of eight characters and the bcrypt byte limit; HTML maxlength is not sufficient.

Optional features such as SMTP, PWA, Push and search indexing start disabled. Enabling SMTP exposes its configuration; disabling it hides and disables unused inputs. Push is available only with PWA. Search indexing is application-owned, not a PHP plugin. Do not show controls for modules that are not included in the application build. The application owns CSRF, input validation, storage and authorization. The optional module form fragment in [Project Plugins](https://github.com/Trawis/project-plugins/tree/main/php) uses Croatian labels; replace them in the consuming application if another language is needed.

Recommended browser acceptance checks: viewport widths 1280, 390 and 320; hidden and visible SMTP fields; the Push/PWA dependency; password controls; consistent field spacing; and no horizontal overflow, in both light and dark appearance. Test the actual fresh installer without submitting real data, then separately exercise setup and upgrade using disposable databases and synthetic credentials.

## Ownership

- PHP Seed: this reference contract and the application starters.
- PHP Plugins: optional SMTP/PWA/Push module validation and implementation. A consumer may use its native framework's mail adapter.
- Consuming application: database and migrations, setup state machine, bootstrap/upgrade authorization, public routes, local configuration, session policy, business logic and feature availability.
- ZIP integrity: a generic verifier such as `verify_zip.py` in [Tools](https://github.com/Trawis/project-tools/tree/main/dev) can check archives and checksums; expected files, version, BUILD_ID and release policy stay with the consuming application.

## Limitations

This document does not supply installer code, stylesheets or browser tests. A browser installer needs an explicit security and integration design plus real tests before it can be described as implemented.
