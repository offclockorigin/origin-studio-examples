"""Verify the public OFFCLOCK examples with Python's standard library."""
import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGINAL = "original.txt"
CHANGED = "one-byte-changed.txt"


def checksum(data):
    return hashlib.sha256(data).hexdigest()


class StudioExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.references = dict(
            (name, digest)
            for digest, name in (
                line.split() for line in (ROOT / "SHA256SUMS").read_text().splitlines()
            )
        )
        cls.original = (ROOT / ORIGINAL).read_bytes()
        cls.changed = (ROOT / CHANGED).read_bytes()

    def test_manifest_matches_the_committed_fixtures(self):
        self.assertEqual(set(self.references), {ORIGINAL, CHANGED})
        self.assertEqual(checksum(self.original), self.references[ORIGINAL])
        self.assertEqual(checksum(self.changed), self.references[CHANGED])

    def test_samples_are_exactly_one_byte_apart(self):
        self.assertEqual(len(self.original), len(self.changed))
        self.assertEqual(sum(a != b for a, b in zip(self.original, self.changed)), 1)

    def test_changed_file_does_not_match_the_original_reference(self):
        self.assertNotEqual(checksum(self.changed), self.references[ORIGINAL])


if __name__ == "__main__":
    unittest.main()
