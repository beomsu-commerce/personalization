from __future__ import annotations

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
TOOLS = ROOT / "tools"
JAR = "commerce/build/libs/be-commerce-0.0.1-SNAPSHOT.jar"


class PeerRepoHelperTest(unittest.TestCase):
    """backend 저장소 없이 도는 검사. tools/lib/peer-repo.sh 가 시작 전에 멈추는지 본다."""

    def run_helper(self, value, *files, cwd=None):
        env = {k: v for k, v in os.environ.items() if k != "BACKEND_DIR"}
        if value is not None:
            env["BACKEND_DIR"] = value
        script = ('set -euo pipefail; . "$1"; shift; '
                  'require_peer BACKEND_DIR beomsu-commerce/backend "$@"; echo "$BACKEND_DIR"')
        return subprocess.run(["bash", "-c", script, "bash", str(TOOLS / "lib" / "peer-repo.sh"), *files],
                              env=env, cwd=cwd, capture_output=True, text=True)

    def test_unset_variable_stops_with_name_and_repository(self):
        done = self.run_helper(None, "compose.yaml")
        self.assertNotEqual(done.returncode, 0)
        for expected in ("BACKEND_DIR", "beomsu-commerce/backend", "compose.yaml", "예:"):
            self.assertIn(expected, done.stderr)

    def test_missing_directory_stops(self):
        done = self.run_helper("/no/such/backend", "compose.yaml")
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("/no/such/backend", done.stderr)

    def test_missing_file_is_named_and_jar_has_a_build_hint(self):
        with tempfile.TemporaryDirectory() as temporary:
            done = self.run_helper(temporary, JAR)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn(JAR, done.stderr)
        self.assertIn("bootJar", done.stderr)

    def test_relative_directory_becomes_absolute(self):
        with tempfile.TemporaryDirectory() as temporary:
            backend = Path(temporary).resolve() / "backend"
            backend.mkdir()
            (backend / "compose.yaml").touch()
            done = self.run_helper("backend", "compose.yaml", cwd=temporary)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(Path(done.stdout.strip()).resolve(), backend)

    def test_overload_runner_stops_before_starting_anything(self):
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            marker = temp / "python-ran"
            python = temp / "python"
            python.write_text(f'#!/bin/sh\ntouch "{marker}"\n')
            python.chmod(0o755)
            env = {k: v for k, v in os.environ.items() if k != "BACKEND_DIR"}
            env.update(PY=str(python), OUT=str(temp / "out"))
            done = subprocess.run(["bash", str(TOOLS / "run-overload-real-model.sh")],
                                  env=env, capture_output=True, text=True)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn("BACKEND_DIR", done.stderr)
            self.assertFalse(marker.exists())
            self.assertFalse((temp / "out").exists())


class BackendReferenceTest(unittest.TestCase):
    """스크립트가 $BACKEND_DIR 아래에서 부르는 파일은 시작 전 검사 목록에도 있어야 한다."""

    def test_every_called_backend_file_is_checked_up_front(self):
        helper = (TOOLS / "lib" / "peer-repo.sh").read_text(encoding="utf-8")
        for script in sorted(TOOLS.glob("run-*.sh")):
            text = script.read_text(encoding="utf-8")
            called = set(re.findall(r'(?:bash|python3) "\$BACKEND_DIR/([^"]+)"', text))
            if not called:
                continue
            declared = text.replace("\\\n", " ")
            checked = " ".join(line for line in declared.splitlines() if "require_peer BACKEND_DIR" in line)
            if "require_backend_overload" in text:
                checked += helper
            for path in sorted(called):
                with self.subTest(script=script.name, path=path):
                    self.assertIn(path, checked)


if __name__ == "__main__":
    unittest.main()
