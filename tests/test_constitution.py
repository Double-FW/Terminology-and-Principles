"""Verify constitutional gates and fixed-revision retrieval."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts.check_constitution import Constitution, ROOT, read


class ConstitutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.constitution = Constitution()

    def setUp(self):
        self.manifest = read(ROOT / "repository.yaml")
        self.bundles = [(path.name, read(path)) for path in sorted((ROOT / "examples").glob("*.yaml"))]
        self.items = {item["id"]: item for _, bundle in self.bundles for item in bundle["objects"]}
        self.governance = dict(self.bundles)["governance_examples.yaml"]

    def diagnostics(self):
        return self.constitution.validate(self.manifest, self.bundles)[0]

    def assert_diagnostic(self, code, severity="error"):
        self.assertIn((severity, code), {(level, rule) for level, rule, *_ in self.diagnostics()})

    def remove_edges(self, key, *predicates):
        record = self.items[key]
        record["relationships"] = [edge for edge in record["relationships"] if edge["predicate"] not in predicates]

    def test_valid_examples_and_fixed_lookup(self):
        diagnostics, records = self.constitution.validate(self.manifest, self.bundles)
        self.assertEqual([], diagnostics)
        self.assertEqual(11, len(self.constitution.prefixes))
        self.assertEqual(32, len(self.constitution.vocabulary))
        index = self.constitution.index(self.manifest, records, "1" * 40)
        self.assertEqual(index, self.constitution.index(self.manifest, dict(reversed(list(records.items()))), "1" * 40))
        by_id = {entry["object"]["id"]: entry for entry in index}
        self.assertTrue(by_id["EVD-012"]["uri"].endswith("/evidence/EVD-012"))
        self.assertIn({"source": "ASM-001", "type": "assessment", "predicate": "evaluates"},
                      by_id["CLM-001"]["incoming"])
        self.assertEqual("partially_comparable", by_id["CE-001"]["object"]["status"])

    def test_registry_projections_and_mcp_tool_schemas(self):
        registry_docs = (ROOT / "governance/PRINCIPLE_REGISTRY.md").read_text()
        vocabulary_doc = (ROOT / "terminology/controlled_vocabulary.md").read_text()
        for item in self.constitution.principles.values():
            self.assertIn(f"### {item['id']}\n\n**{item['title']}**\n\n{item['statement']}", registry_docs)
        for key, item in self.constitution.vocabulary.items():
            self.assertIn(f"| `{key}` | {item['label']} | {item['definition']} |", vocabulary_doc)
        tools = read(ROOT / "governance/mcp-tools.json")["tools"]
        self.assertEqual({f"get_{kind}" for kind in self.constitution.prefixes}, {tool["name"] for tool in tools})
        for tool in tools:
            kind = tool["name"].removeprefix("get_")
            expected = self.constitution.validators[kind].schema["properties"]["id"]
            self.assertEqual(expected, tool["inputSchema"]["properties"]["id"])

    def test_ontology_drift(self):
        self.manifest["repository"]["ontology_version"] = "2.0.0"
        self.items["CLM-001"]["concepts"][0] = {"id": "unmapped", "label": "Unmapped"}
        self.assert_diagnostic("ONTOLOGY_DRIFT")

    def test_terminology_drift(self):
        self.items["CLM-001"]["concepts"][0]["label"] = "Evidence"
        self.assert_diagnostic("TERMINOLOGY_DRIFT")

    def test_relationship_type_and_missing_target(self):
        self.items["CLM-001"]["relationships"] += [
            {"predicate": "supported_by", "target": "FND-001"},
            {"predicate": "challenged_by", "target": "EVD-998"},
        ]
        self.assert_diagnostic("RELATIONSHIP")

    def test_claim_evidence_and_pending_gap(self):
        self.remove_edges("CLM-001", "supported_by", "challenged_by")
        self.assert_diagnostic("CLAIM_EVIDENCE")
        self.items["CLM-001"].update(status="uncertain", evidence_gap="Observation pending")
        self.assert_diagnostic("CLAIM_EVIDENCE", "warning")
        self.items["CLM-001"].update(state="active", review={
            "reviewer": "Example governance reviewer", "reviewed_on": "2026-11-29", "next_review": "2026-12-29"
        })
        self.assert_diagnostic("CLAIM_EVIDENCE")

    def test_contradictory_evidence_cannot_be_labelled_unqualified_support(self):
        self.items["CLM-001"]["status"] = "supported"
        self.assert_diagnostic("CLAIM_EVIDENCE")

    def test_finding_requires_assessment(self):
        self.remove_edges("FND-001", "result_of")
        self.assert_diagnostic("FINDING_ASSESSMENT")

    def test_finding_evidence_must_be_used_by_assessment(self):
        self.items["ASM-001"]["relationships"].remove({"predicate": "uses", "target": "EVD-013"})
        self.assert_diagnostic("FINDING_EVIDENCE")

    def test_recommendation_requires_finding(self):
        self.remove_edges("REC-001", "derived_from")
        self.assert_diagnostic("RECOMMENDATION_FINDING")

    def test_ownership_and_metadata(self):
        self.items["REC-001"]["owner"] = " "
        self.assert_diagnostic("OWNERSHIP")
        del self.manifest["repository"]["title"]
        self.assert_diagnostic("METADATA")

    def test_provenance_and_missing_principles(self):
        self.items["REC-001"]["provenance"][0]["revision"] = "main"
        self.items["REC-001"]["principles"] = ["P-999"]
        self.assert_diagnostic("PROVENANCE")
        self.assert_diagnostic("PRINCIPLE_REFERENCE")

    def test_cannot_assert_higher_authority_than_repository(self):
        self.items["CLM-001"]["authority"]["level"] = "legislation"
        self.assert_diagnostic("AUTHORITY_CONFLICT")

    def test_declared_authority_conflict_must_follow_precedence(self):
        other = deepcopy(self.items["CLM-001"])
        other.update(id="CLM-002", statement="Another interpretation")
        other["authority"]["level"] = "opinion"
        dict(self.bundles)["claim_examples.yaml"]["objects"].append(other)
        first = self.items["CLM-001"]
        first["relationships"].append({"predicate": "contradicts", "target": "CLM-002"})
        self.assert_diagnostic("AUTHORITY_CONFLICT")

        decision = self.items["DEC-001"]
        decision.update(state="active", review={
            "reviewer": "Example reviewer", "reviewed_on": "2026-11-29", "next_review": "2026-12-01"
        })
        conflict = {
            "objects": ["CLM-001", "CLM-002"], "scope": first["authority"]["scope"],
            "status": "resolved", "reason": "An illustrative conflict", "method": "precedence",
            "selected": "CLM-002", "decision": decision["id"],
        }
        self.governance["authority_conflicts"] = [conflict]
        self.assert_diagnostic("AUTHORITY_CONFLICT")
        conflict["selected"] = "CLM-001"
        self.assertEqual([], self.diagnostics())
        other["authority"]["level"] = "guidance"
        self.assert_diagnostic("AUTHORITY_CONFLICT")
        conflict["method"] = "human_review"
        self.assertEqual([], self.diagnostics())

    def test_comparison_retains_a_failed_dimension(self):
        self.items["CE-001"]["status"] = "comparable"
        self.assert_diagnostic("COMPARISON_RESULT")

    def test_observed_outcome_needs_evidence(self):
        self.items["OUT-001"].update(outcome_type="observed", result="Example result")
        self.assert_diagnostic("OUTCOME_EVIDENCE")

    def test_adopter_keeps_principle_identity_across_snapshots(self):
        _, records = self.constitution.validate(self.manifest, self.bundles)
        self.manifest["repository"]["id"] = "double-fw/adopting-repository"
        with self.assertRaises(ValueError):
            self.constitution.index(self.manifest, records, "2" * 40)
        index = self.constitution.index(self.manifest, records, "2" * 40, "1" * 40)
        by_id = {entry["object"]["id"]: entry for entry in index}
        self.assertEqual("1" * 40, by_id["P-101"]["revision"])
        self.assertEqual("2" * 40, by_id["CLM-001"]["revision"])
        self.assertEqual("double-fw/terminology-and-principles", by_id["P-101"]["repository"])

    def test_cli_exact_type_and_id(self):
        base = [sys.executable, str(ROOT / "scripts/check_constitution.py"), "--revision", "1" * 40, "--get"]
        result = subprocess.run(base + ["evidence", "EVD-012"], capture_output=True, text=True, check=True)
        self.assertEqual("EVD-012", json.loads(result.stdout)["object"]["id"])
        result = subprocess.run(base + ["claim", "EVD-012"], capture_output=True, text=True)
        self.assertEqual(3, result.returncode)
        self.assertIn("OBJECT_NOT_FOUND", result.stderr)


if __name__ == "__main__":
    unittest.main()
