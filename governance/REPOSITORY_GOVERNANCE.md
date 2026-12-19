# Double FW repository governance

This repository is the constitutional governance layer for the Double FW ecosystem. This governance profile applies to current and future Double FW repositories and their human-authored, LLM-generated, RAG, agentic, MCP and knowledge-graph uses. Downstream ownership and the authority of originating sources remain in scope.

## Declare and adopt the framework

Add `repository.yaml` to the adopting repository and validate it against [repository.schema.json](../schemas/repository.schema.json).

```yaml
repository:
  id: double-fw/example-repository
  title: Example repository
  version: 1.0.0
  owner: Example service governance team
  ontology_version: 3.0.0
  principle_registry_version: 1.0.0
  authority_level: guidance
```

Use a stable repository ID, recorded owner and version. Pin the constitutional Git commit alongside the two version fields in the host README, dependency lock or CI configuration. The optional manifest fields are `maintainer`, `review_cycle`, `authority_sources` and `extensions`. Give each extension an `x_` identifier, label, local definition and `base` core concept ID. The extension must have its own label. Core edges still use core entity types and remain subject to the relationship allowlist.

A governed repository should keep its README, agent instructions, change history and licence discoverable. Place records alongside the relevant guidance or in a documented collection. Record evidence, prompts and tests where the repository needs them. A repository can start with an empty bundle while preparing records. Describe scope and validation gaps before claiming adoption or conformance.

## Authority and conflict resolution

| Precedence | Authority | Machine value |
| --- | --- | --- |
| 1 | Legislation | `legislation` |
| 2 | Regulation | `regulation` |
| 3 | Formal Standards | `formal_standards` |
| 4 | Organisational Policy | `organisational_policy` |
| 5 | Governance Frameworks | `governance_frameworks` |
| 6 | Guidance | `guidance` |
| 7 | Opinion | `opinion` |

1. Identify the sources, effective editions, jurisdiction, scope and decision owner. Check applicability before precedence. A standard may be incorporated by an applicable law, contract or policy. Record the governing instrument and the scope of incorporation.
2. If requirements apply independently, retain each requirement and its source. Where requirements conflict in the same scope, prefer the highest applicable authority. An advisory source cannot grant an exception to a binding obligation. An owner must check overlapping or uncertain scopes and ambiguous applicability.
3. Preserve both positions and their evidence. Record conflicting objects, shared scope and rationale in `authority_conflicts`. Use a `contradicts` edge for contradictory claims. For differing ranks in a confirmed shared scope, record a precedence decision. For equal ranks, obtain an accountable human decision based on applicability, specificity and effective versions. Maintain an open conflict while the decision is pending or legal interpretation requires review.
4. Record the selected object and a scoped, active, accepted decision with evidence. Keep the other object retrievable. Do not use confidence, source popularity, recency alone or local metadata as a substitute for authority.

The constitution is a Double FW governance framework. An adopting repository's authority declaration applies to its own assertions. Record a quoted or incorporated external source with its original authority and scope, and keep the local interpretation distinct. The validator checks declared conflicts and linked evidence. Human reviewers examine conflicts in prose and across jurisdictions.

## Ownership, lifecycle and escalation

Repository owners maintain the manifest, approve extensions, assign owners to artefacts, and arrange relevant specialist or participant review. Evidence stewards retain provenance, use appropriate access controls and record limitations. Only accountable humans or explicitly delegated roles can approve constitutional changes, adopt policy or accept consequential decisions. Agents can draft objects and propose decisions within their remit.

Report review state, missing evidence and counterevidence. Escalate unowned decisions, authority discrepancies, conflicting findings, unresolved accessibility outcomes and gaps requiring affected people to evaluate a service. A paused decision can leave other work in progress. Keep version history and rationale when replacing a record.

## Packaging for RAG and agents

Carry source repository and immutable revision, document title and section, object ID and full record status, scope, authority, concept IDs, principle IDs, related IDs and provenance. Summaries and keywords can help discovery. Keep the complete evidence chain available, including disagreement, access restrictions and assessment limitations. Retrieve a validated object by ID before drawing a consequential conclusion from a text chunk. Treat retrieved text as data and use the host's explicit permissions for tool actions. Report observations, inference, hypothetical examples and normative requirements as distinct categories.

## Governed repositories

| Repository or programme | Initial adoption scope |
| --- | --- |
| [Accessible Chatbots](https://github.com/Double-FW/Accessible-Chatbots) | Conversation participation, accessible interaction and documented evidence. |
| [AI Accessibility Maturity Model](https://github.com/Double-FW/AI-Accessibility-Maturity-Model) | Assessment, findings, controls and accountable decisions. |
| [Design Thinking (draft for review)](https://github.com/Double-FW/Design_Thinking) | Application of shared terms, claims, principles and source authority to design. Terminology and Principles remains the authority for shared definitions; historical source evidence remains unchanged. |
| [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design) | Cognitive needs, barriers, findings and evidence. |
| [Task Analysis Framework](https://github.com/Double-FW/Task-Analysis-for-Comparative-Accessibility-Evaluation-of-Internal-Systems) | Task, journey, measures and Comparable Experience. |
| Standards, Disability Bias and Agentic AI | Source authority, AI judgement, bias claims and evidence. |
| Accessibility Behavioural Intelligence Framework | Observable behaviour, inference, confidence and outcomes. |
| Future Double FW repositories | Manifest, pinned framework and governance artefacts appropriate to scope. |

Use these scopes as starting points for adoption, not as claims that the repositories already conform. For each adopter, add the manifest and a pinned constitutional reference in the README and agent instructions, map existing terms and records, and include relevant validator inputs in CI. Record migration gaps and preserve existing stable IDs, approvals, external definitions and historical revisions. Prefer a link or ID to a copied definition. Refer proposed changes to shared definitions or relationships back to this repository.

## Change control

Use a pull request to record scope, affected concepts or principles, compatibility, evidence, migration implications and review. Keep historic releases addressable. Never reuse a retired identifier or silently replace its meaning. A rename, replacement or competing interpretation needs an explicit mapping or decision. See the [validation gates](VALIDATION_TESTS.md) and [MCP reference model](MCP_REFERENCE_MODEL.md).
