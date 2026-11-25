<?php
declare(strict_types=1);
namespace PhpSeed\Auth;
use InvalidArgumentException;
final class Password
{
    public static function email(string $email): string {
        $email=strtolower(trim($email));
        if(strlen($email)>254||!filter_var($email,FILTER_VALIDATE_EMAIL))throw new InvalidArgumentException('Invalid email.');
        return $email;
    }
    public static function hash(string $password,string $confirmation): string {
        if($password!==$confirmation||strlen($password)>72||!mb_check_encoding($password,'UTF-8')||mb_strlen($password,'UTF-8')<8||str_contains($password,"\0"))throw new InvalidArgumentException('Invalid password or confirmation.');
        return password_hash($password,PASSWORD_BCRYPT);
    }
    public static function verify(string $password,string $hash): bool {
        return strlen($password)<=72&&!str_contains($password,"\0")&&password_verify($password,$hash);
    }
}
