from __future__ import annotations
from dataclasses import dataclass
import numpy as np
import pandas as pd

@dataclass(frozen=True)
class PoseConfig:
    bodyparts: tuple[str, ...] = ("nose", "left_ear", "right_ear", "tail_base")
    frames_per_video: int = 600
    fps: int = 30

def simulate_pose_keypoints(rng: np.random.Generator, session_id: str, cfg: PoseConfig) -> pd.DataFrame:
    frames = np.arange(cfg.frames_per_video, dtype=int)
    t_ms = (frames * (1000 / cfg.fps)).astype(int)

    base_x = np.cumsum(rng.normal(0, 1.1, size=cfg.frames_per_video)) + rng.uniform(200, 800)
    base_y = np.cumsum(rng.normal(0, 1.1, size=cfg.frames_per_video)) + rng.uniform(200, 800)

    rows = []
    for bp in cfg.bodyparts:
        dx, dy = rng.normal(0, 8), rng.normal(0, 8)
        x = base_x + dx + rng.normal(0, 2.0, size=cfg.frames_per_video)
        y = base_y + dy + rng.normal(0, 2.0, size=cfg.frames_per_video)
        likelihood = np.clip(rng.normal(0.92, 0.05, size=cfg.frames_per_video), 0.2, 0.999)
        rows.append(pd.DataFrame({
            "session_id": session_id,
            "frame": frames,
            "timestamp_ms": t_ms,
            "bodypart": bp,
            "x": np.round(x, 2),
            "y": np.round(y, 2),
            "likelihood": np.round(likelihood, 3),
        }))
    return pd.concat(rows, ignore_index=True)
