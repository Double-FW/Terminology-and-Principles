# Double FW repository rationalisation convention

**Status: proposed for owner review; not adopted.** This is a maintenance and architectural proposal, not a change to the constitution, ontology, principle registry, local adoption or publication authority. Use it with the [catalogue convention](HUMAN_READABLE_CATALOGUE_CONVENTION.md), [repository governance](REPOSITORY_GOVERNANCE.md), [knowledge object specification](KNOWLEDGE_OBJECT_SPECIFICATION.md) and [validation gates](VALIDATION_TESTS.md).

## Keep one owning source

A person should be able to find the current guidance without having to choose between unexplained versions. An agent should be able to resolve the owning source and distinguish current text, historical evidence, an editorial summary and a machine representation of the same text. Prefer a clear route to one authoritative source for each record, subject to applicable authority and scope. Different editions, contexts, independent evidence or genuine variations are not automatically duplicates. Preserve existing repository-local IDs, authority, provenance, qualifications, licences and review status.

| Resource role | Treatment |
| --- | --- |
| Canonical knowledge | Keep the owning guidance, principles, requirements, records, tests or methods. Changes to substantive meaning require separate review. |
| Human navigation | Link to the owning source through README, catalogues, maps and indexes. Keep useful routes; remove obsolete ones only after dependency review. |
| Machine consumption | Treat prompts, selected-source packages, manifests, chunks, schemas and generated views according to their actual roles. Keep separate identities for source, record and chunk; never count duplicate representations as independent evidence. |
| Assurance and governance | Keep agent instructions, validators, evidence, source-selection decisions, evaluation fixtures, release policies and licences where needed. Keep protected evaluator material separate from evaluated models. |
| History and compatibility | Retain reproducible historical provenance and required old routes. Prefer immutable revisions over unexplained current-branch copies when the original edition and rights remain available. |

No particular folder name or layout is mandatory. Do not rename working paths or force an established repository into a uniform directory structure for appearance alone. Keep a human-readable entry point and document where current sources, derived resources and maintenance instructions live.

## Audit before proposing removal

Inventory each authorised repository at its exact default-branch commit, with visibility/permission boundaries, file paths, blob identities, sizes and types. Mark inaccessible repositories, incomplete trees, unsupported files, unexamined content and unavailable dependency searches explicitly. A filename, short file, equal content hash or age is a lead, not a deletion decision.

For each candidate, review its actual contents, purpose, unique passages, source authority, licence and history. Compare exact bytes and, where needed, meaning, status, applicability and provenance. Identify the surviving source or replacement and verify its path, revision, anchors, ownership and audience. Check both inbound and outbound references, including relative links, absolute GitHub paths, URL encoding, case, directory references, shortcuts, metadata, identifiers and code/configuration.

| Classification | Suggested action |
| --- | --- |
| Useful unique material or independent evidence | Retain. |
| Navigation-only legacy alias | Replace maintained inbound links; retain an explicit compatibility notice while an identified dependency needs it; propose removal when no known dependency remains. |
| Byte-identical or overlapping copy | Review provenance and packaging; choose an owner and link to it if the duplicate serves no distinct function. |
| Pinned historical edition | Retain as history, or propose migration to immutable revision links only if all source identities, rights, reproducibility and download contracts are preserved. |
| Generated view, test fixture or release asset | Retain unless a tested replacement meets its purpose; regenerate from approved inputs rather than edit the output independently. |
| Conflicting, stale, unclear or unowned material | Escalate for review; do not silently choose a newer version or remove unique content. |

Record the candidate path, role, pinned revision and content identity; evidence that it is redundant or not; surviving owner/path/locator; known references and dependencies; possible external consumers; proposed change and rationale; risk, mitigation, verification and rollback; and accountable decision/approval state. Record unknowns rather than assume no dependency exists. The inventory is working evidence, not a new constitutional schema. Do not publish private paths, sensitive data or protected evaluation material in a public audit.

## Migrate dependencies before retiring paths

Check maintained source documents, README/AGENTS navigation, generated indexes, examples and templates, scripts, tests, workflow paths and trigger filters; source-selection lists and exclusions; manifests, pinned snapshots, chunk IDs and task-routing/evaluation data; Hugging Face export and publication configuration; and known downstream consumers. Check merged default branches and relevant open work. Search authorised repositories at their current revisions; code search or an older working copy alone cannot establish absence of links. External bookmarks, forks, consumers and unconnected services may remain unknown.

Plan a reversible order: establish a working replacement, redirect maintained links and references, run checks, then retire the obsolete route only with owner authorisation. Where cross-repository changes must merge separately, keep access through the old path until dependent changes are merged and checked. Preserve existing record IDs and historical links; do not rewrite Git history to erase a path, silently reinterpret a historical edition or assume GitHub automatically redirects deleted files.

For a pinned RAG inventory, removing even an excluded path may change the source eligibility contract. Update the relevant reviewed exclusion or selection rule and rebuild from an exact committed source revision that contains the migration. If the historical inventory uses the old selection rules, preserve their reproducibility at the historical revision rather than claiming the current configuration validates that old snapshot. Rebuild dependent manifests, chunks, routing and derived references when required; preserve identifiers or document explicit replacement mappings. Do not regenerate frozen evaluation questions, answer keys or weaken floors to hide regressions. Record baseline failures separately from introduced failures. Do not broaden ingestion eligibility, change visibility, publish datasets or deploy services merely because the migration builds locally.

## Verification and approval

| Gate | Evidence expected |
| --- | --- |
| Baseline and replacement | Pinned repository tree, exact candidate/replacement identities, unique content and source role reviewed. |
| Navigation | Maintained inbound paths and anchors resolve to the intended source after the change; unknown external consumers recorded. |
| Source integrity | Selected sources, exclusions and pinned manifests agree with their intended revision; historic editions remain reachable. |
| Retrieval and evaluation | Canonical identities, provenance, access boundaries, answer grounding, coverage and regression floors preserved; duplicate views not treated as independent evidence. |
| Packaging | Existing export allowlists, workflow paths, schemas and local build/test checks pass without live publication; existing destination and permission settings unchanged. |
| Release and rollback | Scoped PR, exact changed files, owner approval, relevant CI results, dependent PR ordering and recovery revision recorded. |

Use existing validators and tests; add narrowly scoped checks where they do not cover the migration. Test negative cases such as a removed link target, missing selected source and changed manifest. Record commands, outcomes and limitations. A structural check is not evidence of substantive correctness, real accessibility, legal compliance, participant outcomes or deployed system behaviour.

A read-only audit does not authorise deletion. Present the evidence and recommended disposition for owner review. Execute only approved candidates in small, repository-specific PRs, verify the exact resulting tree and relevant CI, and stop for review before merging unless separately authorised. Preserve a recoverable prior revision and the original source context. If a dependency or authority remains uncertain, defer the candidate and continue unaffected work. No change of licence, public/private visibility, production ingestion or publishing is implied by adopting this proposal.
