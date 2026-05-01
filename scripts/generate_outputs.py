#!/usr/bin/env python3

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS_JSON = ROOT / "artifacts.json"
CATALOG_MD = ROOT / "CATALOG.md"
ARTIFACTS_CSV = ROOT / "artifacts.csv"


CATEGORY_TITLES = {
    "official_project_artifact": "Official Project Artifacts",
    "community_operator_tool": "Community Operator Tools",
    "community_infrastructure_service": "Community Infrastructure and Services",
}


def load_registry():
    with ARTIFACTS_JSON.open() as fh:
        return json.load(fh)


def bool_label(value):
    return "yes" if value else "no"


def join_list(values):
    if not values:
        return "none"
    return "; ".join(values)


def write_catalog(registry):
    artifacts = registry["artifacts"]
    grouped = {key: [] for key in CATEGORY_TITLES}
    for artifact in artifacts:
        grouped.setdefault(artifact["category"], []).append(artifact)

    lines = [
        "# Post Fiat Artifact Catalog",
        "",
        f"Source of truth: `artifacts.json`  ",
        f"Generated from registry version `{registry['version']}` on `{registry['last_generated_at']}`.",
        "",
    ]

    for category_key, title in CATEGORY_TITLES.items():
        lines.extend([f"## {title}", ""])
        for artifact in grouped.get(category_key, []):
            entry_points = artifact["contributor_entry_points"]
            portability = artifact["portability_beyond_post_fiat"]
            lines.extend(
                [
                    f"### {artifact['name']}",
                    f"- `artifact_id`: `{artifact['artifact_id']}`",
                    f"- Type: `{artifact['artifact_type']}`",
                    f"- Status: `{artifact['status']}`",
                    f"- Public URL: {artifact['public_url']}",
                    f"- Repo URL: {artifact['repo_url'] or 'unknown'}",
                    f"- Maintainer: {artifact['maintainer']}",
                    f"- License: {artifact['license']}",
                    f"- Verification level: `{artifact['verification_level']}`",
                    f"- Last verified: `{artifact['last_verified_at']}`",
                    f"- Summary: {artifact['short_description']}",
                    f"- Inputs: {join_list(artifact['inputs_consumed'])}",
                    f"- Outputs: {join_list(artifact['outputs_or_formats_produced'])}",
                    f"- APIs/endpoints: {join_list(artifact['exposed_apis_or_endpoints'])}",
                    f"- Upstream dependencies: {join_list(artifact['upstream_dependencies'])}",
                    f"- Known downstream consumers: {join_list(artifact['known_downstream_consumers'])}",
                    f"- Portability: `{portability['assessment']}` - {portability['rationale']}",
                    f"- Local reproduction path: {join_list(artifact['local_reproduction_or_test_path'])}",
                    f"- Beginner task: {artifact['beginner_task_suggestion']}",
                    (
                        "- Contributor entry points: "
                        f"`can_reproduce={bool_label(entry_points['can_reproduce'])}`, "
                        f"`can_extend={bool_label(entry_points['can_extend'])}`, "
                        f"`can_integrate={bool_label(entry_points['can_integrate'])}`, "
                        f"`can_fork={bool_label(entry_points['can_fork'])}`"
                    ),
                    "",
                ]
            )

    CATALOG_MD.write_text("\n".join(lines))


def write_csv(registry):
    fieldnames = [
        "artifact_id",
        "name",
        "category",
        "artifact_type",
        "status",
        "public_url",
        "repo_url",
        "maintainer",
        "license",
        "network_specificity",
        "verification_level",
        "last_verified_at",
        "sampled_endpoint_url",
        "sampled_endpoint_http_status",
        "inputs_consumed",
        "outputs_or_formats_produced",
        "exposed_apis_or_endpoints",
        "upstream_dependencies",
        "known_downstream_consumers",
        "portability_assessment",
        "portability_rationale",
        "beginner_task_suggestion",
        "can_reproduce",
        "can_extend",
        "can_integrate",
        "can_fork",
        "source_of_truth",
    ]

    with ARTIFACTS_CSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for artifact in registry["artifacts"]:
            writer.writerow(
                {
                    "artifact_id": artifact["artifact_id"],
                    "name": artifact["name"],
                    "category": artifact["category"],
                    "artifact_type": artifact["artifact_type"],
                    "status": artifact["status"],
                    "public_url": artifact["public_url"],
                    "repo_url": artifact["repo_url"] or "",
                    "maintainer": artifact["maintainer"],
                    "license": artifact["license"],
                    "network_specificity": artifact["network_specificity"],
                    "verification_level": artifact["verification_level"],
                    "last_verified_at": artifact["last_verified_at"],
                    "sampled_endpoint_url": artifact["verification"]["sampled_endpoint_url"] or "",
                    "sampled_endpoint_http_status": artifact["verification"]["sampled_endpoint_http_status"] or "",
                    "inputs_consumed": join_list(artifact["inputs_consumed"]),
                    "outputs_or_formats_produced": join_list(artifact["outputs_or_formats_produced"]),
                    "exposed_apis_or_endpoints": join_list(artifact["exposed_apis_or_endpoints"]),
                    "upstream_dependencies": join_list(artifact["upstream_dependencies"]),
                    "known_downstream_consumers": join_list(artifact["known_downstream_consumers"]),
                    "portability_assessment": artifact["portability_beyond_post_fiat"]["assessment"],
                    "portability_rationale": artifact["portability_beyond_post_fiat"]["rationale"],
                    "beginner_task_suggestion": artifact["beginner_task_suggestion"],
                    "can_reproduce": bool_label(artifact["contributor_entry_points"]["can_reproduce"]),
                    "can_extend": bool_label(artifact["contributor_entry_points"]["can_extend"]),
                    "can_integrate": bool_label(artifact["contributor_entry_points"]["can_integrate"]),
                    "can_fork": bool_label(artifact["contributor_entry_points"]["can_fork"]),
                    "source_of_truth": join_list(artifact["source_of_truth"]),
                }
            )


def main():
    registry = load_registry()
    write_catalog(registry)
    write_csv(registry)


if __name__ == "__main__":
    main()
