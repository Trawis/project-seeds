"""Exercise the assembled starter from the actual core ZIP over local HTTP."""
import http.cookiejar
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class VanillaTests(unittest.TestCase):
    def test_setup_and_login(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "seed"
            shutil.copytree(ROOT, source, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__"))
            result = subprocess.run([sys.executable, str(source / "tools/build-release.py")],
                                    text=True, capture_output=True, check=True)
            with zipfile.ZipFile(result.stdout.strip()) as pack:
                pack.extractall(root / "pack")
            app = root / "app"
            shutil.copytree(root / "pack/templates/vanilla", app)
            shutil.copytree(root / "pack/auth", app / "auth")
            with socket.socket() as sock:
                sock.bind(("127.0.0.1", 0))
                port = sock.getsockname()[1]
            env = {**os.environ, "PHP_SEED_LOCAL": "1"}
            server = subprocess.Popen(["php", "-S", f"127.0.0.1:{port}", "-t", "public"],
                                      cwd=app, env=env, stdout=subprocess.DEVNULL,
                                      stderr=subprocess.DEVNULL)
            self.addCleanup(server.wait)
            self.addCleanup(server.terminate)
            cookies = http.cookiejar.CookieJar()
            opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookies))
            url = f"http://127.0.0.1:{port}/"

            def request(path="", fields=None):
                data = urllib.parse.urlencode(fields).encode() if fields is not None else None
                try:
                    with opener.open(url + path, data, timeout=5) as response:
                        return response.status, response.read().decode()
                except urllib.error.HTTPError as error:
                    with error:
                        return error.code, error.read().decode()

            def token(body):
                return re.search(r'name="csrf" value="([a-f0-9]{64})"', body).group(1)

            for _ in range(50):
                try:
                    status, _ = request()
                    break
                except urllib.error.URLError:
                    time.sleep(.1)
            else:
                self.fail("Local server did not start")
            self.assertEqual(status, 503)
            self.assertEqual(request("setup.php")[0], 404)
            setup = ["php", "setup.php"]
            data = "admin@example.test\nexample-password\nexample-password\n"
            first = subprocess.run(setup, cwd=app, input=data, text=True, capture_output=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            again = subprocess.run(setup, cwd=app, input=data, text=True, capture_output=True)
            self.assertNotEqual(again.returncode, 0)
            self.assertIn("already completed", again.stderr)
            self.assertEqual(request("var/app.sqlite")[0], 404)
            self.assertEqual(request("auth/Password.php")[0], 404)
            status, body = request()
            self.assertEqual(status, 200)
            csrf = token(body)
            login = {"action": "login", "email": "admin@example.test", "password": "example-password"}
            self.assertEqual(request(fields=login)[0], 403)
            self.assertEqual(request(fields={**login, "csrf": csrf, "password": "bad"})[0], 401)
            old_session = next(c.value for c in cookies if c.name == "php_seed_session")
            status, body = request(fields={**login, "csrf": csrf})
            self.assertEqual(status, 200)
            self.assertIn("Administracija", body)
            self.assertNotEqual(old_session, next(c.value for c in cookies if c.name == "php_seed_session"))
            self.assertEqual(request(fields={"action": "logout", "csrf": csrf})[0], 403)
            status, body = request(fields={"action": "logout", "csrf": token(body)})
            self.assertEqual(status, 200)
            self.assertNotIn("Administracija", body)
            csrf = token(body)
            for _ in range(10):
                self.assertEqual(request(fields={**login, "csrf": csrf, "password": "bad"})[0], 401)
            self.assertEqual(request(fields={**login, "csrf": csrf})[0], 429)
            server.terminate()
            server.wait(timeout=5)


if __name__ == "__main__":
    unittest.main()
