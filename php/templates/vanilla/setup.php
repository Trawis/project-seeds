<?php

declare(strict_types=1);

if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}

require __DIR__ . '/auth/Password.php';

use PhpSeed\Auth\Password;

try {
    if (stream_isatty(STDIN)) {
        throw new RuntimeException('Provide input using the private terminal procedure in README.md.');
    }

    $email = Password::email(rtrim((string) fgets(STDIN, 1024), "\r\n"));
    $password = rtrim((string) fgets(STDIN, 1024), "\r\n");
    $confirmation = rtrim((string) fgets(STDIN, 1024), "\r\n");
    $hash = Password::hash($password, $confirmation);
    unset($password, $confirmation);

    umask(0077);
    foreach ([__DIR__ . '/var', __DIR__ . '/var/sessions'] as $directory) {
        if (!is_dir($directory) && !mkdir($directory, 0700)) {
            throw new RuntimeException('Private storage unavailable.');
        }
    }

    $db = new PDO('sqlite:' . __DIR__ . '/var/app.sqlite', options: [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    ]);
    $db->exec('PRAGMA busy_timeout = 5000');
    $db->beginTransaction();
    try {
        $db->exec('CREATE TABLE IF NOT EXISTS admin (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            email TEXT NOT NULL, password_hash TEXT NOT NULL,
            attempts INTEGER NOT NULL DEFAULT 0, window_start INTEGER NOT NULL DEFAULT 0
        )');
        if ($db->query('SELECT 1 FROM admin WHERE id = 1')->fetchColumn()) {
            throw new RuntimeException('Setup already completed.');
        }
        $db->prepare('INSERT INTO admin (id, email, password_hash) VALUES (1, ?, ?)')
            ->execute([$email, $hash]);
        $db->commit();
    } catch (Throwable $error) {
        $db->rollBack();
        throw $error;
    }
    fwrite(STDOUT, "Setup completed.\n");
} catch (Throwable $error) {
    fwrite(STDERR, $error instanceof InvalidArgumentException || $error instanceof RuntimeException
        && !$error instanceof PDOException ? $error->getMessage() . "\n" : "Setup failed. Check private storage and PHP extensions.\n");
    exit(1);
}
