#!/bin/bash
#SBATCH --job-name=qwen-inference
#SBATCH --account=project_2020107
#SBATCH --partition=gputest
#SBATCH --time=00:15:00
#SBATCH --gres=gpu:gh200:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --output=qwen_inference_%j.out
#SBATCH --error=qwen_inference_%j.err

module load python-pytorch/2.10

cd ~/explainable-apr
export PYTHONPATH="$PWD/src:$PYTHONPATH"

echo "=== Node ==="
hostname

echo "=== GPU ==="
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv

echo "=== Starting Qwen inference ==="

python3 -m explainable_apr.main
