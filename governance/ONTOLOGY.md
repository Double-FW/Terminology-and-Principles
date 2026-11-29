# Double FW constitutional ontology

**Ontology 3.0.0** · [Machine-readable ontology and relationship rules](ontology.json)

This ontology defines the concepts and relationships used across the Double FW ecosystem. Repository-specific terminology can describe a narrower context through an explicit mapping to a core concept. Terms from a law, standard or originating methodology retain their source meaning and scope.

## Concept families

| Family | Concepts |
| --- | --- |
| Participants | Person, Community, Stakeholder |
| Participation | Goal, Task, Journey, Interaction, Outcome |
| Access | Need, Barrier, Accommodation, Capability |
| Governance and evaluation | Policy, Control, Risk, Evidence, Assessment, Decision |
| Delivery | Practice, Ownership, Resource |
| Knowledge systems | Agent, Knowledge Object, Recommendation, Confidence, Provenance |
| Reasoning | Principle, Claim, Assertion, Finding, Measure, Comparable Experience |

The [controlled vocabulary](../terminology/controlled_vocabulary.md) explains how to resolve each concept. `ontology.json` owns the type identifier, canonical label, definition, record kind and default principle IDs. Default principle IDs are starting points for applicability review. A record declares the principles that actually govern it.

## Relationships

Store an edge as `{"predicate": "result_of", "target": "ASM-001"}` on the source object. `relationship_rules` is the complete allowlist of source-type, predicate and target-type combinations. `relationship_requirements` supplies minimum and maximum edge counts, applicable lifecycle states and target restrictions. Roles such as ownership and provenance also have formal fields on every knowledge object.

| Source | Edge | Target |
| --- | --- | --- |
| Person | `participates_in` | Task or Journey |
| Barrier | `limits` | Task or Interaction |
| Accommodation | `addresses` | Need or Barrier |
| Claim | `supported_by` or `challenged_by` | Evidence |
| Assessment | `evaluates` | Claim or Comparable Experience |
| Finding | `result_of` | Assessment |
| Finding | `evidenced_by` | Evidence |
| Risk | `arises_from` and `mitigated_by` | Finding and Control, respectively |
| Recommendation | `derived_from` | Finding |
| Decision | `considers` and `influences` | Recommendation or Evidence, and Outcome, respectively |
| Comparable Experience | `compares_task`, `compares_group`, `measured_by` | Task, Community and Measure, respectively |

Compute inverse traversal from edges. A finding points to its assessment once and tools derive which findings an assessment produced. Preserve supporting and challenging edges. The graph can branch: a finding may produce a recommendation, a risk, both or neither. It may expose several outcomes and counterexamples.

An assertion is a proposition. Treat it as a claim in the reasoning graph once its scope, owner and evidential obligations are explicit. Evidence is a source observation or collected material. A finding records the result of evaluation, a recommendation proposes action, and a decision records a human-authored determination or the act of an explicitly authorised role. An intended outcome is a target and an observed outcome has a measured result and evidence.

## Comparable Experience

Compare the same goal or task under declared populations and conditions. Record participation by dimension, including completion, confidence, independence, effort, control, understanding and dignity where applicable. Use explicit measures, thresholds, context and evidence. Report each tested dimension, record missing information and keep unequal results visible. Technical conformance and equivalent implementation can inform the assessment, while experience claims need relevant observations of their own.

## Changes and extensions

Add locally scoped labels through the extension mechanism in [repository governance](REPOSITORY_GOVERNANCE.md). Changes to core definitions, edges, cardinalities or identifier semantics belong in this repository. A breaking change needs a major ontology version and a migration note. Keep earlier versions and cite their exact commits when reading historic records.
