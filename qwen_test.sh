#!/bin/bash
#SBATCH --job-name=qwen-test
#SBATCH --account=project_2020107
#SBATCH --partition=gputest
#SBATCH --time=00:15:00
#SBATCH --gres=gpu:gh200:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --output=qwen_test_%j.out
#SBATCH --error=qwen_test_%j.err

module load python-pytorch/2.10

cd ~/explainable-apr
export PYTHONPATH="$PWD/src:$PYTHONPATH"

echo "Hostname:"
hostname

echo "GPU:"
nvidia-smi

echo "CUDA check:"
python3 -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0)); print('GPU memory GB:', round(torch.cuda.get_device_properties(0).total_memory / 1024**3, 2))"

