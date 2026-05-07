"""Generate Markdown documentation per file for OnlyJobs.

This script scans backend (Python) and frontend (Angular/TypeScript) sources and
writes one Markdown file per source file under `project-docs/`.

Design goals:
- No guessing: output is derived from filenames and code structure.
- Lightweight parsing:
  - Python via `ast` (classes/functions/docstrings).
  - TypeScript via regex heuristics (exports, Angular decorators, members).

Usage:
  python tools/generate_project_docs.py

Optional:
  python tools/generate_project_docs.py --out project-docs --clean
"""

from __future__ import annotations

import argparse
import ast
import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Tuple


REPO_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class DocPage:
    title: str
    source_relpath: str
    sections: List[Tuple[str, str]]  # (heading, body markdown)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def _rel(path: Path) -> str:
    return path.resolve().relative_to(REPO_ROOT).as_posix()


def _is_ignored_path(path: Path) -> bool:
    rel = _rel(path)
    parts = rel.split("/")

    # Common heavy/generated dirs
    ignored_dirs = {
        ".git",
        "node_modules",
        "dist",
        ".angular",
        "__pycache__",
        ".venv",
        "venv",
        "backend/venv",
        "backend/ven",
        "backend/uploads",
    }

    for i in range(1, len(parts) + 1):
        prefix = "/".join(parts[:i])
        if prefix in ignored_dirs:
            return True

    # Extra safety: ignore any nested virtualenv or site-packages
    if any(p.lower() in {"venv", ".venv", "env", "envs"} for p in parts):
        return True
    if "site-packages" in (p.lower() for p in parts):
        return True

    return False


# ---------------------- Python parsing ----------------------

