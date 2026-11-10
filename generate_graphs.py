import matplotlib
matplotlib.use('Agg') # For headless environments like Roihu
import matplotlib.pyplot as plt
import numpy as np
import os

# Ensure output directory exists
os.makedirs('docs/results/figures', exist_ok=True)

# Set professional style
plt.rcParams.update({'font.size': 12, 'font.family': 'sans-serif'})
colors = ['#2ca02c', '#ff7f0e', '#1f77b4'] # Green (S), Orange (F), Blue (CoT)
labels = ['Structured', 'Free-form', 'CoT']

# ==========================================
# GRAPH 1: Automated vs Human Disconnect
# ==========================================
automated_overlap = [0.8310, 0.9066, 0.9637]
human_comprehension = [1.00, 0.50, 0.75]

x = np.arange(len(labels))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(x - width/2, automated_overlap, width, label='Automated Grounding (Token Overlap)', color='#1f77b4')
ax.bar(x + width/2, human_comprehension, width, label='Human Comprehension (MCQ Score)', color='#d62728')

ax.set_ylabel('Score (0.0 to 1.0)')
ax.set_title('Automated Grounding vs. Human Comprehension', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend(loc='lower right')
ax.set_ylim(0, 1.15)

# Add values on top of bars
for i, v in enumerate(automated_overlap):
    ax.text(i - width/2, v + 0.02, f"{v:.2f}", ha='center', va='bottom', fontsize=10)
for i, v in enumerate(human_comprehension):
    ax.text(i + width/2, v + 0.02, f"{v:.2f}", ha='center', va='bottom', fontsize=10)

fig.tight_layout()
plt.savefig('docs/results/figures/graph1_disconnect.pdf')
plt.savefig('docs/results/figures/graph1_disconnect.png', dpi=300)
plt.close()

# ==========================================
# GRAPH 2: Likert Results (Medians with IQR error bars)
# ==========================================
# Medians based on your data
medians = {
    'Understandability': [4.00, 4.00, 4.00],
    'Faithfulness': [4.50, 4.00, 4.00],
    'Trust': [3.50, 3.25, 3.50]
}
# Lower error (Median - Q1) from your data
lower_errs = {
    'Understandability': [0.00, 0.50, 0.50],
    'Faithfulness': [0.50, 0.88, 0.50],
    'Trust': [0.88, 0.63, 0.50]
}
# Upper error (Q3 - Median) from your data
upper_errs = {
    'Understandability': [0.88, 0.50, 0.88],
    'Faithfulness': [0.00, 0.50, 0.50],
    'Trust': [0.50, 0.75, 0.50]
}

fig, ax = plt.subplots(figsize=(10, 5))
x = np.arange(len(labels))
width = 0.25
multiplier = 0

for construct in medians.keys():
    offset = width * multiplier
    # Use the pre-calculated lower and upper errors directly
    ax.bar(x + offset, medians[construct], width, label=construct, 
           yerr=[lower_errs[construct], upper_errs[construct]], capsize=5)
    multiplier += 1

ax.set_ylabel('Median Likert Score (1-5)')
ax.set_title('Human Evaluation: Medians and IQR by Strategy', fontweight='bold')
ax.set_xticks(x + width)
ax.set_xticklabels(labels)
ax.legend(loc='upper right')
ax.set_ylim(0, 5.5)

fig.tight_layout()
plt.savefig('docs/results/figures/graph2_likert.pdf')
plt.savefig('docs/results/figures/graph2_likert.png', dpi=300)
plt.close()

# ==========================================
# GRAPH 3: Preference Votes
# ==========================================
votes = [16, 13, 7]

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(labels, votes, color=colors)
ax.set_ylabel('Number of Votes (out of 36)')
ax.set_title('Final Explanation Preference', fontweight='bold')

ax.set_ylim(0, 20)
ax.set_yticks(np.arange(0, 22, 4)) 

for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, yval + 0.5, int(yval), ha='center', va='bottom', fontweight='bold')

fig.tight_layout()
plt.savefig('docs/results/figures/graph3_preference.pdf')
plt.savefig('docs/results/figures/graph3_preference.png', dpi=300)
plt.close()