# Double FW Knowledge Object Specification

Version 1.0.0. The JSON schemas linked below define field names, value types and per-record constraints. The [ontology registry](ontology.json) defines permitted relationships and cardinalities. The [validator](VALIDATION_TESTS.md) checks the whole graph.

## Common fields and lifecycle

Every object has a stable `id`, `type` and `title`, a lifecycle `state`, a record `version`, a named `owner`, `created`, a pinned `ontology_version`, scoped `authority`, one or more `provenance` entries, governing `principles`, controlled `concepts`, directed `relationships` and a `knowledge_basis`. `description`, `review` and `limitations` are common optional fields unless a type or lifecycle requires them. Use dates in ISO 8601 calendar form. Use a stable team, role or person as owner. The provenance entry contains a source URI or relative path, fixed revision and locator within the source. Resolve a relative source from the owning repository root. Apply its locator within that source. Retain earlier releases and restrict access to sensitive evidence.

The shared lifecycle is `draft` → `in_review` → `active` → `superseded` or `retired`. An active, superseded or retired object requires a reviewer, a review date and a next review date. Use `supersedes` to relate a replacement to an earlier object of the same type. Lifecycle is separate from the status of a claim, the disposition of a decision and the result of a comparison. A record that passes validation can still contain an incorrect assertion.

`knowledge_basis` is `observation`, `inference`, `normative` or `hypothesis`. Confidence is `high`, `moderate`, `low` or `unknown` plus a rationale. Explain limits, coverage and contradictions. Keep authority rank, confidence, source quality and evidence of outcomes distinct.

Each relationship has a `predicate` and one target ID. Store the direction specified by the ontology and compute reverse traversal. IDs other than `P-…` resolve within the repository snapshot. See [MCP identity and packaging](MCP_REFERENCE_MODEL.md) for cross-repository hand-off.

## Knowledge object types

The tables list fields beyond the common envelope, with conditional requirements. See the schema links for exact enums and field constraints.

### Principle

