from codechronicle.scan import aggregate, CommitInfo
from datetime import datetime


def test_aggregate_counts_per_day():
    commits = [
        CommitInfo(repo="a", date=datetime(2025, 1, 1, 10, 0, 1)),
        CommitInfo(repo="a", date=datetime(2025, 1, 1, 11, 0, 2)),
        CommitInfo(repo="a", date=datetime(2025, 1, 2, 9, 0, 3)),
        CommitInfo(repo="b", date=datetime(2025, 1, 1, 8, 0, 4)),
    ]
    agg = aggregate(commits)
    assert agg["a"]["2025-01-01"] == 2
    assert agg["a"]["2025-01-02"] == 1
    assert agg["b"]["2025-01-01"] == 1

