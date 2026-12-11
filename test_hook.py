import os
import subprocess
import tempfile
import unittest
from pathlib import Path

HUSH = Path(r"C:\Users\drc_3\Desktop\github\hush\hush.py")


class HookTest(unittest.TestCase):
    def test_refuses_aws_key(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            bad = Path(d) / "notes.txt"
            bad.write_text("aws AKIAIOSFODNN7EXAMPLE\n", encoding="utf-8")
            env = dict(os.environ, HUSH_PY=str(HUSH))
            proc = subprocess.run(
                ["python", str(here / "hook.py"), "check", str(bad)],
                env=env, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 1)
            self.assertIn("refused", proc.stderr)

    def test_allows_clean_file(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            good = Path(d) / "notes.txt"
            good.write_text("hello\n", encoding="utf-8")
            env = dict(os.environ, HUSH_PY=str(HUSH))
            proc = subprocess.run(
                ["python", str(here / "hook.py"), "check", str(good)],
                env=env, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
