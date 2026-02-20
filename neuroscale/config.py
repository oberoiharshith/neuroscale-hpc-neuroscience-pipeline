from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Paths:
    repo_root: Path
    data_dir: Path
    raw_videos_dir: Path
    metadata_dir: Path
    outputs_dir: Path
    db_path: Path

def get_paths(repo_root: Path) -> Paths:
    data_dir = repo_root / "data"
    outputs_dir = repo_root / "outputs"
    outputs_dir.mkdir(parents=True, exist_ok=True)
    return Paths(
        repo_root=repo_root,
        data_dir=data_dir,
        raw_videos_dir=data_dir / "raw_videos",
        metadata_dir=data_dir / "metadata",
        outputs_dir=outputs_dir,
        db_path=outputs_dir / "neuroscale.duckdb",
    )
