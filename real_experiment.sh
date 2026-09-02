#!/bin/bash
#SBATCH --job-name=apr-real
#SBATCH --account=project_2020107
#SBATCH --partition=gputest
#SBATCH --time=00:15:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32768
#SBATCH --gres=gpu:gh200:1
#SBATCH --output=real_experiment_%j.out
#SBATCH --error=real_experiment_%j.err

module load python-pytorch/2.10

cd /users/basyalis/explainable-apr

export PYTHONPATH="$PWD/src:$PYTHONPATH"

python3 run_real_experiment.py