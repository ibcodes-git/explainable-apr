"""
Global configuration for the project.

This file contains all configurable parameters used throughout the project. It is recommended to modify these parameters as needed to suit your specific use case.
"""

from pathlib import Path

#Project Directories

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

RESULTS_DIR = PROJECT_ROOT / "results"
PATCH_DIR = RESULTS_DIR / "patches"
EXPLANATION_DIR = RESULTS_DIR / "explanations"
METRICS_DIR = RESULTS_DIR / "metrics"
LOG_DIR = RESULTS_DIR / "logs"

PROMPT_DIR = PROJECT_ROOT / "src" / "explainable_apr" / "prompts"

# Model Configuration

MODEL_NAME = "qwen2.5-coder"

TEMPERATURE = 0.2

MAX_TOKENS = 1024

# Experiment Configuration

RANDOM_SEED = 42

SAVE_RESULTS = True

SAVE_LOGS = True

VERBOSE = True
