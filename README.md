# Double FW Constitutional Knowledge Framework

This repository is the constitutional governance layer for the Double FW ecosystem. It is the source of shared terminology, ontology, principles, knowledge object shapes, reasoning rules and validation requirements for human-authored repositories, AI and retrieval systems, MCP adapters and knowledge graphs.

**Framework 1.0.0 · Ontology 3.0.0 · Principle registry 1.0.0 · MIT**

| What you need | Start here |
| --- | --- |
| Define a concept and see which relationships and principles apply | [Ontology](governance/ONTOLOGY.md) and [machine-readable rules](governance/ontology.json) |
| Look up a principle by stable ID | [Principle registry](governance/PRINCIPLE_REGISTRY.md) and [registry JSON](governance/principles.json) |
| Adopt the framework, assign ownership or resolve authority conflicts | [Repository governance and governed repositories](governance/REPOSITORY_GOVERNANCE.md) |
| Create or review a human-readable catalogue | [Catalogue convention proposal](governance/HUMAN_READABLE_CATALOGUE_CONVENTION.md) (not adopted) |
| Review redundant pages, source copies and repository dependencies | [Repository rationalisation convention proposal](governance/REPOSITORY_RATIONALISATION_CONVENTION.md) (not adopted) |
| Review the proposed reusable identifier convention for guidance documents | [Guidance identifier namespaces proposal](review/GUIDANCE_IDENTIFIER_NAMESPACE_PROPOSAL.md) (not adopted) |
| Author a claim, finding, recommendation or other object | [Knowledge object specification](governance/KNOWLEDGE_OBJECT_SPECIFICATION.md) and [claim schema](schemas/claim.schema.json) |
| Trace an example from evidence to decision and outcome | [Synthetic permit renewal](examples/synthetic_permit_renewal.md) and [governance YAML example](examples/governance_examples.yaml) |
| Validate a repository snapshot | [Validation tests and commands](governance/VALIDATION_TESTS.md) |
| Expose a graph through MCP or retrieve a stable object | [MCP reference model](governance/MCP_REFERENCE_MODEL.md) |
| Connect POURS with digital design principles | [POURS and digital design principles](frameworks/POURS_and_Digital_Design_Principles.md) |
| Find a specialist term and its review status | [Terminology glossary](terminology/glossary.md) and [existing terminology decisions](START_HERE.md) |

## Adopt and use the framework

1. Pin the constitutional Git commit. Add a [repository manifest](repository.yaml) to the adopting repository with its own title, version, owner, authority level and the pinned ontology and principle registry versions.
2. Refer to the shared concept and principle IDs from domain guidance. Record the source authority, scope, ownership, confidence and review status rather than copying a definition or inferring approval.
3. Author interlinked object bundles using the schemas. Evaluate evidence for and against a claim, trace findings to assessments and recommendations to findings, and record authorised decisions and measured outcomes separately.
4. Run the [validator](governance/VALIDATION_TESTS.md). For interoperability, expose the resulting immutable resource identities and lookups through the [MCP reference model](governance/MCP_REFERENCE_MODEL.md).

Agents should use [AGENTS.md](AGENTS.md) for retrieval, editing and interpretation. The constitutional framework is an internal governance authority for Double FW. The [authority hierarchy](governance/REPOSITORY_GOVERNANCE.md#authority-and-conflict-resolution) preserves the scope and precedence of applicable external authorities and organisational policy.

## Contributing

See [Contributing](CONTRIBUTING.md) for terminology and [repository governance](governance/REPOSITORY_GOVERNANCE.md#change-control) for constitutional changes. Use [maintenance notes](MAINTENANCE.md), [source coverage](evidence/SOURCE_COVERAGE.md) and the [recorded owner decisions](review/DECISIONS.md) when working with the specialist glossary.

## Existing terminology decisions

Seven approved resolutions establish terminology direction. D06 adopts the exact supplied Agentic Robustness definition, scoped to its definition text. Other individual wording remains proposed. LGIR, its provisions, A/AA labels and editorial notes are proposals, not a validated standard or deployed system.

Use Double-FW meanings for Double-FW methods within their adopted scope. External terms retain their originating authority. Neither the glossary nor LGIR amends WCAG, determines legal applicability, adopts client policy or certifies a product. Preserve context, source identifiers, qualifications and actual decision authority.

## Publication and rights

This material is published in the Double-FW Terminology-and-Principles GitHub repository. A weekly/manual Hugging Face publisher is supplied; it requires the destination variable, token secret and a successful run before live dataset publication is established.

Original material is MIT under [LICENSE](LICENSE). Read [NOTICE](NOTICE.md) for third-party boundaries. Owner contributions and editorial notes are separately identified.

## Hugging Face publication

The destination is [Accessibility and Inclusion Principles, Concepts and Terminology](https://huggingface.co/datasets/GarethFW/Accessibility_and_Inclusion_Principles_Concepts_and_Terminology). Read [the step-by-step setup](huggingface/SETUP.md). The export preserves canonical records, review states, approval scope and required context. It does not duplicate the generated glossary pages, scan other repositories for changes, approve definitions or train a model.

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.
