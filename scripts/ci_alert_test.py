"""The CI alert must also close after a release published by hand."""

from pathlib import Path
import unittest

WORKFLOW = Path(__file__).resolve().parent.parent / ".github/workflows/ci-alert.yml"


class CIAlertTests(unittest.TestCase):
    def condition(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        block = text.split("    if: >-\n", 1)[1].split("    runs-on:", 1)[0]
        return " ".join(block.split())

    def test_successful_manual_release_reaches_the_close_step(self):
        self.assertIn(
            "(github.event.workflow_run.event == 'workflow_dispatch' && "
            "github.event.workflow_run.name == 'Releases' && "
            "github.event.workflow_run.conclusion == 'success')",
            self.condition(),
        )


if __name__ == "__main__":
    unittest.main()
