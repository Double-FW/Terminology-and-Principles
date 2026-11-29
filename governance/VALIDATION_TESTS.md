# Constitutional validation

Run from the constitution checkout using Python 3.10 or later.

```bash
python -m pip install -r governance/requirements.txt
python scripts/check_constitution.py
python -m unittest discover -s tests -p test_constitution.py -v
```

The default run validates the manifest and all four YAML example bundles as one graph. For an adopting repository, run the same script with `--manifest /path/to/repository.yaml` and a `--bundle /path/to/objects.yaml` argument for each object file. Use `{"objects":[]}` for an explicitly scoped metadata-only adoption check. A complete validation includes all bundles at a pinned revision.

To run the existing dataset export tests as well, install `huggingface/requirements.txt` and run `python -m unittest discover -s tests -v`. The CI workflow runs both suites.

## Machine-testable gates

| Gate | Expected behaviour | Diagnostic |
| --- | --- | --- |
| Ontology drift | Reject incompatible versions, undeclared concepts and unknown types. | `ONTOLOGY_DRIFT` |
| Terminology drift | Reject mismatched concept labels, duplicated declaration entries and shadowing extensions. | `TERMINOLOGY_DRIFT` |
| Unsupported relationship | Reject missing endpoints, invalid source or target types, self-links and cycles in replacement history. | `RELATIONSHIP` |
| Evidence gap | Check evidence against claim status. Report provisional uncertain claims with an explicit evidence gap as warnings. Reject an unqualified missing link or missing evidence on a reviewed claim. | `CLAIM_EVIDENCE` |
| Assessment and findings | Require assessment evidence and exactly one assessment per finding. Check that the finding's evidence was used by that assessment. | `ASSESSMENT_EVIDENCE`, `FINDING_ASSESSMENT`, `FINDING_EVIDENCE` |
| Recommendation traceability | Require one or more existing findings. | `RECOMMENDATION_FINDING` |
| Ownership | Reject missing or empty owner fields. | `OWNERSHIP` |
| Authority conflict | Reject authority escalation, undeclared contradictory claims, unresolved declared conflicts and invalid precedence decisions. | `AUTHORITY_CONFLICT` |
| Provenance | Require source, fixed revision and locator. Reject common moving revisions. | `PROVENANCE` |
| Required repository metadata | Validate the manifest against its schema. | `METADATA` |
| Governing principles | Reject missing principle references and resolve each identifier in the pinned registry. | `PRINCIPLE_REFERENCE` |
| Outcomes and comparisons | Check measures, group and task references, distinct dimensions, per-dimension results and evidence for observed outcomes or known comparisons. | `OUTCOME_MEASURE`, `OUTCOME_EVIDENCE`, `COMPARISON_TASK`, `COMPARISON_GROUPS`, `COMPARISON_MEASURE`, `COMPARISON_RESULT` |
| Identity, shape and review | Reject duplicate IDs and invalid field values, enforce dated review for reviewed states and reject inconsistent review dates. | `DUPLICATE_ID`, `SCHEMA`, `REVIEW` |
| Retrieval | Verify repeatable index contents at a fixed revision, resolve exact typed IDs and reject missing records. | `OBJECT_NOT_FOUND` on failed lookup |

Exit codes are `0` for success with any warnings, `1` for validation errors, `2` for input errors and `3` for missing exact lookups. Build gates may decide whether provisional warnings are acceptable for their release. See [the GitHub workflow](../.github/workflows/constitutional-validation.yml) for the repository gate.

## Human verification

Review scope and applicability, contextual terminology in prose, source authenticity, authority across jurisdictions, real ownership, evidence quality and the technical and ethical adequacy of outcomes and measures. The validator checks declared relations and structured metadata. It cannot discover a missing contradiction in unstructured text, authenticate consent, establish legal compliance or validate a real service based on the synthetic fixture. A live MCP adapter needs protocol, permission and leakage tests before deployment.
