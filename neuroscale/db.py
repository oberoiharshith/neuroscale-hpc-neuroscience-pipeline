from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import duckdb
import pandas as pd

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS subjects (
  subject_id VARCHAR PRIMARY KEY,
  cohort VARCHAR,
  genotype VARCHAR
);

CREATE TABLE IF NOT EXISTS sessions (
  session_id VARCHAR PRIMARY KEY,
  subject_id VARCHAR,
  session_date DATE,
  video_path VARCHAR,
  notes VARCHAR,
  FOREIGN KEY(subject_id) REFERENCES subjects(subject_id)
);

CREATE TABLE IF NOT EXISTS pose_keypoints (
  session_id VARCHAR,
  frame INTEGER,
  timestamp_ms INTEGER,
  bodypart VARCHAR,
  x DOUBLE,
  y DOUBLE,
  likelihood DOUBLE
);

CREATE TABLE IF NOT EXISTS neural_signals (
  session_id VARCHAR,
  timestamp_ms INTEGER,
  channel INTEGER,
  amplitude DOUBLE
);
"""

@dataclass(frozen=True)
class NeuroDB:
    path: Path

    def connect(self) -> duckdb.DuckDBPyConnection:
        return duckdb.connect(str(self.path))

    def init_schema(self) -> None:
        with self.connect() as con:
            con.execute(SCHEMA_SQL)

    def upsert_subjects(self, subjects: pd.DataFrame) -> None:
        with self.connect() as con:
            con.register("subjects_df", subjects)
            con.execute("""
            INSERT OR REPLACE INTO subjects
            SELECT subject_id, cohort, genotype
            FROM subjects_df
            """)

    def upsert_sessions(self, sessions: pd.DataFrame) -> None:
        with self.connect() as con:
            con.register("sessions_df", sessions)
            con.execute("""
            INSERT OR REPLACE INTO sessions
            SELECT session_id, subject_id, session_date::DATE, video_path, notes
            FROM sessions_df
            """)

    def append_pose(self, pose: pd.DataFrame) -> None:
        with self.connect() as con:
            con.register("pose_df", pose)
            con.execute("""
            INSERT INTO pose_keypoints
            SELECT session_id, frame, timestamp_ms, bodypart, x, y, likelihood
            FROM pose_df
            """)

    def append_ephys(self, ephys: pd.DataFrame) -> None:
        with self.connect() as con:
            con.register("ephys_df", ephys)
            con.execute("""
            INSERT INTO neural_signals
            SELECT session_id, timestamp_ms, channel, amplitude
            FROM ephys_df
            """)
