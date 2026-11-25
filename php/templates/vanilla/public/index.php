<?php

declare(strict_types=1);

use PhpSeed\Auth\Password;

require dirname(__DIR__) . '/auth/Password.php';

ini_set('display_errors', '0');
header('Cache-Control: no-store, private');
header('X-Content-Type-Options: nosniff');
header('Referrer-Policy: no-referrer');
header("Content-Security-Policy: default-src 'none'; style-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'");
header('Content-Type: text/html; charset=UTF-8');

function h(string $value): string
{
    return htmlspecialchars($value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function field(string $name): string
{
    return is_string($_POST[$name] ?? null) ? $_POST[$name] : '';
}

function stop(int $status, string $message): never
{
    http_response_code($status);
    exit(h($message));
}

$https = in_array(strtolower((string) ($_SERVER['HTTPS'] ?? '')), ['on', '1'], true);
$local = PHP_SAPI === 'cli-server' && getenv('PHP_SEED_LOCAL') === '1'
    && in_array($_SERVER['REMOTE_ADDR'] ?? '', ['127.0.0.1', '::1'], true);
if (!$https && !$local) {
    stop(403, 'Potreban je HTTPS.');
}

// The development server can route missing files through index.php.
if (!in_array(parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH), ['/', '/index.php'], true)) {
    stop(404, 'Stranica nije pronađena.');
}

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if (!in_array($method, ['GET', 'POST'], true)) {
    header('Allow: GET, POST');
    stop(405, 'Metoda nije dopuštena.');
}

try {
    $private = dirname(__DIR__) . '/var';
    if (!is_file($private . '/app.sqlite') || !is_dir($private . '/sessions')) {
        stop(503, 'Aplikacija još nije postavljena.');
    }
    $db = new PDO('sqlite:' . $private . '/app.sqlite', options: [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
    $db->exec('PRAGMA busy_timeout = 5000');
    $admin = $db->query('SELECT * FROM admin WHERE id = 1')->fetch();
    if (!$admin) {
        stop(503, 'Aplikacija još nije postavljena.');
    }

    session_name('php_seed_session');
    if (!session_start([
        'save_path' => $private . '/sessions',
        'use_strict_mode' => 1,
        'use_only_cookies' => 1,
        'cookie_secure' => $https,
        'cookie_httponly' => 1,
        'cookie_samesite' => 'Strict',
        'cookie_path' => '/',
        'gc_maxlifetime' => 1800,
    ])) {
        stop(503, 'Sesija nije dostupna.');
    }

    $stamp = hash('sha256', $admin['password_hash']);
    $now = time();
    $authenticated = ($_SESSION['stamp'] ?? '') === $stamp
        && (int) ($_SESSION['seen'] ?? 0) > $now - 1800;
    if (!$authenticated && isset($_SESSION['stamp'])) {
        $_SESSION = [];
        if (!session_regenerate_id(true)) {
            stop(503, 'Sesija nije dostupna.');
        }
    }
    if ($authenticated) {
        $_SESSION['seen'] = $now;
    }
    $_SESSION['csrf'] ??= bin2hex(random_bytes(32));
    $message = '';

    if ($method === 'POST') {
        if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 8192) {
            stop(413, 'Zahtjev je prevelik.');
        }
        if (!hash_equals($_SESSION['csrf'], field('csrf'))) {
            stop(403, 'Obrazac je istekao.');
        }

        if (field('action') === 'logout' && $authenticated) {
            $_SESSION = [];
            session_destroy();
            setcookie(session_name(), '', [
                'expires' => time() - 3600, 'path' => '/',
                'secure' => $https, 'httponly' => true, 'samesite' => 'Strict',
            ]);
            header('Location: /', true, 303);
            exit;
        }
        if (field('action') !== 'login' || $authenticated) {
            stop(400, 'Zahtjev nije dopušten.');
        }

        // Atomically reserve an attempt before doing expensive password verification.
        $reserve = $db->prepare('UPDATE admin SET
            attempts = CASE WHEN window_start <= ? THEN 1 ELSE attempts + 1 END,
            window_start = CASE WHEN window_start <= ? THEN ? ELSE window_start END
            WHERE id = 1 AND (window_start <= ? OR attempts < 10)');
        $reserve->execute([$now - 300, $now - 300, $now, $now - 300]);
        if ($reserve->rowCount() !== 1) {
            stop(429, 'Previše pokušaja. Pokušajte kasnije.');
        }

        $valid = Password::verify(field('password'), $admin['password_hash']);
        if ($valid && strtolower(trim(field('email'))) === $admin['email']) {
            if (!session_regenerate_id(true)) {
                stop(503, 'Sesija nije dostupna.');
            }
            $_SESSION = ['stamp' => $stamp, 'seen' => $now, 'csrf' => bin2hex(random_bytes(32))];
            $db->exec('UPDATE admin SET attempts = 0, window_start = 0 WHERE id = 1');
            header('Location: /', true, 303);
            exit;
        }
        http_response_code(401);
        $message = 'Prijava nije uspjela.';
    }
} catch (Throwable $error) {
    error_log('PHP starter request failed: ' . $error::class);
    stop(503, 'Aplikacija nije dostupna.');
}
?>
<!doctype html>
<html lang="hr">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>PHP aplikacija</title>
    <link rel="stylesheet" href="/style.css">
</head>
<body>
<main>
    <?php if ($authenticated): ?>
        <h1>Administracija</h1>
        <p>Prijavljeni ste kao <?= h($admin['email']) ?>.</p>
        <form method="post" action="/">
            <input type="hidden" name="csrf" value="<?= h($_SESSION['csrf']) ?>">
            <button name="action" value="logout">Odjava</button>
        </form>
    <?php else: ?>
        <h1>Prijava</h1>
        <?php if ($message !== ''): ?><p role="alert"><?= h($message) ?></p><?php endif; ?>
        <form method="post" action="/">
            <input type="hidden" name="csrf" value="<?= h($_SESSION['csrf']) ?>">
            <label>E-pošta <input type="email" name="email" autocomplete="username" maxlength="254" required></label>
            <label>Lozinka <input type="password" name="password" autocomplete="current-password" required></label>
            <button name="action" value="login">Prijava</button>
        </form>
    <?php endif; ?>
</main>
</body>
</html>
