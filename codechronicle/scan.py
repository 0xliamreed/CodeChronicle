from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List

from git import Repo, InvalidGitRepositoryError, NoSuchPathError

MAX_COMMITS_PER_REPO = 3000


@dataclass
class CommitInfo:
    repo: str
    date: datetime


def is_git_repo(path: Path) -> bool:
    return (path / ".git").exists()


def find_repos(roots: Iterable[Path]) -> List[Path]:
    found: List[Path] = []
    for root in roots:
        for p in root.rglob(".git"):
            repo_root = p.parent
            found.append(repo_root)
    return sorted(set(found))


def scan_repos(roots: Iterable[str]) -> List[CommitInfo]:
    paths = [Path(r).resolve() for r in roots]
    repos = find_repos(paths)
    commits: List[CommitInfo] = []
    for repo_path in repos:
        try:
            repo = Repo(repo_path)
        except (InvalidGitRepositoryError, NoSuchPathError):
            continue
        try:
            for c in repo.iter_commits(max_count=MAX_COMMITS_PER_REPO):
                commits.append(CommitInfo(repo=repo_path.name, date=datetime.fromtimestamp(c.committed_date)))
        except Exception:
            # Skip repos with odd histories
            continue
    return commits


def aggregate(commits: List[CommitInfo]) -> Dict[str, Dict[str, int]]:
    agg: Dict[str, Dict[str, int]] = {}
    for c in commits:
        day = c.date.strftime("%Y-%m-%d")
        agg.setdefault(c.repo, {})
        agg[c.repo][day] = agg[c.repo].get(day, 0) + 1
    return agg
