# Vanilla PHP starter

A minimal single-administrator PHP application with SQLite, password login, logout, CSRF protection and server-side sessions. PHP 8.2+ with mbstring and pdo_sqlite; PHP 8.4 recommended. No Composer dependencies or optional modules.

## Assemble

From the extracted PHP Seed core pack (or checkout), copy the template and the existing authentication helper into a new directory:

```sh
cp -R templates/vanilla my-app
mkdir my-app/auth
cp auth/Password.php my-app/auth/
cd my-app
```

## Initialize

Run as the account that will run PHP, in a private terminal. The CLI setup accepts three lines on standard input: email, password, confirmation. Do not put passwords in shell arguments or history. Example using Bash:

```sh
read -r -p "Admin email: " email
read -rs -p "Password: " password; printf '\n'
read -rs -p "Confirm: " confirmation; printf '\n'
printf '%s\n' "$email" "$password" "$confirmation" | php setup.php
unset email password confirmation
```

Setup creates private var/ storage and a single admin account. Re-running setup cannot replace the account. There is no public registration or web installer in this baseline. Back up private storage before changes; do not delete the database as an upgrade mechanism.

## Local development

```sh
PHP_SEED_LOCAL=1 php -S 127.0.0.1:8080 -t public
```

Visit http://127.0.0.1:8080/ and sign in. Local HTTP is accepted only by the PHP development server on loopback with this explicit flag.

For deployment, use a real HTTPS web server with document root strictly set to public/, PHP error display disabled, private var/ writable by the dedicated PHP account, and trustworthy HTTPS server configuration. Do not expose the project root. The template includes a 30-minute session idle timeout and a simple global login throttle (10 attempts in a five-minute window). This suits a small single-admin starting point, not a multi-user or high-availability authentication service. Configure request-size limits, network throttling, backup/recovery, monitoring and the application's authorization policy before exposing it publicly. No automated recovery, database migration framework or production hosting acceptance is supplied.

Optional modules can be integrated from [Project Plugins](https://github.com/Trawis/project-plugins/tree/main/php) during development/build. Never download executable code during setup. The generated application owns its integration and configuration.
