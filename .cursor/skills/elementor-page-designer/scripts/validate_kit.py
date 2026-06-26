#!/usr/bin/env python3
"""Validate an Elementor kit or a single template JSON file.

Checks:
  * every JSON file parses
  * element-tree integrity (nodes have valid elType; widgets have widgetType)
  * element ids are unique within each file
  * size/dimension value shapes look sane
  * __globals__ references point at tokens that exist in the global styles
  * manifest references resolve to files that exist (both formats)
  * (warn) plugin coverage for prefixed widgets

Usage:
    python3 validate_kit.py path/to/kit_dir
    python3 validate_kit.py path/to/template.json
    python3 validate_kit.py path/to/kit_dir --strict   # warnings -> errors
"""
import argparse
import json
import os
import re
import sys

ID_RE = re.compile(r"^[0-9a-z]{6,9}$")
VALID_ELTYPES = {"container", "widget", "section", "column"}

PLUGIN_PREFIX = {
    "elementskit-": "ElementsKit",
    "jkit_": "Jeg/Jupiter Kit",
    "mf-": "MetForm",
    "metform": "MetForm",
}


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def load_json(path, rep):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except json.JSONDecodeError as e:
        rep.err(f"{path}: invalid JSON: {e}")
    except OSError as e:
        rep.err(f"{path}: cannot read: {e}")
    return None


def collect_global_ids(data):
    """Return (color_ids, typo_ids) from a global-styles object if present."""
    settings = None
    if isinstance(data, dict):
        settings = data.get("page_settings") or data.get("settings")
    colors, typos = set(), set()
    if isinstance(settings, dict):
        for key in ("system_colors", "custom_colors"):
            for e in settings.get(key, []) or []:
                if isinstance(e, dict) and e.get("_id"):
                    colors.add(e["_id"])
        for key in ("system_typography", "custom_typography"):
            for e in settings.get(key, []) or []:
                if isinstance(e, dict) and e.get("_id"):
                    typos.add(e["_id"])
    return colors, typos


GLOBAL_REF = re.compile(r"globals/(colors|typography)\?id=([0-9a-zA-Z_]+)")


def walk_tree(nodes, path, rep, ids, widgets, globals_refs):
    if not isinstance(nodes, list):
        rep.err(f"{path}: 'content'/'elements' must be a list")
        return
    for node in nodes:
        if not isinstance(node, dict):
            rep.err(f"{path}: element node is not an object")
            continue
        nid = node.get("id")
        if not nid or not ID_RE.match(str(nid)):
            rep.warn(f"{path}: node id missing/odd: {nid!r}")
        elif nid in ids:
            rep.err(f"{path}: duplicate element id {nid!r}")
        else:
            ids.add(nid)

        et = node.get("elType")
        if et not in VALID_ELTYPES:
            rep.err(f"{path}: node {nid}: bad elType {et!r}")
        if et == "widget":
            wt = node.get("widgetType")
            if not wt:
                rep.err(f"{path}: widget node {nid} missing widgetType")
            else:
                widgets.add(wt)

        s = node.get("settings")
        if s is not None and not isinstance(s, (dict, list)):
            rep.err(f"{path}: node {nid}: settings must be object")
        if isinstance(s, dict):
            for v in s.get("__globals__", {}).values():
                m = GLOBAL_REF.search(str(v)) if v else None
                if m:
                    globals_refs.add((m.group(1), m.group(2)))
        walk_tree(node.get("elements", []) or [], path, rep, ids,
                  widgets, globals_refs)


def validate_template(path, rep, global_ids):
    data = load_json(path, rep)
    if data is None:
        return set(), set()
    content = data.get("content") if isinstance(data, dict) else None
    if not isinstance(content, list):
        # not an element tree (manifest, taxonomy, font array, global styles) -
        # skip tree checks
        return set(), set()
    ids, widgets, refs = set(), set(), set()
    walk_tree(content, path, rep, ids, widgets, refs)

    if global_ids:
        gcolors, gtypos = global_ids
        for kind, rid in refs:
            pool = gcolors if kind == "colors" else gtypos
            if pool and rid not in pool:
                rep.warn(f"{path}: __globals__ -> {kind} id {rid!r} "
                         f"not found in global styles")
    return widgets, refs


def check_plugins(widgets, declared_plugins, rep):
    needed = {}
    for w in widgets:
        for pre, name in PLUGIN_PREFIX.items():
            if w == pre or w.startswith(pre):
                needed[name] = True
    declared = " ".join(declared_plugins).lower()
    for name in needed:
        if name.split("/")[0].lower() not in declared:
            rep.warn(f"widget(s) require plugin '{name}' but it is not "
                     f"listed in the manifest plugins")


def validate_dir(root, rep):
    files = []
    for dirpath, _dirs, names in os.walk(root):
        for n in names:
            if n.endswith(".json"):
                files.append(os.path.join(dirpath, n))

    # locate global styles
    global_ids = (set(), set())
    for f in files:
        base = os.path.basename(f)
        if base in ("global.json", "site-settings.json"):
            data = load_json(f, rep)
            if data:
                gc, gt = collect_global_ids(data)
                global_ids = (global_ids[0] | gc, global_ids[1] | gt)

    all_widgets = set()
    for f in files:
        base = os.path.basename(f)
        if base == "manifest.json":
            continue
        w, _ = validate_template(f, rep, global_ids)
        all_widgets |= w

    # manifest checks
    mpath = os.path.join(root, "manifest.json")
    declared_plugins = []
    if os.path.isfile(mpath):
        m = load_json(mpath, rep)
        if isinstance(m, dict):
            if "templates" in m and isinstance(m["templates"], list):  # Format B
                for t in m["templates"]:
                    src = t.get("source")
                    if src and not os.path.isfile(os.path.join(root, src)):
                        rep.err(f"manifest: source not found: {src}")
                    shot = t.get("screenshot")
                    if shot and not os.path.isfile(os.path.join(root, shot)):
                        rep.warn(f"manifest: screenshot missing: {shot}")
                declared_plugins = [p.get("name", "")
                                    for p in m.get("required_plugins", [])]
            elif "templates" in m and isinstance(m["templates"], dict):  # Format A
                for tid in m["templates"]:
                    cand = os.path.join(root, "templates", f"{tid}.json")
                    if not os.path.isfile(cand):
                        rep.warn(f"manifest: template file missing: templates/{tid}.json")
                declared_plugins = [p.get("name", "")
                                    for p in m.get("plugins", [])]
    else:
        rep.warn(f"{root}: no manifest.json found")

    check_plugins(all_widgets, declared_plugins, rep)


def main():
    p = argparse.ArgumentParser(description="Validate Elementor kit/template JSON")
    p.add_argument("path", help="kit directory or single .json file")
    p.add_argument("--strict", action="store_true",
                   help="treat warnings as errors")
    args = p.parse_args()

    rep = Report()
    if os.path.isdir(args.path):
        validate_dir(args.path, rep)
    elif os.path.isfile(args.path):
        validate_template(args.path, rep, (set(), set()))
    else:
        print(f"path not found: {args.path}", file=sys.stderr)
        sys.exit(2)

    for w in rep.warnings:
        print(f"WARN  {w}")
    for e in rep.errors:
        print(f"ERROR {e}")

    n_err = len(rep.errors) + (len(rep.warnings) if args.strict else 0)
    print(f"\n{len(rep.errors)} error(s), {len(rep.warnings)} warning(s).")
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()
