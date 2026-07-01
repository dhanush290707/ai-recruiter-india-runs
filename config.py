"""
=========================================================
Redrob AI Ranker - Configuration
=========================================================

Central configuration file for the entire project.

Author : Team Redrob
"""

from pathlib import Path

# =========================================================
# Project Directories
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

LOG_DIR = OUTPUT_DIR / "logs"
RANKING_DIR = OUTPUT_DIR / "rankings"
SUBMISSION_DIR = OUTPUT_DIR / "submission"

# =========================================================
# Input Files
# =========================================================

CANDIDATE_FILE = DATA_DIR / "candidates.jsonl"

SAMPLE_CANDIDATE_FILE = DATA_DIR / "sample_candidates.json"

SCHEMA_FILE = DATA_DIR / "candidate_schema.json"

JOB_DESCRIPTION_FILE = DATA_DIR / "job_description.docx"

# =========================================================
# Output Files
# =========================================================

SUBMISSION_CSV = SUBMISSION_DIR / "submission.csv"

SUBMISSION_XLSX = SUBMISSION_DIR / "submission.xlsx"

LOG_FILE = LOG_DIR / "redrob.log"

# =========================================================
# Embedding Model
# =========================================================

# Easily replaceable in future
EMBEDDING_MODEL = "BAAI/bge-base-en-v1.5"

# =========================================================
# Ranking
# =========================================================

TOP_K = 100

# =========================================================
# Semantic Similarity
# =========================================================

SEMANTIC_WEIGHT = 0.30

# =========================================================
# Structured Feature Score
# =========================================================

SKILL_WEIGHT = 0.20

EXPERIENCE_WEIGHT = 0.15

EDUCATION_WEIGHT = 0.10

# =========================================================
# Behavioral Signals
# =========================================================

BEHAVIOR_WEIGHT = 0.15

# =========================================================
# Rule Engine
# =========================================================

RULE_WEIGHT = 0.05

# =========================================================
# Profile Consistency
# =========================================================

CONSISTENCY_WEIGHT = 0.05

# =========================================================
# Miscellaneous
# =========================================================

RANDOM_SEED = 42

DEVICE = "cpu"

# =========================================================
# Create Required Directories
# =========================================================

LOG_DIR.mkdir(parents=True, exist_ok=True)

RANKING_DIR.mkdir(parents=True, exist_ok=True)

SUBMISSION_DIR.mkdir(parents=True, exist_ok=True)