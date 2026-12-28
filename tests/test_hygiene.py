import subprocess
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def tracked_files():
    """(files, exact): git's tracked files, or, without git (a minimal
    container or a worker snapshot), every file on disk, which may include the
    runner's own files."""
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, capture_output=True, check=True).stdout
        return [REPO / f for f in out.decode().split("\0") if f], True
    except (OSError, subprocess.CalledProcessError):  # no git (e.g. minimal containers)
        return [p for p in REPO.rglob("*")
                if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts], False


class EncodingTests(unittest.TestCase):
    def test_every_tracked_file_is_utf8(self):
        """A Windows-locale write once put a cp1252 byte into a source file:
        Python 3.12 imported it, Fedora 45's Python refused it."""
        bad = []
        files, exact = tracked_files()
        for f in files:
            try:
                f.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                bad.append(f.relative_to(REPO).as_posix())
            except PermissionError:
                # Without git the list is every file on disk: a worker runner's
                # lock file (held open) is not ours. A tracked file must read.
                if exact:
                    raise
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
