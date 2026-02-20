from __future__ import annotations
import argparse
from pathlib import Path
from .config import get_paths
from .pipeline import run_pipeline

def main() -> None:
    p = argparse.ArgumentParser(prog="neuroscale")
    p.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--metadata", type=str, default="data/metadata/sessions.csv")
    p.add_argument("--only-index", type=int, default=None, help="Process a single session index (mirrors SLURM_ARRAY_TASK_ID).")
    args = p.parse_args()

    paths = get_paths(args.repo_root)
    metadata_csv = (paths.repo_root / args.metadata).resolve()
    run_pipeline(db_path=paths.db_path, metadata_csv=metadata_csv, only_index=args.only_index)

    print(f"Done. DuckDB written to: {paths.db_path}")

if __name__ == "__main__":
    main()
