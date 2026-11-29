# MCP reference model

This model defines read-only access to the Double FW constitutional graph. It follows the MCP 2025-11-25 [Resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources) and [Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) contracts. The repository supplies a validated reference index and exact lookups. An adapter implements the protocol and host authorisation.

## Identity and deterministic retrieval

Use `dfw://{owner}/{repository}/{full-commit-sha}/{type}/{id}`. Owner and repository are lower case. Use controlled snake-case types and case-sensitive IDs. Pin the repository snapshot before resolving IDs. Principles use the constitution's namespace and pinned commit, even while retrieving a host repository. All other IDs belong to the host snapshot. Keep editorial aliases and search synonyms outside exact lookups. A different snapshot produces a different URI.

Expose all eleven knowledge object types and referenced entity records. Publish the ontology and its vocabulary separately as a versioned JSON resource at `dfw://double-fw/terminology-and-principles/{commit}/ontology`. The reference index CLI yields the per-record resources. An adapter can expose additional resources through `resources/list`.

1. Use a unique, validated namespace and one set of bundles per snapshot. Verify the supplied SHA against the actual checkout and inputs before serving an index. Generate separate indexes for separate repository snapshots.
2. Implement `resources/list` and `resources/read` using the same index. Publish each available URI with `mimeType: application/json`. A resource read returns one `contents` item with the URI, MIME type and JSON text. Use stable ordering, for example URI order, and paginate consistently.
3. Optionally implement the exact tools in [mcp-tools.json](mcp-tools.json). Bind tools to a selected repository and commit before invocation. Tool results use the same JSON envelope as the resource and may mirror it as textual content for clients. Use `isError: true` for unsuccessful tool lookups, or the applicable protocol error for invalid requests. Return explicit errors for missing IDs or unavailable revisions. Never substitute a similar ID.
4. Apply access rules during list, read and tool calls. Filter restricted resources and incoming links before serving the graph, and tell authorised callers when access restrictions make an evidence chain incomplete. A public index must contain only data suitable for publication.
5. Cross-repository exchange uses fully qualified URIs and validated indexes. Resolve relative provenance from the owning repository root at its pinned snapshot, preserving the evidence release and locator. Bare graph edge IDs resolve locally. To cite another repository's artefact, use its fully qualified URI as provenance, retaining the original ownership, status and scope.

Each index entry contains `uri`, `mimeType`, `repository`, `revision`, `object` and `incoming`. The incoming links give reverse traversal within the host's graph, including links from assessments to claims and from recommendations to findings. Canonical principle resources are independent of any host graph; resolve principle references from each host record. Ensure one record per identity in an index. Include original provenance and scoped authority in the retrieved record.

## Reference commands

From this repository, after installing [the validator dependencies](requirements.txt):

```bash
revision=$(git rev-parse HEAD)
python scripts/check_constitution.py --revision "$revision" --index
python scripts/check_constitution.py --revision "$revision" --get principle P-101
python scripts/check_constitution.py --revision "$revision" --get claim CLM-001
python scripts/check_constitution.py --revision "$revision" --get evidence EVD-012
```

For an adopting repository supply its `--manifest`, repeat `--bundle` for every input, and also supply `--framework-revision` from the checked-out constitution. The sample claim, evidence and the rest of the renewal chain are synthetic.

## Agent reasoning sequence

Resolve the concept in the ontology and the object by exact ID. Read governing principles, scope and authority. For a claim, retrieve supporting and challenging evidence and the assessments that evaluated it. Follow reverse links from an assessment to its findings and from a finding to any recommendations. Check human decisions and outcomes separately. Keep uncertainties and permission gaps visible and refer action requests to the appropriate human authority.
