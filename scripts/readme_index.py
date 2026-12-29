#!/usr/bin/env python3
"""Controlla e aggiorna l'indice delle ricerche nel README.

Uso:
  python3 scripts/readme_index.py --check   # esce con 1 se l'indice è fuori allineamento
  python3 scripts/readme_index.py --fix     # aggiunge le righe mancanti
"""
import argparse
import re
import sys
from pathlib import Path

FILE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.+)\.md$")
LINK_RE = re.compile(r"\]\((ricerche/[^)\s]+\.md)\)")
DEFAULT_STATE = "Da rivedere"


def research_files(root):
    return sorted(p.name for p in (Path(root) / "ricerche").glob("*.md") if FILE_RE.match(p.name))


def listed_files(readme_text):
    return set(LINK_RE.findall(readme_text))


def check(root):
    root = Path(root)
    text = (root / "README.md").read_text(encoding="utf-8")
    listed = listed_files(text)
    present = {f"ricerche/{n}" for n in research_files(root)}
    problems = [f"Manca nell'indice del README: {p}" for p in sorted(present - listed)]
    problems += [f"Link del README a file inesistente: {p}" for p in sorted(listed - present)]
    return problems


def title_of(path, slug):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            m = re.match(r"title:\s*(.+)$", line)
            if m:
                return m.group(1).strip().strip("\"'")
    for line in lines:
        m = re.match(r"#\s+(.+)$", line)
        if m:
            return m.group(1).strip()
    return slug.replace("-", " ")


def fix(root):
    """Aggiunge le righe mancanti. Ritorna True se il README è cambiato."""
    root = Path(root)
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    lines = text.split("\n")
    rows = [i for i, l in enumerate(lines) if l.startswith("|")]
    if len(rows) < 2:
        raise ValueError("Tabella dell'indice non trovata nel README")
    last = rows[-1]
    listed = listed_files(text)
    new = []
    for name in research_files(root):
        if f"ricerche/{name}" in listed:
            continue
        date, slug = FILE_RE.match(name).groups()
        title = title_of(root / "ricerche" / name, slug).replace("|", "\\|")
        new.append(f"| {date} | {title} | [file](ricerche/{name}) | {DEFAULT_STATE} |")
    if not new:
        return False
    lines[last + 1:last + 1] = new
    readme.write_text("\n".join(lines), encoding="utf-8")
    return True


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--fix", action="store_true")
    ap.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    if args.fix:
        print("README aggiornato" if fix(args.root) else "Nessuna modifica")
        return 0
    problems = check(args.root)
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
