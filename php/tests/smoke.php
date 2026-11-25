<?php
declare(strict_types=1);
require __DIR__.'/../auth/Password.php';
use PhpSeed\Auth\Password;
function check(bool $ok): void {if(!$ok)throw new RuntimeException('Smoke failed.');}
$hash=Password::hash('abcdefgh','abcdefgh');
check(Password::verify('abcdefgh',$hash)&&!Password::verify('incorrect',$hash));
check(Password::email(' Test@Example.com ')==='test@example.com');
try{Password::hash('abcdefgh','different');throw new RuntimeException('Expected rejection.');}catch(InvalidArgumentException){}
echo "Smoke checks passed.\n";