def _python_signature(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    args = []
    for a in fn.args.posonlyargs:
        args.append(a.arg)
    if fn.args.posonlyargs:
        args.append("/")
    for a in fn.args.args:
        args.append(a.arg)
    if fn.args.vararg:
        args.append("*" + fn.args.vararg.arg)
    for a in fn.args.kwonlyargs:
        args.append(a.arg)
    if fn.args.kwarg:
        args.append("**" + fn.args.kwarg.arg)
    return f"({', '.join(args)})"


def _extract_python_api(source: str) -> Tuple[List[str], List[str], List[Tuple[str, List[str]]]]:
    """Return (imports, module_functions, classes_with_methods)."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ([], [], [])

    imports: List[str] = []
    functions: List[str] = []
    classes: List[Tuple[str, List[str]]] = []

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            else:
                module = node.module or ""
                names = ", ".join(a.name for a in node.names)
                imports.append(f"from {module} import {names}".strip())

        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.append(f"{node.name}{_python_signature(node)}")

        if isinstance(node, ast.ClassDef):
            methods: List[str] = []
            for cnode in node.body:
                if isinstance(cnode, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    methods.append(f"{cnode.name}{_python_signature(cnode)}")
            classes.append((node.name, methods))

    return (imports, functions, classes)


def document_python_file(path: Path) -> DocPage:
    rel = _rel(path)
    text = _read_text(path)

    imports, functions, classes = _extract_python_api(text)

    sections: List[Tuple[str, str]] = []

    sections.append(("Source", f"- Path: `{rel}`"))

    if imports:
        body = "\n".join(f"- `{imp}`" for imp in imports)
        sections.append(("Imports", body))

    if functions:
        body = "\n".join(f"- `{fn}`" for fn in functions)
        sections.append(("Module Functions", body))

    if classes:
        parts: List[str] = []
        for cls_name, methods in classes:
            parts.append(f"- `{cls_name}`")
            if methods:
                parts.extend([f"  - `{m}`" for m in methods])
        sections.append(("Classes", "\n".join(parts)))

    if not imports and not functions and not classes:
        sections.append(("Notes", "No parseable top-level API (or syntax error)."))

    title = f"Python: {path.name}"
    return DocPage(title=title, source_relpath=rel, sections=sections)


# ---------------------- TypeScript parsing ----------------------

_COMPONENT_RE = re.compile(r"@Component\((?P<body>[\s\S]*?)\)\s*export\s+class\s+(?P<name>[A-Za-z0-9_]+)", re.MULTILINE)
_INJECTABLE_RE = re.compile(r"@Injectable\((?P<body>[\s\S]*?)\)\s*export\s+class\s+(?P<name>[A-Za-z0-9_]+)", re.MULTILINE)
_EXPORT_CLASS_RE = re.compile(r"export\s+class\s+([A-Za-z0-9_]+)")
_EXPORT_INTERFACE_RE = re.compile(r"export\s+interface\s+([A-Za-z0-9_]+)")
_EXPORT_TYPE_RE = re.compile(r"export\s+type\s+([A-Za-z0-9_]+)")

_METHOD_RE = re.compile(
    r"\n\s*(public|private|protected)?\s*([A-Za-z0-9_]+)\s*\(([^\)]*)\)\s*:?\s*([^\{;\n]+)?\s*\{",
    re.MULTILINE,
)


def _extract_ts_component_meta(component_body: str) -> List[str]:
    keys = ["selector", "standalone", "templateUrl", "styleUrls", "imports", "providers"]
    lines: List[str] = []
    for key in keys:
        m = re.search(rf"\b{re.escape(key)}\s*:\s*([^,\n]+)", component_body)
        if m:
            value = m.group(1).strip()
            lines.append(f"- `{key}`: `{value}`")
    return lines


def _extract_ts_exports(text: str) -> Tuple[List[str], List[str], List[str]]:
    return (
        sorted(set(_EXPORT_CLASS_RE.findall(text))),
        sorted(set(_EXPORT_INTERFACE_RE.findall(text))),
        sorted(set(_EXPORT_TYPE_RE.findall(text))),
    )


def _extract_ts_methods(text: str) -> List[str]:
    methods: List[str] = []
    for m in _METHOD_RE.finditer(text):
        name = m.group(2)
        args = " ".join(m.group(3).split())
        ret = (m.group(4) or "").strip()
        sig = f"{name}({args})"
        if ret:
            sig += f": {ret}"
        methods.append(sig)
    # Drop constructor noise duplicates
    methods = [x for x in methods if x and x != "constructor()"]
    return sorted(set(methods))


def document_typescript_file(path: Path) -> DocPage:
    rel = _rel(path)
    text = _read_text(path)

    sections: List[Tuple[str, str]] = []
    sections.append(("Source", f"- Path: `{rel}`"))

    cm = _COMPONENT_RE.search(text)
    if cm:
        comp_name = cm.group("name")
        meta_lines = _extract_ts_component_meta(cm.group("body"))
        sections.append(("Angular Component", f"- `class`: `{comp_name}`\n" + ("\n".join(meta_lines) if meta_lines else "- (metadata not detected)")))
        methods = _extract_ts_methods(text)
        if methods:
            sections.append(("Methods", "\n".join(f"- `{s}`" for s in methods)))
        title = f"Component: {comp_name}"
        return DocPage(title=title, source_relpath=rel, sections=sections)

    im = _INJECTABLE_RE.search(text)
    if im:
        svc_name = im.group("name")
        meta_lines = _extract_ts_component_meta(im.group("body"))
        sections.append(("Angular Service", f"- `class`: `{svc_name}`\n" + ("\n".join(meta_lines) if meta_lines else "- (metadata not detected)")))
        methods = _extract_ts_methods(text)
        if methods:
            sections.append(("Methods", "\n".join(f"- `{s}`" for s in methods)))
        title = f"Service: {svc_name}"
        return DocPage(title=title, source_relpath=rel, sections=sections)

    classes, interfaces, types = _extract_ts_exports(text)
    if interfaces:
        sections.append(("Exported Interfaces", "\n".join(f"- `{n}`" for n in interfaces)))
    if types:
        sections.append(("Exported Types", "\n".join(f"- `{n}`" for n in types)))
    if classes:
        sections.append(("Exported Classes", "\n".join(f"- `{n}`" for n in classes)))

    methods = _extract_ts_methods(text)
    if methods:
        sections.append(("Methods", "\n".join(f"- `{s}`" for s in methods)))

    if len(sections) == 1:
        sections.append(("Notes", "No recognizable exports/decorators found."))

    title = f"TypeScript: {path.name}"
    return DocPage(title=title, source_relpath=rel, sections=sections)


def document_text_asset(path: Path, kind: str) -> DocPage:
    rel = _rel(path)
    text = _read_text(path)
    line_count = text.count("\n") + (1 if text else 0)
    size_bytes = path.stat().st_size if path.exists() else 0

    sections: List[Tuple[str, str]] = []
    sections.append(("Source", f"- Path: `{rel}`\n- Size: `{size_bytes}` bytes\n- Lines: `{line_count}`"))

    if kind == "SQL":
        creates = len(re.findall(r"\bCREATE\s+TABLE\b", text, flags=re.IGNORECASE))
        inserts = len(re.findall(r"\bINSERT\s+INTO\b", text, flags=re.IGNORECASE))
        sections.append(("Quick Stats", f"- `CREATE TABLE`: `{creates}`\n- `INSERT INTO`: `{inserts}`"))

    title = f"{kind}: {path.name}"
    return DocPage(title=title, source_relpath=rel, sections=sections)


# ---------------------- Index + rendering ----------------------

def render_page(page: DocPage) -> str:
    out: List[str] = []
    out.append(f"# {page.title}\n")
    out.append(f"Generated from `{page.source_relpath}`.\n")
    for heading, body in page.sections:
        out.append(f"## {heading}\n")
        out.append(body.rstrip() + "\n")
    return "\n".join(out).rstrip() + "\n"


def _to_doc_path(out_dir: Path, source_relpath: str) -> Path:
    # Replace separators and file extensions to keep a stable mapping.
    stem = source_relpath.replace("/", "__")
    return out_dir / (stem + ".md")


def _iter_source_files() -> Iterable[Path]:
    # Backend python
    for p in (REPO_ROOT / "backend").rglob("*.py"):
        if _is_ignored_path(p):
            continue
        yield p

    # Backend SQL assets
    for p in (REPO_ROOT / "backend").rglob("*.sql"):
        if _is_ignored_path(p):
            continue
        yield p

    # Frontend typescript
    for p in (REPO_ROOT / "frontend" / "src").rglob("*.ts"):
        if _is_ignored_path(p):
            continue
        yield p

    # Frontend component templates/styles
    for ext in ("*.html", "*.css"):
        for p in (REPO_ROOT / "frontend" / "src").rglob(ext):
            if _is_ignored_path(p):
                continue
            yield p


def _collect_roles_from_docs() -> List[str]:
    roles = []
    for readme in [REPO_ROOT / "README.md", REPO_ROOT / "readmeWindows.md", REPO_ROOT / "frontend" / "README.md"]:
        if not readme.exists():
            continue
        text = _read_text(readme)
        for role in ["Admin", "Client", "Freelancer"]:
            if re.search(rf"\b{role}\b", text, re.IGNORECASE):
                roles.append(role)
    return sorted(set(roles))


def write_index(out_dir: Path, pages: List[Tuple[Path, DocPage]]) -> None:
    index_lines: List[str] = ["# Project Docs Index\n", "Auto-generated documentation pages.\n"]

    # Group by area
    def group_key(src: str) -> str:
        if src.startswith("backend/"):
            return "Backend"
        if src.startswith("frontend/"):
            return "Frontend"
        return "Other"

    groups: dict[str, List[Tuple[Path, DocPage]]] = {}
    for doc_path, page in pages:
        groups.setdefault(group_key(page.source_relpath), []).append((doc_path, page))

    for group_name in ["Backend", "Frontend", "Other"]:
        if group_name not in groups:
            continue
        index_lines.append(f"## {group_name}\n")
        for doc_path, page in sorted(groups[group_name], key=lambda x: x[1].source_relpath):
            rel_doc = doc_path.relative_to(out_dir).as_posix()
            index_lines.append(f"- [{page.title}]({rel_doc})")
        index_lines.append("")

    # Actors / Roles page
    roles = _collect_roles_from_docs()
    actors_path = out_dir / "actors.md"
    actor_lines = ["# Actors / Roles\n", "Roles detected from project docs/README files.\n"]
    if roles:
        actor_lines.append("## Roles\n")
        actor_lines.extend([f"- `{r}`" for r in roles])
    else:
        actor_lines.append("No roles detected in README files.")
    _write_text(actors_path, "\n".join(actor_lines).rstrip() + "\n")

    index_lines.append("## Actors\n")
    index_lines.append(f"- [Actors / Roles](actors.md)\n")

    _write_text(out_dir / "INDEX.md", "\n".join(index_lines).rstrip() + "\n")


def write_single_doc(out_path: Path, pages: List[DocPage]) -> None:
    """Write one big Markdown file summarizing all discovered elements.

    This is meant to satisfy the "single md file" documentation request.
    """

    def group_key(src: str) -> str:
        if src.startswith("backend/"):
            return "Backend"
        if src.startswith("frontend/"):
            return "Frontend"
        return "Other"

    groups: dict[str, List[DocPage]] = {}
    for page in pages:
        groups.setdefault(group_key(page.source_relpath), []).append(page)

    lines: List[str] = []
    lines.append("# OnlyJobs — Project Details\n")
    lines.append(
        "This file is auto-generated from the source code. "
        "It lists every detected backend/frontend element (modules, components, services, models, routes, schemas, assets).\n"
    )
    lines.append("Generated by `tools/generate_project_docs.py`.\n")

    # Actors
    roles = _collect_roles_from_docs()
    lines.append("## Actors / Roles\n")
    if roles:
        for r in roles:
            lines.append(f"- `{r}`")
    else:
        lines.append("- (No roles detected in README files)")
    lines.append("")

    # Inventory
    lines.append("## Inventory\n")
    for group_name in ["Backend", "Frontend", "Other"]:
        items = groups.get(group_name, [])
        lines.append(f"- `{group_name}`: `{len(items)}` documented files")
    lines.append("")

    # Detailed per-file list
    for group_name in ["Backend", "Frontend", "Other"]:
        items = sorted(groups.get(group_name, []), key=lambda p: p.source_relpath)
        if not items:
            continue
        lines.append(f"## {group_name}\n")
        for page in items:
            src = page.source_relpath
            # Link to source file in repo
            lines.append(f"### [{page.title}]({src})\n")
            lines.append(f"- Source: `{src}`")
            for heading, body in page.sections:
                if heading == "Source":
                    continue
                # Keep it compact: convert multi-line bullets into an indented block.
                compact = body.strip()
                if compact:
                    lines.append(f"- {heading}:")
                    for bline in compact.splitlines():
                        lines.append(f"  {bline}")
            lines.append("")

    _write_text(out_path, "\n".join(lines).rstrip() + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="project-docs", help="Output folder (relative to repo root).")
    parser.add_argument("--clean", action="store_true", help="Delete output folder before generating.")
    parser.add_argument(
        "--single-only",
        action="store_true",
        help="Generate only PROJECT_DETAILS.md (skip writing project-docs/ per-file pages).",
    )
    args = parser.parse_args()

    out_dir = (REPO_ROOT / args.out).resolve()
    if not args.single_only:
        if args.clean and out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

    pages_for_single: List[DocPage] = []
    pages_for_index: List[Tuple[Path, DocPage]] = []

    for src in _iter_source_files():
        rel = _rel(src)
        try:
            if src.suffix == ".py":
                page = document_python_file(src)
            elif src.suffix == ".ts":
                page = document_typescript_file(src)
            elif src.suffix == ".sql":
                page = document_text_asset(src, kind="SQL")
            elif src.suffix == ".html":
                page = document_text_asset(src, kind="HTML")
            elif src.suffix == ".css":
                page = document_text_asset(src, kind="CSS")
            else:
                page = document_text_asset(src, kind=src.suffix.lstrip(".").upper() or "FILE")
        except Exception as e:  # keep generation resilient
            page = DocPage(
                title=f"Unparsed: {src.name}",
                source_relpath=rel,
                sections=[("Source", f"- Path: `{rel}`"), ("Error", f"Failed to parse: `{type(e).__name__}: {e}`")],
            )

        doc_path = _to_doc_path(out_dir, rel)
        pages_for_single.append(page)
        if not args.single_only:
            _write_text(doc_path, render_page(page))
            pages_for_index.append((doc_path, page))

    if not args.single_only:
        write_index(out_dir, pages_for_index)

    write_single_doc(REPO_ROOT / "PROJECT_DETAILS.md", pages_for_single)

    if args.single_only:
        print(f"Generated {len(pages_for_single)} entries into {REPO_ROOT / 'PROJECT_DETAILS.md'}")
    else:
        print(f"Generated {len(pages_for_index)} pages in {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())