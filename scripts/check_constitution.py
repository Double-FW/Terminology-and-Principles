"""Validate constitutional records and produce a revision-pinned MCP resource index."""

import argparse
from collections import defaultdict
from itertools import chain
import json
from pathlib import Path
import re
import sys

from jsonschema import Draft202012Validator, FormatChecker
import yaml


ROOT = Path(__file__).resolve().parents[1]
CONSTITUTION = "double-fw/terminology-and-principles"
REVIEWED_STATES = {"active", "superseded", "retired"}
MOVING_REVISIONS = {"main", "master", "head", "latest", "current", "unknown"}


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys before validation."""

    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            raise ValueError("duplicate mapping key")
        return mapping


# Keep ISO dates as strings for JSON Schema and the MCP JSON representation.
UniqueLoader.yaml_implicit_resolvers = {
    key: [(tag, regex) for tag, regex in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def read(path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueLoader)


class Constitution:
    def __init__(self, root=ROOT):
        self.model = read(root / "governance/ontology.json")
        self.registry = read(root / "governance/principles.json")
        self.principles = {record["id"]: record for record in self.registry["objects"]}
        self.vocabulary = self.model["entities"]
        self.prefixes = self.model["object_prefixes"]
        self.ranks = self.model["authority_ranks"]
        self.validators = {}
        for path in sorted((root / "schemas").glob("*.schema.json")):
            schema = read(path)
            Draft202012Validator.check_schema(schema)
            self.validators[path.name.removesuffix(".schema.json")] = Draft202012Validator(
                schema, format_checker=FormatChecker()
            )

    def validate(self, manifest, bundles):
        """Return diagnostics and the indexed objects. Diagnostics have severity, code and location."""
        diagnostics = []
        records = dict(self.principles)
        graph = dict(self.principles)

        def report(code, location, detail, severity="error"):
            diagnostics.append((severity, code, location, detail))

        def valid(kind, value, label):
            errors = list(self.validators[kind].iter_errors(value))
            for error in errors:
                field = ".".join(str(part) for part in error.path)
                if error.validator == "required":
                    fields = [part for part in error.validator_value if part not in error.instance]
                else:
                    fields = [field.rsplit(".", 1)[-1]]
                code = "SCHEMA"
                for name, diagnostic in [
                    ("owner", "OWNERSHIP"), ("provenance", "PROVENANCE"),
                    ("principles", "PRINCIPLE_REFERENCE"), ("ontology_version", "ONTOLOGY_DRIFT"),
                    ("principle_registry_version", "PRINCIPLE_REFERENCE")
                ]:
                    if name in fields or field.startswith(name + "."):
                        code = diagnostic
                        break
                if kind == "repository" and code == "SCHEMA":
                    code = "METADATA"
                if kind == "bundle" and field.startswith("authority_conflicts"):
                    code = "AUTHORITY_CONFLICT"
                report(code, f"{label}.{field}".rstrip("."), error.message)
            return not errors

        if not valid("repository", manifest, "repository.yaml"):
            return diagnostics, records
        repo = manifest["repository"]
        if repo["ontology_version"] != self.model["ontology_version"]:
            report("ONTOLOGY_DRIFT", repo["id"], "repository ontology version does not match the pinned model")
        if (repo["principle_registry_version"] != self.registry["version"]
                or self.registry["version"] != self.model["principle_registry_version"]):
            report("PRINCIPLE_REFERENCE", repo["id"], "repository and pinned registry versions differ")

        extensions = {}
        used_labels = {item["label"].casefold() for item in self.vocabulary.values()}
        for extension in repo.get("extensions", []):
            key = extension["id"]
            label = extension["label"].casefold()
            if key in extensions or label in used_labels:
                report("TERMINOLOGY_DRIFT", key, "extension duplicates a declared ID or label")
            used_labels.add(label)
            extensions[key] = extension
        vocabulary = self.vocabulary | extensions

        def provenance(items, label):
            for origin in items:
                if origin["revision"].strip().lower() in MOVING_REVISIONS:
                    report("PROVENANCE", label, "use a fixed release, revision or content digest")

        def validate_object(item):
            label = item.get("id", "<object>")
            kind = item.get("type")
            if not isinstance(kind, str) or kind not in self.prefixes:
                report("ONTOLOGY_DRIFT", str(label), f"unknown object type {kind!r}")
                return False
            if not valid(kind, item, str(label)):
                return False
            if item["ontology_version"] != self.model["ontology_version"]:
                report("ONTOLOGY_DRIFT", label, "object ontology version does not match the pinned model")
            if kind == "principle" and not label.startswith("P-" + {
                "constitutional": "0", "accessibility": "1", "assessment": "2", "ai_governance": "3"
            }[item["category"]]):
                report("PRINCIPLE_REFERENCE", label, "identifier does not match its registry tier")
            if kind != "principle" and self.ranks[item["authority"]["level"]] < self.ranks[repo["authority_level"]]:
                report("AUTHORITY_CONFLICT", label, "object overstates authority of its publishing repository")
            for principle in item["principles"]:
                if principle not in self.principles:
                    report("PRINCIPLE_REFERENCE", label, f"unknown principle {principle}")
            provenance(item["provenance"], label)
            seen = set()
            for concept in item["concepts"]:
                key = concept["id"]
                if key not in vocabulary:
                    report("ONTOLOGY_DRIFT", label, f"unknown concept {key}")
                elif concept["label"] != vocabulary[key]["label"] or key in seen:
                    report("TERMINOLOGY_DRIFT", label, f"non-canonical or repeated label for {key}")
                seen.add(key)
            review = item.get("review")
            if review and not item["created"] <= review["reviewed_on"] < review["next_review"]:
                report("REVIEW", label, "require created ≤ reviewed_on < next_review")
            if kind == "evidence" and item["knowledge_basis"] != "observation":
                report("EVIDENCE_BASIS", label, "record the observed or collected source; represent inferences as claims or findings")
            return True

        provenance(repo.get("authority_sources", []), repo["id"])
        for key, concept in self.vocabulary.items():
            if not concept["default_principles"] or not set(concept["default_principles"]) <= self.principles.keys():
                report("PRINCIPLE_REFERENCE", key, "ontology defaults must reference the pinned registry")
        if len(self.principles) != len(self.registry["objects"]):
            report("DUPLICATE_ID", "principles.json", "registry repeats an identifier")
        for item in self.registry["objects"]:
            validate_object(item)
        conflicts = {}
        for source, bundle in bundles:
            if not valid("bundle", bundle, source):
                continue
            items = chain(bundle.get("entities", []),
                          (item for item in bundle["objects"] if validate_object(item)))
            for item in items:
                label = item["id"]
                if (repo["id"] == CONSTITUTION and Path(source).name == "principle_examples.yaml"
                        and item["type"] == "principle" and self.principles.get(label) == item):
                    continue
                if label in graph or item["type"] == "principle":
                    report("DUPLICATE_ID", label, "identifier is repeated or reserved by the constitutional registry")
                    continue
                graph[label] = item
                if item["type"] in self.prefixes:
                    records[label] = item
            for conflict in bundle.get("authority_conflicts", []):
                key = frozenset(conflict["objects"])
                if key in conflicts:
                    report("AUTHORITY_CONFLICT", source, "duplicate conflict record")
                conflicts[key] = conflict

        linked = {}
        for label, item in graph.items():
            by_predicate = {}
            linked[label] = by_predicate
            for edge in item["relationships"]:
                predicate, target = edge["predicate"], edge["target"]
                other = graph.get(target)
                options = self.model["relationship_rules"].get(predicate, [])
                if (other is None or target == label
                        or not any(item["type"] in rule["source_types"] and
                                   other["type"] in rule["target_types"] for rule in options)
                        or (predicate == "supersedes" and item["type"] != other["type"])):
                    report("RELATIONSHIP", label, f"unsupported or unresolved edge {predicate} → {target}")
                    continue
                by_predicate.setdefault(predicate, set()).add(target)
                if predicate == "contradicts" and frozenset((label, target)) not in conflicts:
                    report("AUTHORITY_CONFLICT", label, f"record the conflict with {target}")

        for label, item in records.items():
            kind = item["type"]
            edges = linked[label]
            for rule in self.model["relationship_requirements"].get(kind, []):
                if "states" in rule and item["state"] not in rule["states"]:
                    continue
                targets = {target for predicate in rule["predicates"] for target in edges.get(predicate, ())}
                if "target_type" in rule:
                    targets = {target for target in targets if graph[target]["type"] == rule["target_type"]}
                if len(targets) < rule["min"] or ("max" in rule and len(targets) > rule["max"]):
                    report(rule["code"], label, f"invalid cardinality for {', '.join(rule['predicates'])}")
            if kind == "claim":
                self.check_claim(item, edges, report)
            elif kind == "finding":
                for assessment in edges.get("result_of", set()):
                    if not edges.get("evidenced_by", set()) <= linked[assessment].get("uses", set()):
                        report("FINDING_EVIDENCE", label, "finding evidence must appear in its assessment")
            elif kind == "outcome" and item["outcome_type"] == "observed" and not edges.get("evidenced_by"):
                report("OUTCOME_EVIDENCE", label, "observed outcomes require evidence")
            elif kind == "comparable_experience":
                self.check_comparison(item, edges, report)
        for conflict in conflicts.values():
            self.check_conflict(conflict, records, linked, report)

        # Require every chain of replacements to terminate.
        for label in records:
            agenda = list(linked[label].get("supersedes", ()))
            visited = set()
            while agenda:
                target = agenda.pop()
                if target == label:
                    report("RELATIONSHIP", label, "replacement history contains a cycle")
                    break
                if target not in visited:
                    visited.add(target)
                    agenda.extend(linked[target].get("supersedes", ()))

        return sorted(set(diagnostics)), graph

    @staticmethod
    def check_claim(item, edges, report):
        label = item["id"]
        status = item["status"]
        supporting = edges.get("supported_by", set())
        challenging = edges.get("challenged_by", set())
        if status in {"supported", "partially_supported"} and not supporting:
            report("CLAIM_EVIDENCE", label, "status requires supporting evidence")
        if status in {"challenged", "refuted"} and not challenging:
            report("CLAIM_EVIDENCE", label, "status requires challenging evidence")
        if (supporting and challenging and status == "supported") or supporting & challenging:
            report("CLAIM_EVIDENCE", label, "qualify contradictory evidence and distinguish its records or locations")
        if not supporting and not challenging and item["state"] not in REVIEWED_STATES:
            if status == "uncertain" and item.get("evidence_gap"):
                report("CLAIM_EVIDENCE", label, "unresolved evidence gap in provisional claim", "warning")
            else:
                report("CLAIM_EVIDENCE", label, "record an uncertain status and explain the evidence gap")

    @staticmethod
    def check_comparison(item, edges, report):
        label = item["id"]
        dimensions = item["dimensions"]
        statuses = {dimension["result"] for dimension in dimensions}
        expected = ("unknown" if statuses == {"unknown"} else
                    "comparable" if statuses == {"comparable"} else
                    "not_comparable" if "not_comparable" in statuses and "comparable" not in statuses
                    else "partially_comparable")
        if (len({dimension["dimension"] for dimension in dimensions}) != len(dimensions) or
                {dimension["measure"] for dimension in dimensions} != edges.get("measured_by", set())):
            report("COMPARISON_MEASURE", label, "use one result per dimension and link each measure")
        if expected != item["status"] or (expected != "unknown" and not edges.get("evidenced_by")):
            report("COMPARISON_RESULT", label, "status must reflect the dimensions and cite evidence for known results")

    def check_conflict(self, conflict, records, linked, report):
        pair = conflict["objects"]
        label = " / ".join(pair)
        if any(key not in records or records[key]["authority"]["scope"] != conflict["scope"] for key in pair):
            report("AUTHORITY_CONFLICT", label, "conflict requires two resolvable objects within the declared scope")
            return
        if conflict["status"] == "open":
            report("AUTHORITY_CONFLICT", label, "overlapping conflict awaits human resolution")
            return
        selected = conflict["selected"]
        decision = records.get(conflict["decision"], {})
        if (selected not in pair or decision.get("type") != "decision" or
                decision["state"] != "active" or decision["disposition"] != "accepted" or
                decision["authority"]["scope"] != conflict["scope"]):
            report("AUTHORITY_CONFLICT", label, "resolution requires a selected object and an active accepted decision in scope")
            return
        ranks = [self.ranks[records[key]["authority"]["level"]] for key in pair]
        selected_rank = ranks[pair.index(selected)]
        method = conflict["method"]
        if (selected_rank != min(ranks) or (ranks[0] == ranks[1] and method != "human_review")
                or (ranks[0] != ranks[1] and method != "precedence")):
            report("AUTHORITY_CONFLICT", label, "apply higher authority; escalate equal rank for human review")
        supports = linked[decision["id"]].get("considers", set())
        if not any(records[key]["type"] == "evidence" for key in supports):
            report("AUTHORITY_CONFLICT", label, "resolution decision needs evidence of authority and applicability")

    @staticmethod
    def index(manifest, records, revision, framework_revision=None):
        repo = manifest["repository"]["id"]
        framework_revision = revision if repo == CONSTITUTION else framework_revision
        if not all(value and re.fullmatch(r"[0-9a-f]{40}", value) for value in (revision, framework_revision)):
            raise ValueError("provide a full Git commit SHA for the host and, for an adopting repository, the framework")
        incoming = defaultdict(list)
        for key, record in sorted(records.items()):
            for edge in sorted(record["relationships"], key=lambda item: (item["predicate"], item["target"])):
                incoming[edge["target"]].append({
                    "source": key, "type": record["type"], "predicate": edge["predicate"],
                })
            for principle in record.get("principles", []):
                incoming[principle].append({
                    "source": key, "type": record["type"], "predicate": "principle_reference",
                })
        entries = []
        for key, record in sorted(records.items()):
            kind = record["type"]
            namespace, commit = (CONSTITUTION, framework_revision) if kind == "principle" else (repo, revision)
            entries.append({
                "uri": f"dfw://{namespace}/{commit}/{kind}/{key}",
                "mimeType": "application/json",
                "repository": namespace,
                "revision": commit,
                "object": record,
                "incoming": incoming[key] if kind != "principle" else [],
            })
        return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=ROOT / "repository.yaml")
    parser.add_argument("--bundle", type=Path, action="append",
                        help="object bundle; repeat for every file in one repository snapshot")
    parser.add_argument("--revision", help="full commit SHA of the input snapshot")
    parser.add_argument("--framework-revision", help="full commit SHA of the pinned constitution")
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--index", action="store_true", help="emit MCP reference index as JSON")
    choice.add_argument("--get", nargs=2, metavar=("TYPE", "ID"), help="look up one exact object")
    args = parser.parse_args()
    if args.manifest.resolve() != ROOT / "repository.yaml" and not args.bundle:
        parser.error("provide at least one --bundle for an adopting repository")
    paths = args.bundle or sorted((ROOT / "examples").glob("*.yaml"))
    try:
        constitution = Constitution()
        manifest = read(args.manifest)
        diagnostics, records = constitution.validate(manifest, [(str(path), read(path)) for path in paths])
        for severity, code, location, detail in diagnostics:
            print(f"{severity.upper()} {code} {location}: {detail}", file=sys.stderr)
        if any(severity == "error" for severity, *_ in diagnostics):
            return 1
        if args.index or args.get:
            index = constitution.index(manifest, records, args.revision, args.framework_revision)
            if args.get:
                kind, key = args.get
                if key not in records or records[key]["type"] != kind:
                    print("OBJECT_NOT_FOUND", file=sys.stderr)
                    return 3
                index = next(entry for entry in index if entry["object"]["id"] == key)
            print(json.dumps(index, ensure_ascii=False, indent=2, sort_keys=True))
        else:
            object_count = sum(item["type"] in constitution.prefixes for item in records.values())
            print(f"Validated {object_count} knowledge objects and {len(records) - object_count} entity records "
                  f"across {len(paths)} bundles")
        return 0
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f"INPUT: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
