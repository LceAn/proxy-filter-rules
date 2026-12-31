from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.validate_rules import PAIR_STEMS, validate_repository


class RuleValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.root = Path(self.temporary_directory.name)
        rules = self.root / "rules"
        rules.mkdir()
        for stem in PAIR_STEMS:
            (rules / f"{stem}.list").write_text(
                "DOMAIN-SUFFIX,example.com\n", encoding="utf-8"
            )
            (rules / f"{stem}.qx.list").write_text(
                "HOST-SUFFIX,example.com,Test\n", encoding="utf-8"
            )

    def write_rule(self, name: str, content: str) -> None:
        (self.root / "rules" / name).write_text(content, encoding="utf-8")

    def assert_has_error(self, fragment: str) -> None:
        result = validate_repository(self.root)
        self.assertTrue(
            any(fragment in error for error in result.errors),
            f"expected {fragment!r} in {result.errors!r}",
        )

    def test_valid_repository(self) -> None:
        result = validate_repository(self.root)
        self.assertEqual(result.errors, ())

    def test_rejects_unknown_rule_type(self) -> None:
        self.write_rule("extra.list", "NOT-A-RULE,example.com\n")
        self.assert_has_error("unsupported rule type")

    def test_rejects_duplicate_active_line(self) -> None:
        self.write_rule(
            "extra.list",
            "DOMAIN,example.com\n# comment\nDOMAIN,example.com\n",
        )
        self.assert_has_error("duplicate of active line")

    def test_rejects_malformed_cidr(self) -> None:
        self.write_rule("extra.list", "IP-CIDR,999.1.1.1/24\n")
        self.assert_has_error("invalid CIDR")

    def test_detects_pair_mismatch(self) -> None:
        self.write_rule("AI.qx.list", "HOST-SUFFIX,different.example,AI\n")
        self.assert_has_error("paired rules differ for AI")

    def test_new_pair_is_checked_without_a_code_change(self) -> None:
        self.write_rule("New.list", "DOMAIN,one.example\n")
        self.write_rule("New.qx.list", "HOST,two.example,Test\n")
        self.assert_has_error("paired rules differ for New")

    def test_orphan_qx_file_is_reported(self) -> None:
        self.write_rule("Orphan.qx.list", "HOST,example.org,Test\n")
        self.assert_has_error("missing paired files for Orphan")

    def test_equivalent_whitespace_is_a_duplicate(self) -> None:
        self.write_rule("Extra.list", "DOMAIN,one.example\nDOMAIN, one.example\n")
        self.assert_has_error("duplicate of active line 1")


    def test_flag_is_not_a_policy(self):
        self.write_rule("AI.list", "IP-CIDR,192.0.2.0/24\n")
        self.write_rule("AI.qx.list", "IP-CIDR,192.0.2.0/24,no-resolve\n")
        self.assert_has_error("invalid policy")

    def test_rejects_inconsistent_policy_labels(self):
        self.write_rule("AI.list", "DOMAIN,a.example\nDOMAIN,b.example\n")
        self.write_rule("AI.qx.list", "HOST,a.example,AI\nHOST,b.example,Al\n")
        self.assert_has_error("policy differs")

    def test_empty_files_are_not_a_valid_pair(self):
        self.write_rule("AI.list", "# only comments\n")
        self.write_rule("AI.qx.list", "# only comments\n")
        self.assert_has_error("no active rules")

    def test_existing_policy_can_be_followed_by_a_flag(self):
        self.write_rule("AI.list", "IP-CIDR,192.0.2.0/24\n")
        self.write_rule("AI.qx.list", "IP-CIDR,192.0.2.0/24,Lab Group,no-resolve\n")
        self.assertEqual(validate_repository(self.root).errors, ())

    def test_generated_catalog_and_qx_rules_match_checked_in_files(self):
        from scripts.catalog import generated_files
        root = Path(__file__).resolve().parents[1]
        outputs = generated_files(root)
        self.assertGreaterEqual(len(outputs), 7)
        for path, expected in outputs.items():
            with self.subTest(path=path):
                self.assertEqual(path.read_text(encoding="utf-8"), expected)

    def test_domain_projection_retains_source_and_rejects_unknown_types(self):
        from scripts.catalog import project_domains
        result = project_domains("Test", "# AUTHOR: Team\nDOMAIN-SUFFIX,example.org\n")
        self.assertIn("# AUTHOR: Team", result)
        self.assertIn("HOST-SUFFIX,example.org,Test", result)
        with self.assertRaises(ValueError):
            project_domains("Test", "USER-AGENT,App\n")


if __name__ == "__main__":
    unittest.main()