[JSON Schema](../schemas/principle.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `category` |
| optional_fields | `anti_patterns`, `implications` |
| relationships | May inform assessments, policies and practices, or constrain claims. Applicable principle identifiers also appear in the governed object. |
| validation_rules | Use a registered ID and category. The registry owns the title and statement. Principle references never substantiate a factual claim. |
| states | Shared lifecycle defined above. |
| ownership | constitutional owner or formally delegated steward. |
| review_requirements | Review with the constitutional owner before release and with a specialist when scope changes. |

### Claim

[JSON Schema](../schemas/claim.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `status`, `confidence` |
| optional_fields | `evidence_gap` `evidence_gap` is required for a provisional claim without evidence. |
| relationships | Links supporting and challenging evidence separately. May refine a source assertion or declare a conflict with another claim. |
| validation_rules | Use evidence consistent with the epistemic status. A provisional claim without evidence needs an uncertain status and an explicit evidence gap. Preserve contrary evidence. |
| states | Shared lifecycle defined above. |
| ownership | accountable claim owner. |
| review_requirements | Revisit when new supporting or challenging evidence becomes available. |

### Evidence

[JSON Schema](../schemas/evidence.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `evidence_type`, `collection_method`, `collected_on`, `quality`, `confidence`, `limitations` |
| optional_fields | Common optional fields apply. |
| relationships | May point to a resource or provenance record. Reverse lookup finds the claims and assessments that use it. |
| validation_rules | Record the source, collection method and date, quality of the evidence and confidence in its interpretation. Store inference separately. |
| states | Shared lifecycle defined above. |
| ownership | evidence steward with access to the source or its controlled record. |
| review_requirements | Review against the source when it changes or before high-consequence reuse. |

### Finding

[JSON Schema](../schemas/finding.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `severity`, `confidence`, `limitations` |
| optional_fields | Common optional fields apply. |
| relationships | Points to exactly one assessment and the evidence it used. May identify barriers or risks and support claims. |
| validation_rules | Evidence must be part of the parent assessment. Record an observation or an inference as such. |
| states | Shared lifecycle defined above. |
| ownership | finding owner accountable for follow-up. |
| review_requirements | Reassess when the build, scenario, method or underlying evidence changes. |

### Assessment

[JSON Schema](../schemas/assessment.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `scope`, `methodology`, `assessor`, `confidence`, `limitations` |
| optional_fields | Common optional fields apply. |
| relationships | Uses evidence and may use measures. Can evaluate a claim, control, outcome or Comparable Experience. Findings point back to it. |
| validation_rules | Identify scope, assessor and method, including limitations. Link the actual evidence used. |
| states | Shared lifecycle defined above. |
| ownership | assessment owner, with the assessor named separately. |
| review_requirements | Re-evaluate when scope, method or evidence changes. |

### Risk

[JSON Schema](../schemas/risk.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `impact`, `likelihood`, `risk_rating`, `rating_rationale` |
| optional_fields | Common optional fields apply. |
| relationships | Traces to one or more findings and may link to controls. |
| validation_rules | Record impact and likelihood separately, with the rationale for the rating and any unknowns. |
| states | Shared lifecycle defined above. |
| ownership | person, team or role accountable for managing the risk. |
| review_requirements | Review when impact, likelihood, context or mitigations change. |

### Control

[JSON Schema](../schemas/control.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `purpose`, `verification_method`, `review_cycle` |
| optional_fields | Common optional fields apply. |
| relationships | May link to a policy and required evidence. Risks point to the controls that mitigate them. |
| validation_rules | Describe how to verify the control and how often to review it. Having a control record alone does not establish effectiveness. |
| states | Shared lifecycle defined above. |
| ownership | control owner accountable for operation and review. |
| review_requirements | Review against its declared cycle and after material changes or failure. |

### Recommendation

[JSON Schema](../schemas/recommendation.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `priority`, `confidence`, `rationale` |
| optional_fields | Common optional fields apply. |
| relationships | Traces to one or more findings. The evidence and assessment are reachable through those findings. |
| validation_rules | Record priority, confidence and rationale. Preserve the relationship to the findings if the recommendation is rejected. |
| states | Shared lifecycle defined above. |
| ownership | proposer or delivery owner accountable for follow-up. |
| review_requirements | Review when evidence, feasibility or affected stakeholders change. |

### Decision

[JSON Schema](../schemas/decision.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `decision_maker`, `rationale`, `decided_on`, `disposition` |
| optional_fields | Common optional fields apply. |
| relationships | Considers recommendations or evidence and may influence outcomes. |
| validation_rules | Record the authorised decision maker, date, rationale and disposition. A resolution of an authority conflict needs an active accepted decision in scope. |
| states | Shared lifecycle defined above. |
| ownership | owner accountable for recording and follow-up, with the decision maker named separately. |
| review_requirements | Review when the governing authority, scope or underlying facts change. |

### Outcome

[JSON Schema](../schemas/outcome.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `statement`, `outcome_type`, `context` |
| optional_fields | `result` `result` is required for an observed outcome. |
| relationships | Links to a measure and has evidence when observed. Decisions can point to the outcomes they influence. |
| validation_rules | Give the context and unit or scale in the linked measure. An observed outcome requires a result and evidence. |
| states | Shared lifecycle defined above. |
| ownership | outcome owner accountable for measurement and follow-up. |
| review_requirements | Review changes in context, measure or observations before comparing results. |

### Comparable Experience

[JSON Schema](../schemas/comparable_experience.schema.json)

| Field | Requirement |
| --- | --- |
| required_fields | `context`, `comparison_basis`, `status`, `confidence`, `dimensions`, `limitations` |
| optional_fields | Common optional fields apply. |
| relationships | Compares one task for two or more groups or conditions. Links per-dimension measures and any outcome or evidence. |
| validation_rules | Evaluate separate dimensions with named measures and retain unknowns. The summary status must agree with dimension results. Known assessments require evidence. |
| states | Shared lifecycle defined above. |
| ownership | comparison owner accountable for sampling, evidence and interpretation. |
| review_requirements | Review with relevant stakeholders when populations, conditions, measures or conclusions change. |
