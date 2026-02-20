#!/bin/bash
#SBATCH --job-name=neuroscale
#SBATCH --output=outputs/slurm_%A_%a.out
#SBATCH --error=outputs/slurm_%A_%a.err
#SBATCH --time=00:20:00
#SBATCH --cpus-per-task=2
#SBATCH --mem=2G
#SBATCH --array=0-11

set -euo pipefail

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

neuroscale --only-index "${SLURM_ARRAY_TASK_ID}"
