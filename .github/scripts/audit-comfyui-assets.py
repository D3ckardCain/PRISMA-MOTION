#!/usr/bin/env python3
"""Compare filenames referenced by ComfyUI workflow nodes with local model stores."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ASSET_NAME = re.compile(
    r"^[A-Za-z0-9][A-Za-z0-9._+() -]*\.(?:safetensors|gguf|onnx|pt|pth|bin|ckpt)$",
    re.IGNORECASE,
)


def collect_strings(value: object):
    if isinstance(value, str):
        candidate = value.strip().strip("\"'`")
        if ASSET_NAME.fullmatch(candidate):
            yield candidate
    elif isinstance(value, dict):
        for child in value.values():
            yield from collect_strings(child)
    elif isinstance(value, (list, tuple)):
        for child in value:
            yield from collect_strings(child)


def workflow_nodes(nodes: object):
    if isinstance(nodes, list):
        for node in nodes:
            if isinstance(node, dict):
                yield node
    elif isinstance(nodes, dict):  # API-format workflow
        yield from (node for node in nodes.values() if isinstance(node, dict))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--active", type=Path, default=Path(r"I:\PESOS\PRISMA_MOTION\ComfyUI\models"))
    parser.add_argument("--downloads", type=Path, default=Path(r"I:\PESOS\PRISMA_MOTION\DESCARGAS_MODELOS"))
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    workflow_root = args.repo / "workflows" / "comfyui"
    output = args.output or args.repo / "docs" / "COMFYUI_WORKFLOW_ASSET_AUDIT.md"
    refs: dict[str, dict[str, object]] = {}
    workflows = sorted(workflow_root.rglob("*.json"))

    for path in workflows:
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            continue
        relative = path.relative_to(workflow_root).as_posix().replace("/", "\\")
        node_sets = [data.get("nodes", [])] if isinstance(data, dict) else [data]
        definitions = data.get("definitions", {}) if isinstance(data, dict) else {}
        node_sets.extend(
            graph.get("nodes", [])
            for graph in definitions.get("subgraphs", [])
            if isinstance(graph, dict)
        )
        for nodes in node_sets:
            for node in workflow_nodes(nodes):
                values = [node.get("widgets_values", []), node.get("inputs", {})]
                for value in values:
                    for name in collect_strings(value):
                        key = name.casefold()
                        if key not in refs:
                            refs[key] = {"name": name, "workflows": set()}
                        refs[key]["workflows"].add(relative)

    inventory: dict[str, list[tuple[str, str]]] = {}
    for base, label in ((args.active, "ACTIVO"), (args.downloads, "DESCARGAS")):
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_file():
                inventory.setdefault(path.name.casefold(), []).append(
                    (label, str(path.relative_to(base)).replace("/", "\\"))
                )

    active_count = sum(
        any(label == "ACTIVO" for label, _ in inventory.get(key, [])) for key in refs
    )
    download_only_count = sum(
        bool(inventory.get(key))
        and not any(label == "ACTIVO" for label, _ in inventory.get(key, []))
        for key in refs
    )
    unmatched_count = sum(not inventory.get(key) for key in refs)
    lines = [
        "# Auditoría offline de assets requeridos por workflows ComfyUI",
        "",
        f"Workflows leídos: **{len(workflows)}**. Se recogen valores de nodos (`widgets_values`/`inputs`), no texto explicativo incrustado en notas.",
        "",
        f"Referencias exactas: **{len(refs)}** — **{active_count}** con nombre presente en modelos activos, **{download_only_count}** solo en Descargas, **{unmatched_count}** sin coincidencia exacta.",
        "",
        "## Resumen por familia",
        "",
        "| Familia | Activos por nombre | Solo en Descargas | Sin coincidencia exacta |",
        "|---|---:|---:|---:|",
    ]
    family_names: dict[str, set[str]] = {}
    for key, item in refs.items():
        for workflow in item["workflows"]:
            parts = workflow.split("\\")
            family = "\\".join(parts[:2]) if len(parts) > 1 and parts[0] == "video" else parts[0]
            family_names.setdefault(family, set()).add(key)
    for family, names in sorted(family_names.items()):
        active = sum(any(label == "ACTIVO" for label, _ in inventory.get(name, [])) for name in names)
        download_only = sum(
            bool(inventory.get(name))
            and not any(label == "ACTIVO" for label, _ in inventory.get(name, []))
            for name in names
        )
        unmatched = sum(not inventory.get(name) for name in names)
        lines.append(f"| `{family}` | {active} | {download_only} | {unmatched} |")
    lines.extend([
        "",
        f"Raíces cruzadas: `{args.active}` y `{args.downloads}`. Coincidir por nombre no demuestra compatibilidad de arquitectura.",
        "",
        "| Archivo requerido | Estado por nombre | Ubicaciones encontradas | Workflows que lo referencian |",
        "|---|---|---|---|",
    ])
    for key, item in sorted(refs.items()):
        locations = inventory.get(key, [])
        status = (
            "Activo"
            if any(label == "ACTIVO" for label, _ in locations)
            else "En descargas" if locations else "Sin coincidencia exacta"
        )
        found = "<br>".join(f"`{label}: {path}`" for label, path in locations) or "—"
        used_by = "<br>".join(f"`{path}`" for path in sorted(item["workflows"]))
        lines.append(f"| `{item['name']}` | {status} | {found} | {used_by} |")

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Audited {len(workflows)} workflows and {len(refs)} exact asset names -> {output}")


if __name__ == "__main__":
    main()
