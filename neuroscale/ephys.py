from __future__ import annotations
from dataclasses import dataclass
import numpy as np
import pandas as pd

@dataclass(frozen=True)
class EphysConfig:
    channels: int = 8
    sampling_hz: int = 1000
    duration_s: int = 20

def simulate_ephys(rng: np.random.Generator, session_id: str, cfg: EphysConfig) -> pd.DataFrame:
    n = cfg.sampling_hz * cfg.duration_s
    t_ms = (np.arange(n) * (1000 / cfg.sampling_hz)).astype(int)

    rows = []
    for ch in range(cfg.channels):
        freq = rng.uniform(6, 18)
        signal = 50*np.sin(2*np.pi*freq*(np.arange(n)/cfg.sampling_hz)) + rng.normal(0, 15, size=n)
        rows.append(pd.DataFrame({
            "session_id": session_id,
            "timestamp_ms": t_ms,
            "channel": ch,
            "amplitude": np.round(signal, 3),
        }))
    return pd.concat(rows, ignore_index=True)
