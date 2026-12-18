import argparse
import json
import unicodedata
from pathlib import Path
from typing import Any


DEFAULT_MANUAL_DIR = Path("/Users/pilarjara/EDACCIT_metadata/datasets/metadata")
DEFAULT_GENERATED_DIR = Path("generated_metadata")

DEFAULT_ALIASES = {
    "espana-aeropuertos-trafico-civil.jsonld": "espana-aeropuertos-trafico-civil-2016.jsonld",
    "FC-lastcycle-daily-Castellón.jsonld": "FC-lastcycle-daily-Castellon.jsonld",
    "FC-lastcycle-daily-Maó-Mahón.jsonld": "FC-lastcycle-daily-Mao-Mahon.jsonld",
}

DETERMINISTIC_EXCLUDE_PATTERNS = (
    ".dct:title",
    ".dct:description",
    ".dcat:keyword",
    ".dct:rights",
    ".dct:provenance",
    ".adms:versionNotes",
    ".foaf:page",
    ".dcat:contactPoint",
    ".dct:creator",
    ".dct:license",
    ".dct:accessRights",
    ".dct:source",
    ".dcat:service",
    ".dcat:DataService",
    ".vcard:",
    ".dcat:CatalogRecord",
)

DETERMINISTIC_EXCLUDE_NODE_TYPES = (
    "@graph.dcat:DataService",
    "@graph.vcard:Kind",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Compare trusted/manual DCAT JSON-LD files with generated JSON-LD files "
            "and report field coverage, missing fields and differing values."
        )
    )
    parser.add_argument("--manual-dir", type=Path, default=DEFAULT_MANUAL_DIR)
    parser.add_argument("--generated-dir", type=Path, default=DEFAULT_GENERATED_DIR)
    parser.add_argument("--output-json", type=Path, help="Optional JSON report path")
    parser.add_argument("--output-md", type=Path, help="Optional Markdown report path")
    parser.add_argument(
        "--max-items",
        type=int,
        default=25,
        help="Maximum missing/different/extra paths to show per file in console and Markdown",
    )
    parser.add_argument(
        "--only",
        nargs="*",
        help="Optional list of manual JSON-LD file names to compare",
    )
    parser.add_argument(
        "--scope",
        choices=["deterministic", "full"],
        default="deterministic",
        help=(
            "deterministic compares only fields that should be mechanically extracted "
            "or filled by stable rules; full compares every JSON-LD leaf field."
        ),
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report = compare_directories(
        manual_dir=args.manual_dir,
        generated_dir=args.generated_dir,
        only=set(args.only or []),
        scope=args.scope,
    )
    print_console_report(report, args.max_items)

    if args.output_json:
        args.output_json.write_text(
            json.dumps(report, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    if args.output_md:
        args.output_md.write_text(
            markdown_report(report, args.max_items),
            encoding="utf-8",
        )


def compare_directories(
    manual_dir: Path,
    generated_dir: Path,
    only: set[str],
    scope: str,
) -> dict[str, Any]:
    manual_files = sorted(manual_dir.glob("*.jsonld"))
    generated_files = {path.name: path for path in generated_dir.glob("*.jsonld")}

    comparisons = []
    unmatched_manual = []
    matched_generated = set()

    for manual_path in manual_files:
        if only and manual_path.name not in only:
            continue
        generated_path = find_generated_match(manual_path, generated_files)
        if generated_path is None:
            unmatched_manual.append(str(manual_path))
            continue
        matched_generated.add(generated_path.name)
        comparisons.append(compare_files(manual_path, generated_path, scope))

    unmatched_generated = [
        str(path)
        for name, path in sorted(generated_files.items())
        if name not in matched_generated
    ]
    summary = summarize(comparisons)
    return {
        "manual_dir": str(manual_dir),
        "generated_dir": str(generated_dir),
        "scope": scope,
        "summary": summary,
        "comparisons": comparisons,
        "unmatched_manual": unmatched_manual,
        "unmatched_generated": unmatched_generated,
    }


def find_generated_match(
    manual_path: Path,
    generated_files: dict[str, Path],
) -> Path | None:
    if manual_path.name in generated_files:
        return generated_files[manual_path.name]

    alias = DEFAULT_ALIASES.get(manual_path.name)
    if alias in generated_files:
        return generated_files[alias]

    manual_slug = slug(manual_path.stem)
    for generated_name, generated_path in generated_files.items():
        generated_slug = slug(Path(generated_name).stem)
        if manual_slug == generated_slug:
            return generated_path
        if manual_slug in generated_slug or generated_slug in manual_slug:
            return generated_path
    return None


def compare_files(manual_path: Path, generated_path: Path, scope: str) -> dict[str, Any]:
    manual = load_jsonld(manual_path)
    generated = load_jsonld(generated_path)
    manual_flat = flatten_graph(manual)
    generated_flat = flatten_graph(generated)
    ignored_manual_paths: list[str] = []
    ignored_generated_paths: list[str] = []

    if scope == "deterministic":
        manual_flat, ignored_manual_paths = filter_deterministic_paths(manual_flat)
        generated_flat, ignored_generated_paths = filter_deterministic_paths(generated_flat)

    manual_paths = set(manual_flat)
    generated_paths = set(generated_flat)
    common_paths = manual_paths & generated_paths
    missing_paths = sorted(manual_paths - generated_paths)
    extra_paths = sorted(generated_paths - manual_paths)
    different_values = []
    equal_count = 0

    for path in sorted(common_paths):
        manual_value = manual_flat[path]
        generated_value = generated_flat[path]
        if manual_value == generated_value:
            equal_count += 1
        else:
            different_values.append(
                {
                    "path": path,
                    "manual": manual_value,
                    "generated": generated_value,
                }
            )

    coverage = len(common_paths) / len(manual_paths) if manual_paths else 1.0
    equality = equal_count / len(common_paths) if common_paths else 1.0
    return {
        "manual_file": str(manual_path),
        "generated_file": str(generated_path),
        "scope": scope,
        "manual_leaf_fields": len(manual_paths),
        "generated_leaf_fields": len(generated_paths),
        "covered_manual_fields": len(common_paths),
        "equal_leaf_fields": equal_count,
        "coverage_ratio": round(coverage, 4),
        "equality_ratio_on_covered_fields": round(equality, 4),
        "manual_node_types": node_type_counts(manual),
        "generated_node_types": node_type_counts(generated),
        "missing_paths": missing_paths,
        "extra_paths": extra_paths,
        "different_values": different_values,
        "ignored_manual_paths": ignored_manual_paths,
        "ignored_generated_paths": ignored_generated_paths,
    }


def filter_deterministic_paths(flat: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    kept = {}
    ignored = []
    for path, value in flat.items():
        if is_deterministic_path(path):
            kept[path] = value
        else:
            ignored.append(path)
    return kept, sorted(ignored)


def is_deterministic_path(path: str) -> bool:
    if any(path.startswith(prefix) for prefix in DETERMINISTIC_EXCLUDE_NODE_TYPES):
        return False
    return not any(pattern in path for pattern in DETERMINISTIC_EXCLUDE_PATTERNS)


def load_jsonld(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def flatten_graph(data: dict[str, Any]) -> dict[str, Any]:
    graph = data.get("@graph", [])
    typed_nodes = sorted(
        graph,
        key=lambda node: (
            str(node.get("@type", "")),
            str(node.get("@id", "")),
        ),
    )
    type_indexes: dict[str, int] = {}
    flat: dict[str, Any] = {}
    for node in typed_nodes:
        node_type = str(node.get("@type", "unknown"))
        index = type_indexes.get(node_type, 0)
        type_indexes[node_type] = index + 1
        prefix = f"@graph.{node_type}[{index}]"
        flatten_value(node, prefix, flat)
    return flat


def flatten_value(value: Any, path: str, flat: dict[str, Any]) -> None:
    if isinstance(value, dict):
        for key in sorted(value):
            flatten_value(value[key], f"{path}.{key}", flat)
        return
    if isinstance(value, list):
        for index, item in enumerate(value):
            flatten_value(item, f"{path}[{index}]", flat)
        if not value:
            flat[path] = []
        return
    flat[path] = value


def node_type_counts(data: dict[str, Any]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for node in data.get("@graph", []):
        node_type = str(node.get("@type", "unknown"))
        counts[node_type] = counts.get(node_type, 0) + 1
    return dict(sorted(counts.items()))


def summarize(comparisons: list[dict[str, Any]]) -> dict[str, Any]:
    if not comparisons:
        return {
            "file_count": 0,
            "average_coverage_ratio": 0,
            "average_equality_ratio_on_covered_fields": 0,
        }
    return {
        "file_count": len(comparisons),
        "average_coverage_ratio": round(
            sum(item["coverage_ratio"] for item in comparisons) / len(comparisons),
            4,
        ),
        "average_equality_ratio_on_covered_fields": round(
            sum(item["equality_ratio_on_covered_fields"] for item in comparisons)
            / len(comparisons),
            4,
        ),
    }


def print_console_report(report: dict[str, Any], max_items: int) -> None:
    summary = report["summary"]
    print("Metadata comparison report")
    print(f"Manual dir:    {report['manual_dir']}")
    print(f"Generated dir: {report['generated_dir']}")
    print(f"Scope:         {report['scope']}")
    print(
        "Summary: "
        f"{summary['file_count']} compared, "
        f"avg coverage={summary['average_coverage_ratio']:.2%}, "
        f"avg equality={summary['average_equality_ratio_on_covered_fields']:.2%}"
    )
    print()

    for item in report["comparisons"]:
        print(Path(item["manual_file"]).name)
        print(f"  generated: {Path(item['generated_file']).name}")
        print(
            "  coverage: "
            f"{item['covered_manual_fields']}/{item['manual_leaf_fields']} "
            f"({item['coverage_ratio']:.2%})"
        )
        print(
            "  equal covered values: "
            f"{item['equal_leaf_fields']}/{item['covered_manual_fields']} "
            f"({item['equality_ratio_on_covered_fields']:.2%})"
        )
        print(f"  manual node types:    {item['manual_node_types']}")
        print(f"  generated node types: {item['generated_node_types']}")
        print_path_preview("missing", item["missing_paths"], max_items)
        print_path_preview("different", item["different_values"], max_items)
        print_path_preview("extra", item["extra_paths"], max_items)
        print(f"  ignored manual fields for scope: {len(item['ignored_manual_paths'])}")
        print(f"  ignored generated fields for scope: {len(item['ignored_generated_paths'])}")
        print()

    if report["unmatched_manual"]:
        print("Manual files without generated match:")
        for path in report["unmatched_manual"]:
            print(f"  {path}")
        print()

    if report["unmatched_generated"]:
        print("Generated files without manual match:")
        for path in report["unmatched_generated"]:
            print(f"  {path}")


def print_path_preview(label: str, values: list[Any], max_items: int) -> None:
    print(f"  {label}: {len(values)}")
    for value in values[:max_items]:
        if isinstance(value, dict):
            print(f"    - {value['path']}")
            print(f"      manual:    {shorten(value['manual'])}")
            print(f"      generated: {shorten(value['generated'])}")
        else:
            print(f"    - {value}")
    if len(values) > max_items:
        print(f"    ... {len(values) - max_items} more")


def markdown_report(report: dict[str, Any], max_items: int) -> str:
    lines = [
        "# Metadata Comparison Report",
        "",
        f"- Manual dir: `{report['manual_dir']}`",
        f"- Generated dir: `{report['generated_dir']}`",
        f"- Scope: `{report['scope']}`",
        f"- Compared files: `{report['summary']['file_count']}`",
        f"- Average coverage: `{report['summary']['average_coverage_ratio']:.2%}`",
        f"- Average equality: `{report['summary']['average_equality_ratio_on_covered_fields']:.2%}`",
        "",
    ]
    for item in report["comparisons"]:
        lines.extend(
            [
                f"## {Path(item['manual_file']).name}",
                "",
                f"- Generated: `{Path(item['generated_file']).name}`",
                f"- Coverage: `{item['covered_manual_fields']}/{item['manual_leaf_fields']} ({item['coverage_ratio']:.2%})`",
                f"- Equal covered values: `{item['equal_leaf_fields']}/{item['covered_manual_fields']} ({item['equality_ratio_on_covered_fields']:.2%})`",
                f"- Manual node types: `{item['manual_node_types']}`",
                f"- Generated node types: `{item['generated_node_types']}`",
                "",
            ]
        )
        append_markdown_list(lines, "Missing paths", item["missing_paths"], max_items)
        append_markdown_differences(lines, item["different_values"], max_items)
        append_markdown_list(lines, "Extra generated paths", item["extra_paths"], max_items)
        lines.extend(
            [
                f"### Ignored by scope",
                "",
                f"- Manual fields ignored: `{len(item['ignored_manual_paths'])}`",
                f"- Generated fields ignored: `{len(item['ignored_generated_paths'])}`",
                "",
            ]
        )
    if report["unmatched_manual"]:
        append_markdown_list(lines, "Manual files without generated match", report["unmatched_manual"], max_items)
    if report["unmatched_generated"]:
        append_markdown_list(lines, "Generated files without manual match", report["unmatched_generated"], max_items)
    return "\n".join(lines) + "\n"


def append_markdown_list(lines: list[str], title: str, values: list[str], max_items: int) -> None:
    lines.extend([f"### {title}", "", f"Count: `{len(values)}`", ""])
    for value in values[:max_items]:
        lines.append(f"- `{value}`")
    if len(values) > max_items:
        lines.append(f"- ... `{len(values) - max_items}` more")
    lines.append("")


def append_markdown_differences(lines: list[str], values: list[dict[str, Any]], max_items: int) -> None:
    lines.extend(["### Different values", "", f"Count: `{len(values)}`", ""])
    for value in values[:max_items]:
        lines.append(f"- `{value['path']}`")
        lines.append(f"  - manual: `{shorten(value['manual'])}`")
        lines.append(f"  - generated: `{shorten(value['generated'])}`")
    if len(values) > max_items:
        lines.append(f"- ... `{len(values) - max_items}` more")
    lines.append("")


def slug(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = "".join(char for char in normalized if not unicodedata.combining(char))
    return "".join(char.lower() if char.isalnum() else "-" for char in ascii_text).strip("-")


def shorten(value: Any, limit: int = 140) -> str:
    text = json.dumps(value, ensure_ascii=False) if not isinstance(value, str) else value
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


if __name__ == "__main__":
    main()
