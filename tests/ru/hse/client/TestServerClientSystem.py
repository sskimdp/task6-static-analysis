import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(process: Popen, log_path: Path, port: int) -> None:
    ready_message = f"Server is running on http://localhost:{port}"
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")
        if ready_message in log_path.read_text(encoding="utf-8"):
            return
        time.sleep(0.1)
    raise RuntimeError(f"Java server did not start on port {port} within 12s")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_for_tests(self, tmp_path_factory):
        if server_url := os.getenv("SERVER_URL"):
            yield server_url
            return

        java = shutil.which("java")
        if java is None:
            raise RuntimeError("Java 17 is required to run the bundled test server")

        with socket.socket() as reservation:
            reservation.bind(("127.0.0.1", 0))
            port = reservation.getsockname()[1]

        jar_path = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
        working_dir = tmp_path_factory.mktemp("java-server")
        log_path = working_dir / "server.log"
        with log_path.open("w", encoding="utf-8") as log:
            process = Popen(
                [java, "-jar", str(jar_path), str(port)],
                cwd=working_dir,
                stdin=PIPE,
                stdout=log,
                stderr=STDOUT,
                text=True,
            )
            try:
                _wait_for_server(process, log_path, port)
                yield f"http://127.0.0.1:{port}"
            except RuntimeError as error:
                output = log_path.read_text(encoding="utf-8")
                raise RuntimeError(f"{error}\n{output}") from error
            finally:
                try:
                    process.communicate("stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.wait()

    def test_client_register_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account) is True

    def test_client_login_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert client.logout(account) is True

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account) is True

    def test_client_balance_operations(self, server_for_tests):
        client = Client(server_for_tests, None)
        account = client.register(f"balance_{uuid4().hex}", "somePassword")

        assert account is not None
        start_balance = client.get_balance(account)
        assert client.deposit(account, 25.0) == start_balance + 25.0
        assert client.get_balance(account) == start_balance + 25.0
        assert client.withdraw(account, 10.0) == start_balance + 15.0
        assert client.get_balance(account) == start_balance + 15.0
        assert client.logout(account) is True
