# 该文件负责验证会话 API 的核心流程与错误路径。
import json
import os
import socket
import subprocess
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from uuid import uuid4
import sys


class SessionsApiTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.backend_dir = Path(__file__).resolve().parents[1]
        cls.repo_root = cls.backend_dir.parent
        cls.python_bin = Path(sys.executable).resolve()
        cls.db_path = cls.repo_root / f"phase4_{uuid4().hex}.db"

        cls.port = cls._allocate_port()
        cls.base_url = f"http://127.0.0.1:{cls.port}"

        env = os.environ.copy()
        env["DATABASE_URL"] = f"sqlite:///{cls.db_path.as_posix()}"

        cls.server_process = subprocess.Popen(
            [
                str(cls.python_bin),
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                "127.0.0.1",
                "--port",
                str(cls.port),
            ],
            cwd=str(cls.backend_dir),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        cls._wait_for_server_ready()

    @classmethod
    def tearDownClass(cls) -> None:
        if getattr(cls, "server_process", None) is not None:
            cls.server_process.terminate()
            try:
                cls.server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                cls.server_process.kill()
                cls.server_process.wait(timeout=5)

        if getattr(cls, "db_path", None) is not None and cls.db_path.exists():
            for _ in range(10):
                try:
                    cls.db_path.unlink()
                    break
                except PermissionError:
                    time.sleep(0.2)

    @classmethod
    def _allocate_port(cls) -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind(("127.0.0.1", 0))
            return sock.getsockname()[1]

    @classmethod
    def _wait_for_server_ready(cls) -> None:
        deadline = time.time() + 10
        last_error: Exception | None = None
        while time.time() < deadline:
            try:
                status, _ = cls._request("GET", "/health")
                if status == 200:
                    return
            except Exception as exc:  # pragma: no cover - readiness polling
                last_error = exc
            time.sleep(0.2)

        raise RuntimeError(f"Server was not ready in time: {last_error}")

    @classmethod
    def _request(
        cls,
        method: str,
        path: str,
        payload: dict[str, str] | None = None,
    ) -> tuple[int, dict | list | str | None]:
        body_bytes = None
        headers = {}
        if payload is not None:
            body_bytes = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"

        request = urllib.request.Request(
            url=f"{cls.base_url}{path}",
            data=body_bytes,
            headers=headers,
            method=method,
        )

        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                response_body = response.read().decode("utf-8")
                return response.status, cls._decode_body(response_body)
        except urllib.error.HTTPError as exc:
            error_body = exc.read().decode("utf-8")
            return exc.code, cls._decode_body(error_body)

    @staticmethod
    def _decode_body(body: str) -> dict | list | str | None:
        if not body:
            return None
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            return body

    def _create_session(self, interview_type: str = "mixed") -> str:
        payload = {
            "role": "backend engineer",
            "job_description": "build robust apis",
            "resume_text": "5 years backend experience",
            "interview_type": interview_type,
        }
        status, body = self._request("POST", "/api/sessions", payload)
        self.assertEqual(status, 200)
        self.assertIsInstance(body, dict)
        session_id = body.get("session_id")
        self.assertIsInstance(session_id, str)
        self.assertTrue(session_id)
        return session_id

    def test_create_session_success(self) -> None:
        self._create_session()

    def test_get_session_success(self) -> None:
        session_id = self._create_session("project")
        status, body = self._request("GET", f"/api/sessions/{session_id}")

        self.assertEqual(status, 200)
        self.assertIsInstance(body, dict)
        self.assertEqual(body.get("id"), session_id)
        self.assertEqual(body.get("interview_type"), "project")

    def test_get_questions_success_count_and_order(self) -> None:
        session_id = self._create_session("behavioral")
        status, body = self._request("GET", f"/api/sessions/{session_id}/questions")

        self.assertEqual(status, 200)
        self.assertIsInstance(body, list)
        self.assertEqual(len(body), 5)
        order_list = [item["order_no"] for item in body]
        self.assertEqual(order_list, [1, 2, 3, 4, 5])

    def test_get_nonexistent_session_returns_404(self) -> None:
        status, body = self._request("GET", "/api/sessions/not-exist-id")

        self.assertEqual(status, 404)
        self.assertIsInstance(body, dict)
        self.assertIn("Interview session not found", body.get("detail", ""))

    def test_create_session_invalid_payload_returns_422(self) -> None:
        status, body = self._request("POST", "/api/sessions", {"role": "only-role"})

        self.assertEqual(status, 422)
        self.assertIsInstance(body, dict)
        self.assertEqual(body.get("detail") is not None, True)


if __name__ == "__main__":
    unittest.main()
