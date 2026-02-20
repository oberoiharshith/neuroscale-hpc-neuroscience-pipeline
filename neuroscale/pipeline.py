from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

from .pose import PoseConfig, simulate_pose_keypoints
from .ephys import EphysConfig, simulate_ephys
from .db import NeuroDB

@dataclass(frozen=True)
class PipelineConfig:
    seed: int = 7
    pose: PoseConfig = PoseConfig()
    ephys: EphysConfig = EphysConfig()

def load_metadata(metadata_csv: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    sessions = pd.read_csv(metadata_csv)
    required = {"session_id","subject_id","session_date","video_path"}
    missing = required - set(sessions.columns)
    if missing:
        raise ValueError(f"metadata is missing columns: {sorted(missing)}")

    subjects = sessions[["subject_id","cohort","genotype"]].drop_duplicates().copy()
    subjects["cohort"] = subjects["cohort"].fillna("cohort_a")
    subjects["genotype"] = subjects["genotype"].fillna("WT")

    sessions_out = sessions[["session_id","subject_id","session_date","video_path","notes"]].copy()
    sessions_out["notes"] = sessions_out["notes"].fillna("")
    return subjects, sessions_out

def run_session(db: NeuroDB, session_id: str, cfg: PipelineConfig) -> None:
    session_seed = abs(hash((cfg.seed, session_id))) % (2**32 - 1)
    rng = np.random.default_rng(session_seed)
    db.append_pose(simulate_pose_keypoints(rng=rng, session_id=session_id, cfg=cfg.pose))
    db.append_ephys(simulate_ephys(rng=rng, session_id=session_id, cfg=cfg.ephys))

def run_pipeline(db_path: Path, metadata_csv: Path, only_index: int | None = None) -> None:
    db = NeuroDB(path=db_path)
    db.init_schema()

    subjects, sessions = load_metadata(metadata_csv)
    db.upsert_subjects(subjects)
    db.upsert_sessions(sessions)

    session_ids = sessions["session_id"].tolist()
    if only_index is not None:
        if only_index < 0 or only_index >= len(session_ids):
            raise ValueError(f"only_index {only_index} out of range (0..{len(session_ids)-1})")
        session_ids = [session_ids[only_index]]

    cfg = PipelineConfig()
    for sid in session_ids:
        run_session(db=db, session_id=sid, cfg=cfg)
