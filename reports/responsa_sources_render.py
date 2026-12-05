#!/usr/bin/env python3
"""Render the responsa-sources taxonomy (YAML) as a Markdown document.

Usage: python3 responsa_sources_render.py responsa_sources_taxonomy.yaml "Responsa sources by category.md"
"""
import sys

import yaml

LABELS = [
    ("what", "What it is"),
    ("weight", "Weight"),
    ("examples", "Examples"),
    ("access", "Where to find it"),
    ("cautions", "Watch for"),
    ("see_also", "See also"),
]


def title(node):
    """Return 'Name (Hebrew), span' for a node."""
    text = node["name"]
    if node.get("he"):
        text += f" ({node['he']})"
    if node.get("span"):
        text += f", {node['span']}"
    return text


def overview(nodes, depth=0):
    lines = []
    for node in nodes:
        lines.append(f"{'  ' * depth}- **{node['id']}** {title(node)}")
        lines.extend(overview(node.get("children", []), depth + 1))
    return lines


def field(label, value):
    if isinstance(value, list):
        if label == "Watch for" and len(value) > 1:
            items = "\n".join(f"- {v}" for v in value)
            return f"**{label}:**\n\n{items}"
        joined = "; ".join(str(v).rstrip(".") for v in value)
        return f"**{label}:** {joined}."
    return f"**{label}:** {str(value).strip()}"


def detail(node, depth):
    out = []
    level = "#" * min(depth + 2, 6)
    prefix = "Part " if depth == 0 else ""
    out.append(f"{level} {prefix}{node['id']}. {title(node)}")
    out.append("")
    for key, label in LABELS:
        if node.get(key):
            if depth == 0 and key == "what":
                out.append(str(node[key]).strip())
            else:
                out.append(field(label, node[key]))
            out.append("")
    for child in node.get("children", []):
        out.extend(detail(child, depth + 1))
    return out


def main(src, dst):
    with open(src, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    meta = data["meta"]
    out = [f"# {meta['title']}", ""]
    out.append(f"*{meta['subtitle']}*")
    out.append("")
    for para in meta["intro"]:
        out.append(para.strip())
        out.append("")
    out.append("## The map at a glance")
    out.append("")
    out.extend(overview(data["tree"]))
    out.append("")
    out.append("## How much weight each kind carries")
    out.append("")
    out.append(meta["tiers_intro"].strip())
    out.append("")
    out.append("| Level | Categories | How the skill should use them |")
    out.append("|---|---|---|")
    for tier in data["tiers"]:
        out.append(f"| {tier['level']} | {tier['categories']} | {tier['use']} |")
    out.append("")
    if meta.get("tiers_outro"):
        out.append(meta["tiers_outro"].strip())
        out.append("")
    for part in data["tree"]:
        out.extend(detail(part, 0))
    out.append("## Tags that cut across the tree")
    out.append("")
    out.append(meta["facets_intro"].strip())
    out.append("")
    out.append("| Tag | Values |")
    out.append("|---|---|")
    for facet in data["facets"]:
        out.append(f"| {facet['tag']} | {facet['values']} |")
    out.append("")
    out.append("## How this map was built")
    out.append("")
    for para in meta["method"]:
        out.append(para.strip())
        out.append("")
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out).rstrip() + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
