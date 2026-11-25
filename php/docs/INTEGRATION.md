# Integration

Copy the core source components into the private consumer root at development/build time. Use PhpSeed\Auth\Password::email(), Password::hash() and Password::verify() for email validation and password hashing where appropriate. The host owns session handling, rate limiting, DB, installer lock, authorization, CSRF protection and one-time bootstrap. Laravel consumers may use their native authentication facilities.

## Optional modules

SMTP, PWA, Web Push and their optional installer form are maintained by [php-plugins](https://github.com/Trawis/php-plugins). Select and copy the required components from an approved plugin source package at development/build time. The existing installer/ and modules/ paths and PhpSeed namespaces remain unchanged. Follow that package's integration documentation and module requirements; Web Push still requires PWA.

Install and lock only the selected Composer dependencies in the consuming application and bundle vendor/ in its deployable ZIP. Never download code during web setup. Disabled modules must not register routes, jobs or assets.

## Scope

The source pack contains the Vanilla PHP starter and native Laravel recipe; follow their own assembly, setup and deployment instructions. The core pack itself is not a deployable application. This separation does not modify existing consumer deployments. Keep the PHP Seed 0.1.0 release unchanged; use a new version when publishing the separated package.
