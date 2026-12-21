import unittest

from tools.pr_readiness import check_description, find_sections, normalize_heading


class NormalizeHeadingTests(unittest.TestCase):
    def test_removes_markdown_prefix_and_trailing_hashes(self):
        self.assertEqual(normalize_heading("  ## Testing ### "), "testing")

    def test_normalizes_punctuation_and_case(self):
        self.assertEqual(normalize_heading("What's Changed?"), "whats changed")


class FindSectionsTests(unittest.TestCase):
    def test_recognizes_required_and_optional_aliases(self):
        text = """# Summary
## Why
### How tested
#### Breaking changes
"""
        self.assertEqual(find_sections(text), {"summary", "motivation", "testing", "risk"})

    def test_ignores_plain_text_and_unrecognized_headings(self):
        self.assertEqual(find_sections("Summary\n## Overview\n"), set())


class CheckDescriptionTests(unittest.TestCase):
    def test_complete_description_passes(self):
        missing, optional = check_description(
            "## Summary\n## Motivation\n## Testing\n## Risks\n"
        )
        self.assertEqual(missing, [])
        self.assertEqual(optional, ["risk"])

    def test_missing_sections_are_reported_in_stable_order(self):
        missing, optional = check_description("## Testing\n")
        self.assertEqual(missing, ["summary", "motivation"])
        self.assertEqual(optional, [])

    def test_empty_description_reports_all_required_sections(self):
        missing, optional = check_description("")
        self.assertEqual(missing, ["summary", "motivation", "testing"])
        self.assertEqual(optional, [])


if __name__ == "__main__":
    unittest.main()
