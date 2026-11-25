# Laravel starter

Use Laravel's native project skeleton, not a copy of an existing application or a second framework. For new projects choose Laravel 13 (PHP 8.3+; PHP 8.4 recommended). The existing core helpers remain PHP 8.2-compatible. The older Laravel 12 line is not the default for new applications.

At development time, in a new parent directory:

```sh
composer create-project --no-interaction laravel/laravel my-app "^13.0"
cd my-app
php artisan test
php artisan serve --host=127.0.0.1
```

Review and commit the generated project, including composer.lock. Configure the actual database, APP_KEY and environment securely. This is the framework's minimal native skeleton, not an authenticated admin application. For authentication, choose a native [Laravel starter kit](https://laravel.com/docs/13.x/starter-kits) when the project needs it, or implement project-specific login using Laravel's guards, sessions, CSRF middleware and rate limiter. Do not introduce the Vanilla PHP login into Laravel or force a frontend framework for every Laravel application.

For production build, resolve Composer dependencies and any frontend assets before distributing the application. Bundle production vendor/ and built assets if the application uses them; point the server to public/ and configure a production database. Run migrations through an authorized deployment procedure. Never download executable dependencies from a public web installer. Apply optional php-plugins at development/build time and use native Laravel facilities when appropriate.

See [Laravel deployment](https://laravel.com/docs/13.x/deployment). The seed CI exercises native skeleton generation and its PHP tests; no full Laravel admin installer is supplied.
