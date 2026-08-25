#!/bin/bash
#SBATCH --job-name=repair-test
#SBATCH --account=project_2020107
#SBATCH --partition=gputest
#SBATCH --time=00:15:00
#SBATCH --gres=gpu:gh200:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --output=repair_test_%j.out
#SBATCH --error=repair_test_%j.err

module load python-pytorch/2.10

cd ~/explainable-apr
export PYTHONPATH="$PWD/src:$PYTHONPATH"

python3 test_repair_engine.py
