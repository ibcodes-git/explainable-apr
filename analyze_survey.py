import pandas as pd
import numpy as np
from scipy.stats import friedmanchisquare, wilcoxon, chisquare
from statsmodels.stats.contingency_tables import cochrans_q

# 1. Define Column Mappings (Webropol merges L1 with the question text in col 10)
bug_cols = {
    1: {'likert': [10,11,12,13,14], 'mcq': 15},
    2: {'likert': [16,17,18,19,20], 'mcq': 21},
    3: {'likert': [22,23,24,25,26], 'mcq': 27},
    4: {'likert': [28,29,30,31,32], 'mcq': 33},
    5: {'likert': [34,35,36,37,38], 'mcq': 39},
    6: {'likert': [40,41,42,43,44], 'mcq': 45}
}

# 2. Latin Square mapping
latin_square = {
    'G1': {1:'S', 2:'F', 3:'C', 4:'S', 5:'F', 6:'C'},
    'G2': {1:'F', 2:'C', 3:'S', 4:'F', 5:'C', 6:'S'},
    'G3': {1:'C', 2:'S', 3:'F', 4:'C', 5:'S', 6:'F'}
}

# 3. Load and process data
long_data = []
preference_data = {'1': 0, '2': 0, '3': 0}

for g in ['G1', 'G2', 'G3']:
    df = pd.read_excel(f"docs/study/responses/responses_{g}.xlsx")
    df = df[df['Response status'] == 'Completed'].reset_index(drop=True)
    
    for i, row in df.iterrows():
        pid = f"{g}_P{i+1}"
        
        # Preference (Cols 46 and 47)
        pref1 = str(row.iloc[46]).strip().upper()
        pref2 = str(row.iloc[47]).strip().upper()
        print(f"DEBUG: PID {pid} Pref1: '{pref1}' | Pref2: '{pref2}'") # ADD THIS LINE
        
        if pref1 in preference_data: preference_data[pref1] += 1
        if pref2 in preference_data: preference_data[pref2] += 1
        for bug_num in range(1, 7):
            strategy = latin_square[g][bug_num]
            cols = bug_cols[bug_num]
            
            # Safely extract Likert scores
            try:
                l_scores = [float(row.iloc[c]) for c in cols['likert']]
            except ValueError:
                l_scores = [np.nan] * 5 # Handle missing data
            
            # MCQ score: 1 is correct (first option)
            try:
                mcq_val = float(row.iloc[cols['mcq']])
                mcq_score = 1 if mcq_val == 1.0 else 0
            except ValueError:
                mcq_score = np.nan

            long_data.append({
                'pid': pid, 'group': g, 'bug': bug_num, 'strategy': strategy,
                'L1_Understandability': l_scores[0],
                'L2_Usefulness': l_scores[1],
                'L3_Usefulness': l_scores[2],
                'L4_Faithfulness': l_scores[3],
                'L5_Trust': l_scores[4],
                'MCQ': mcq_score
            })

df_long = pd.DataFrame(long_data)

# Calculate combined usefulness (Average of L2 and L3)
df_long['Usefulness'] = (df_long['L2_Usefulness'] + df_long['L3_Usefulness']) / 2

# Aggregate per participant per strategy
constructs = ['L1_Understandability', 'Usefulness', 'L4_Faithfulness', 'L5_Trust', 'MCQ']
df_agg = df_long.groupby(['pid', 'strategy'])[constructs].mean().reset_index()

# 4. Print Descriptive Statistics
print("=== DESCRIPTIVE STATISTICS (Median [IQR]) ===")
for construct in constructs:
    print(f"\n--- {construct} ---")
    for strat in ['S', 'F', 'C']:
        vals = df_agg[df_agg['strategy'] == strat][construct].dropna()
        if len(vals) > 0:
            median = vals.median()
            q1 = vals.quantile(0.25)
            q3 = vals.quantile(0.75)
            print(f"{strat}: {median:.2f} [{q1:.2f} - {q3:.2f}]")

# 5. Run Friedman Test and Post-hoc Wilcoxon
print("\n=== INFERENTIAL STATISTICS ===")
for construct in constructs:
    s_vals = df_agg[df_agg['strategy'] == 'S'][construct].dropna().values
    f_vals = df_agg[df_agg['strategy'] == 'F'][construct].dropna().values
    c_vals = df_agg[df_agg['strategy'] == 'C'][construct].dropna().values

    # Ensure equal lengths by dropping NaNs across all three simultaneously
    s_vals = df_agg[df_agg['strategy'] == 'S'].set_index('pid')[construct]
    f_vals = df_agg[df_agg['strategy'] == 'F'].set_index('pid')[construct]
    c_vals = df_agg[df_agg['strategy'] == 'C'].set_index('pid')[construct]
    
    valid_pids = s_vals.dropna().index.intersection(f_vals.dropna().index).intersection(c_vals.dropna().index)
    s_v = s_vals.loc[valid_pids].values
    f_v = f_vals.loc[valid_pids].values
    c_v = c_vals.loc[valid_pids].values

    if len(s_v) == 0:
        continue

    print(f"\n--- {construct} (n={len(s_v)}) ---")
    
    if construct == 'MCQ':
        res = cochrans_q(np.column_stack([s_v, f_v, c_v]))
        # statsmodels returns an object in newer versions
        q_stat = getattr(res, 'statistic', getattr(res, 'test_statistic', res[0]))
        p_val = getattr(res, 'pvalue', res[1])
        print(f"Cochran's Q = {q_stat:.3f}, p = {p_val:.4f}")
    else:
        stat, p_val = friedmanchisquare(s_v, f_v, c_v)
        n = len(s_v)
        kendalls_w = stat / (n * (3 - 1))
        print(f"Friedman chi-square = {stat:.3f}, p = {p_val:.4f}, Kendall's W = {kendalls_w:.3f}")

        # Post-hoc Wilcoxon with Holm correction
        if p_val < 0.05:
            print("  Post-hoc Wilcoxon (Holm corrected):")
            pairs = [('S', s_v, 'F', f_v), ('S', s_v, 'C', c_v), ('F', f_v, 'C', c_v)]
            p_raw = []
            for name1, v1, name2, v2 in pairs:
                if np.all(v1 == v2):
                    p_raw.append(1.0) # Avoid warning if identical
                else:
                    res = wilcoxon(v1, v2)
                    p_raw.append(res.pvalue)
            
            # Holm correction
            order = np.argsort(p_raw)
            p_holm = np.zeros(3)
            for i, idx in enumerate(order):
                p_holm[idx] = min(1.0, p_raw[idx] * (3 - i))
            
            for i, (name1, _, name2, _) in enumerate(pairs):
                print(f"    {name1} vs {name2}: p = {p_holm[i]:.4f}")

# 6. Chi-Square for Preference
print("\n--- Final Preference (1=Structured, 2=Free-form, 3=CoT) ---")
print(f"Counts: Structured(1)={preference_data['1']}, Free-form(2)={preference_data['2']}, CoT(3)={preference_data['3']}")
obs = [preference_data['1'], preference_data['2'], preference_data['3']]
if sum(obs) > 0:
    stat, p_val = chisquare(obs)
    print(f"Chi-square = {stat:.3f}, p = {p_val:.4f}")