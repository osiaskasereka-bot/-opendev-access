import tempfile
import unittest
from pathlib import Path

from opendev_access import inventory, verify, write_manifest


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.wheel = self.directory / "example-1.0-py3-none-any.whl"
        # Synthetic payload: tests inventory behavior, not wheel validity.
        self.wheel.write_bytes(b"example wheel bytes")

    def test_round_trip(self):
        write_manifest(self.directory)
        self.assertTrue(verify(self.directory))

    def test_modified_wheel(self):
        write_manifest(self.directory)
        self.wheel.write_bytes(b"changed")
        self.assertFalse(verify(self.directory))

    def test_added_wheel(self):
        write_manifest(self.directory)
        (self.directory / "other.whl").write_bytes(b"other")
        self.assertFalse(verify(self.directory))

    def test_empty_wheelhouse(self):
        self.wheel.unlink()
        with self.assertRaises(ValueError):
            inventory(self.directory)

    def test_no_overwrite(self):
        write_manifest(self.directory)
        with self.assertRaises(FileExistsError):
            write_manifest(self.directory)

    def test_malformed_manifest(self):
        target = write_manifest(self.directory)
        target.write_text("{", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify(self.directory)


if __name__ == "__main__":
    unittest.main()
