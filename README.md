# CodeChronicle

A small solo project that tracks and visualizes personal coding activity across local git repositories. It scans directories, aggregates commits per day, and renders a simple HTML timeline.

This is intentionally lightweight: a CLI in Python, a tiny HTML page, and room to grow.

## Goals
- Index one or more folders for git repos
- Aggregate commit counts by day and repo
- Output `dist/index.html` with a simple timeline heatmap

## Quick Start
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m codechronicle.cli scan --roots ./ --out dist
open dist/index.html
```

## Status
Early scaffolding. Expect rough edges. Feedback welcome.
