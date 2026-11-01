# Explainable Automated Program Repair
**Master's Thesis — LUT University**

**Author:** Ishwor Basyal  
**Supervisors:** Assistant Professor Prabhat Kumar, Associate Professor Dominik Siemon  
**Research Topic:** Generating Human-Understandable Repair Rationales for LLM-based Program Repair

## Overview
This repository contains the complete implementation, experimental pipeline, and data analysis scripts for my Master's thesis. 

The study investigates three different explanation-generation strategies for LLM-based Automated Program Repair (APR):
1. **Structured Rationales** (Bug, Fix, Why It Works, Behavioral Impact)
2. **Free-form Explanations** (Unconstrained narrative)
3. **Stepwise / CoT Explanations** (Chain-of-Thought reasoning)

The research is divided into two phases:
* **Phase 1 (Automated):** Generating repairs and explanations for 40 QuixBugs defects using `Qwen/Qwen2.5-Coder-7B-Instruct`, and evaluating them using two lexical grounding metrics (`patch_reference_score` and `code_token_overlap`).
* **Phase 2 (Human Evaluation):** A Latin-square Webropol survey conducted with 18 developers to measure understandability, usefulness, perceived faithfulness, trust, comprehension, and preference.

## Repository Structure
* `src/explainable_apr/`: Core pipeline modules (RepairEngine, ExplanationEngine, FaithfulnessEvaluator, etc.).
* `docs/study/`: Human evaluation materials (survey text, consent form, MCQ answers, decoding key).
* `docs/results/`: Aggregated automatic metrics and human evaluation statistical outputs.
* `results/`: Raw JSON outputs per bug (gitignored for size).
* `run_quixbugs_experiment.py`: Script to run the Phase 1 automated pipeline.
* `analyze_survey.py`: Script to run the Phase 2 non-parametric statistical tests (Friedman, Cochran's Q, Chi-Square).
* `build_study_materials.py`: Script to extract code/explanations for the Webropol survey.

## Environment Setup
The experiments were executed on the **CSC Roihu** supercomputer using a single NVIDIA GH200 GPU.

**Software Environment:**
* Python 3.12.12
* PyTorch 2.10.0
* Transformers 5.8.0
* Accelerate (see `requirements.txt`)

To install dependencies locally:

pip install -r requirements.txt


## How to Run
1. Automated Experiment (Phase 1)
To run the full 40-bug pipeline using the local Qwen model:

export PYTHONPATH="$PWD/src:$PYTHONPATH"
python3 run_quixbugs_experiment.py

2. Human Evaluation Analysis (Phase 2)
To generate the statistical results (medians, Friedman tests, p-values) from the raw Webropol exports:

python3 analyze_survey.py

## Data Privacy Note
To ensure participant anonymity (as promised in the consent form), the raw Webropol .xlsx responses are not included in this repository. They are excluded via .gitignore. The statistical analysis script is provided for transparency and reproducibility.

# License
This project is licensed for academic evaluation purposes only.
