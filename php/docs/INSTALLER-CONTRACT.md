# Shared browser installer contract

Status: verified reference from existing consumers, not an implemented browser installer in PHP Seed. The current Vanilla starter uses CLI initialization. The Laravel starter is a native skeleton recipe. Neither is a replacement for the existing application installers.

## Evidence and scope

The following application-owned files were reviewed at fixed commits:

- [MojDoktor installation guide](https://github.com/Trawis/MojDoktor/blob/92eed16ff6caeb226b1b9964a4d34d52056ec230/docs/INSTALLATION.md), [installer UI](https://github.com/Trawis/MojDoktor/blob/92eed16ff6caeb226b1b9964a4d34d52056ec230/src/public/installer.js), [browser test](https://github.com/Trawis/MojDoktor/blob/92eed16ff6caeb226b1b9964a4d34d52056ec230/tests/installer-browser.py).
- [RasporedVoznji installation guide](https://github.com/Trawis/RasporedVoznji/blob/d3db7b5c91d88e4f86735a5c1aff0de8cd9a2bb1/docs/INSTALLATION.md), [installer UI](https://github.com/Trawis/RasporedVoznji/blob/d3db7b5c91d88e4f86735a5c1aff0de8cd9a2bb1/src/setup/Installer.php), [browser test](https://github.com/Trawis/RasporedVoznji/blob/d3db7b5c91d88e4f86735a5c1aff0de8cd9a2bb1/tests/installer-browser.py).

Both applications support shared hosting without server-side Composer or SSH. They have identical setup.css content and effectively identical installer-browser tests (the files differ in trailing whitespace). They both call the existing PhpSeed module validator. This is evidence for a common installer presentation and acceptance contract, not for a common database or deployment implementation. Do not impose this hosting profile on every PHP project.

## Hosting profile

- Build an application-specific ZIP with VERSION, BUILD_ID, required runtime dependencies and locked Composer dependencies. Verify its checksum. Do not include private configuration, runtime state or test fixtures.
- Set the document root strictly to public/. Keep configuration, runtime data and implementation outside it; verify private paths are not served.
- The hosting owner temporarily restricts access before initial provisioning. CSRF is not proof of hosting ownership.
- Fresh setup runs in the browser, validates input, initializes the chosen database and first administrator, and records completion only after required checks pass. Persist a durable bootstrap latch so deleting accounts never reopens first setup. Preserve recoverable private state on failure.
- Upgrades require existing administrator credentials and backup confirmation, reject downgrades, apply only pending migrations, and preserve existing configuration, administrator, data and private keys.
- Never download executable code during installation. Verify external delivery and actual hosting separately.

## Presentation and behavior

For these Croatian-language consumers, the existing fresh installer uses three sections: database, administrator and additional functions. Keep hosting instructions in documentation, not in the form. Use visible, accessible labels, optional administrator display name, email and password confirmation. Server-side password validation must enforce minimum eight characters and the bcrypt byte limit; HTML maxlength is not sufficient.

SMTP, PWA, Push and search indexing start disabled. Enabling SMTP exposes its configuration; disabling it hides and disables unused inputs. Push is available only with PWA. Indexing is application-owned, not a PHP plugin. Do not show controls for modules that are not included in the application build. The application owns CSRF, input validation, storage and authorization.

The existing shared setup stylesheet supports light/dark appearance, compact native checkboxes and responsive layout. Browser acceptance checks cover viewport widths 1280, 390 and 320, hidden/visible SMTP fields, Push/PWA dependency, password controls, consistent field spacing and no horizontal overflow. Test the actual fresh installer without submitting real data, then separately exercise setup and upgrade using disposable databases and synthetic credentials.

## Ownership

- PHP Seed: reference installer contract, application starter and potential reusable presentation fixtures.
- PHP Plugins: optional SMTP/PWA/Push module validation and implementation. A consumer may use its native framework's mail adapter.
- Consumer: database and migrations, setup state machine, bootstrap/upgrade authorization, public routes, local configuration, session policy, business logic and feature availability.
- Dev Tools: generic ZIP integrity validation; expected files, version, BUILD_ID and release policy stay with the consumer.

The shared UI files and browser tests are candidates for extraction only after the relevant source ownership/license and compatibility are confirmed. The two source repositories are private and no license grant for those files was established during review. No consumer source or deployment is changed by this document. A browser installer needs an explicit security and integration design plus real tests before being claimed as implemented.
