import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from validate import validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.req = "- **R1:** Export filtered rows\n"
        self.design = "- Filter query (R1)\n"
        self.row = "| R1 | Acceptance | Automated | export | matching IDs |"
        self.task = "- [x] Export _(R1)_\n"
        self.compact = (
            "Status: Verified\n## Acceptance Criteria\n" + self.req
            + "## Design\n" + self.design + "## Verification\n"
            + self.row + " [x] observed |\n## Plan\n" + self.task
        )

    def write(self, name, data):
        (self.root / name).write_text(data, encoding="utf-8")

    def test_compact(self):
        self.write("compact-spec.md", self.compact)
        self.assertEqual(validate(self.root), [])

    def test_broken_links_and_rollup(self):
        for old, new, error in [
            (self.req, self.req * 2, "duplicate R1"),
            (self.row, "", "missing row R1"),
            (self.design, "R2\n", "unknown reference R2"),
            ("_(R1)_", "", "missing or unlinked task"),
            ("[x] observed", "[ ]", "open verification"),
            ("[x] Export", "[ ] Export", "unfinished task"),
            ("Acceptance |", "Unit |", "invalid verification R1"),
            ("## Plan", "### Gaps & Deferrals\n- R1\n## Plan", "unresolved gaps"),
        ]:
            with self.subTest(error=error):
                self.write("compact-spec.md", self.compact.replace(old, new))
                self.assertIn(error, validate(self.root))

    def test_full(self):
        approved = "Status: Approved\n"
        self.write("requirements.md", approved + "## Acceptance Criteria\n" + self.req)
        self.write("design.md", approved + self.design)
        self.write("test-plan.md", approved + "## Verification Matrix\n" + self.row + " [x] |")
        self.write("tasks.md", "Status: Verified\n## Implementation Plan\n" + self.task)
        self.assertEqual(validate(self.root), [])
        self.write("design.md", "Status: Draft\n" + self.design)
        self.assertIn("unapproved upstream phase", validate(self.root))

    def test_capabilities(self):
        parts = {"requirements.md": "## Requirements\n" + self.req,
                 "design.md": "## Design\n" + self.design + "- S1: query\n",
                 "verification.md": "## Verification\n" + self.row
                 + "\n| S1 | Integration | Manual | query | tenant bound |\n"}
        self.write("capability.md", "".join(parts.values()))
        self.assertEqual(validate(self.root), [])
        for name, data in parts.items():
            self.write(name, data)
        self.assertTrue(validate(self.root))
        (self.root / "capability.md").unlink()
        self.assertEqual(validate(self.root), [])
