from __future__ import annotations

import json
from argparse import ArgumentParser
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

from .scan import scan_repos, aggregate


def build_parser() -> ArgumentParser:
    p = ArgumentParser(prog="codechronicle")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("scan", help="Scan roots and generate timeline")
    s.add_argument("--roots", nargs="+", default=["."], help="Root folders to scan")
    s.add_argument("--out", default="dist", help="Output directory")
    s.add_argument("--json", dest="json_out", help="Optional JSON export path")
    return p


def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def render(agg: dict, out_dir: Path) -> None:
    env = Environment(
        loader=FileSystemLoader(str(Path(__file__).parent.parent / "templates")),
        autoescape=select_autoescape(["html", "xml"]),
    )
    tpl = env.get_template("index.html")
    html = tpl.render(data=agg)
    ensure_dir(out_dir)
    (out_dir / "index.html").write_text(html, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    p = build_parser()
    args = p.parse_args(argv)
    if args.cmd == "scan":
        commits = scan_repos(args.roots)
        agg = aggregate(commits)
        out_dir = Path(args.out)
        render(agg, out_dir)
        if args.json_out:
            Path(args.json_out).write_text(json.dumps(agg, indent=2), encoding="utf-8")
        print(f"Scanned {len(commits)} commits across {len(agg)} repos -> {out_dir}/index.html")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

