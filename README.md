# NeuroScale — HPC-Ready Multimodal Neuroscience Data Platform

NeuroScale is a personal, end-to-end computational neuroscience data platform that mirrors a real lab workflow.  
It parallelizes behavioral video analysis, ingests simulated electrophysiology data, and automatically loads both into a relational analytics database for cross-modal querying.

Designed to support high-throughput behavioral neuroscience experiments and cohort-level analysis on shared compute infrastructure.

The system is designed to run locally while following the same execution pattern used on HPC clusters (Slurm job arrays).

---

## What this demonstrates

- HPC migration pattern for video-based pose estimation pipelines  
- Modular, installable Python research package with reproducible execution  
- Relational database for multimodal neuroscience data  
- Automated ingestion from raw experiment → analytics-ready tables  
- Session-level parallelization for high-throughput processing  

---

## Architecture

**Raw behavioral videos → Batch processing → Pose & neural signal extraction → SQL database → Cross-modal queries**

Each session is independently executable and can be scheduled across compute nodes using a job-array pattern.

---

## Tech stack

- Python  
- DuckDB  
- Pandas / NumPy  
- Linux-style batch execution  
- Slurm job-array pattern  

---

## Install and run (local)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
````

Run full ingestion:

```bash
neuroscale
```

Output database:

```
outputs/neuroscale.duckdb
```

---

## Run a single session (HPC / job-array pattern)

```bash
neuroscale --only-index 0
```

This mirrors how individual sessions are distributed across a cluster using Slurm arrays.

---

## Example validation queries

```bash
duckdb outputs/neuroscale.duckdb -c "SELECT COUNT(*) FROM pose_keypoints;"
duckdb outputs/neuroscale.duckdb -c "SELECT COUNT(*) FROM neural_signals;"
python scripts/example_queries.py
```

---

## Demo: Multimodal behavioral ↔ neural alignment

The platform enables time-aligned querying between pose dynamics and neural activity at session-level resolution.

Example: pose centroid trajectory aligned with mean neural amplitude at 1-second resolution.

![Cross-modal alignment](docs/images/cross_modal_alignment.png)

---

## Pipeline output validation

Row counts after full ingestion confirm successful high-throughput processing.

![Pipeline row counts](docs/images/pipeline_row_counts.png)

---

## HPC execution pattern (Slurm-style)

Each session runs independently and can be scheduled in parallel across compute nodes.

![Job array execution](docs/images/job_array_execution.png)

---

## Slurm execution (cluster)

A portable job-array script is included:

```
slurm/run_neuroscale_array.sh
```

Each array task processes exactly one session, enabling scalable batch execution on HPC systems such as Rutgers Amarel.

---

## Data model

* **subjects** → cohort, genotype
* **sessions** → experiment metadata
* **pose_keypoints** → behavioral trajectories
* **neural_signals** → electrophysiology time series

This schema enables cross-experiment and cohort-level analysis.

---

## Reproducibility

* Deterministic session-level processing
* Installable package
* Version-controlled workflow
* One-command ingestion

---

## Research value

This platform converts unstructured experimental outputs into a queryable, analytics-ready dataset and enables integrated behavioral–neural analysis without manual data handling.

---

## Project type

Personal project — designed to reflect real lab infrastructure for high-throughput neuroscience workflows.

```
