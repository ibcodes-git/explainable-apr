"""
Global configuration for the project.

This file contains all configurable parameters used throughout the project. It is recommended to modify these parameters as needed to suit specific use case.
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

MODEL_ID = "Qwen/Qwen2.5-Coder-7B-Instruct"
MODEL_BACKEND = "mock"  # Options: "mock", "openai", "qwen"

TEMPERATURE = 0.2
MAX_NEW_TOKENS = 1024
TOP_P = 0.95


# Experiment Configuration

RANDOM_SEED = 42

SAVE_RESULTS = True

SAVE_LOGS = True

VERBOSE = True

def create_project_directories() -> None:
    """Create directories required by the project."""

    directories = [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        RESULTS_DIR,
        PATCH_DIR,
        EXPLANATION_DIR,
        METRICS_DIR,
        LOG_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
