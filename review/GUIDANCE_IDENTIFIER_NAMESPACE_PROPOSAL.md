# Proposal: stable guidance identifier namespaces

**Status:** proposed for constitutional owner review; not a change to the ontology, principle registry or MCP resource types. Date: 29 December 2026.

## Purpose

Make individual guidance documents and requirements directly referenceable across Double FW repositories and interoperable in RAG, retrieval and future MCP applications without changing established identifiers.

## Pattern for newly allocated guidance families

Use `DFW-<collection>-<domain>-<serial>` for new families where a stable identifier scheme is useful. The owning repository chooses a short unique collection prefix, a domain prefix, and permanent serials padded to at least three digits. Register the family before allocation. The serial does not encode order, topic hierarchy, priority, standard number, version or authority.

Do not apply this retrospectively to existing DFW-T term IDs, constitutional P- IDs, QA/AAET test IDs, specialist framework identifiers, source IDs or external standard identifiers. Do not map a local guidance ID onto a test, normative criterion, constitutional typed object or measured outcome merely because their subjects overlap.

## Proposed namespace register

| Prefix | Owner and canonical register | Scope and state |
| --- | --- | --- |
| DFW-LBA-MOB | [Little Book Mobile Guideline Index](https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Mobile_Guideline_Index.md) | 49 individually identified mobile guidelines; locally allocated and merged. |
| DFW-LBA-DOC | [Little Book Phase 5 PR](https://github.com/Double-FW/The-Little-Book-of-Accessibility/pull/32) and proposed Knowledge_Source_Register.json | 29 document identities aligned to pre-existing RAG source allocations; awaiting merge at time of proposal. |

This register is an initial proposal, not an exhaustive inventory of organisation-wide namespaces. Review existing public and authorised private repositories for collision and preserve legacy identities before adding a new family. Record owner, prefix, canonical register, scope, approval state and retirement mappings. Ambiguous ownership or collisions require a human decision before allocation.

## Lifecycle and references

- An identifier remains stable when titles, ordering or presentation change without a material change in meaning. Keep stable anchors, aliases or redirect mappings.
- Allocate a new ID when meaning materially changes or guidance is split/merged. Preserve historical versions and tombstones with date, reason and replacement IDs, where applicable. Never reuse a retired ID.
- Cite the ID together with its canonical URL and exact immutable source revision, and retrieve the entire record, context and limitations. A heading slug or chunk ID is not a permanent record identity.
- Retain the source's authority, approval/review status, licence and provenance. Separate authoring guidance and assessment questions from observations, conclusions, authorised decisions and measured outcomes.
- Use existing constitutional [MCP reference model](../governance/MCP_REFERENCE_MODEL.md) and typed-object identity for validated constitutional objects. Guidance identifiers can be carried as source/reference metadata; the convention does not create a new trusted object type, runtime endpoint or tool authority.

## Validation and adoption

Check uniqueness within the owning collection, links and anchors, canonical and historical references, explicit alias/retirement mappings, exact-identifier retrieval, and provenance at a pinned source revision. Test any migration without changing existing identifiers or weakening evaluation floors. Tackle repositories in scoped pull requests; no bulk renumbering.

Approval of this proposal would establish a governance convention for future allocations, not itself approve the contents of the Little Book or other repositories. A future machine-readable ecosystem namespace registry should be separately reviewed before being treated as constitutional authority.
