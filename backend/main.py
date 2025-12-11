from clean_reference_data import clean_reference_df
from utils import clean_pos
from ranking import compute_ranks
from value import calc_value
import pandas as pd

reference_df = pd.read_csv('../data/br_batting_ranked_2025.csv')
salary_df = pd.read_csv('../data/player_salaries_2025.csv')

reference_df = reference_df.rename(columns={'BA': 'AVG'})

final_df = clean_reference_df(reference_df)

final_df['Cleaned_Pos'] = final_df['Pos'].apply(clean_pos)

final_df = final_df[~final_df['Cleaned_Pos'].str.contains('P', na=False)]

stats_to_rank = ['AVG', 'OBP', 'SLG', 'OPS', 'Rbat+', 'BB%', 'K%', 'ISO', 'BABIP', 'WAR']
stat_rank_order = {
    'AVG': False, 'OBP': False, 'SLG': False, 'OPS': False,
    'Rbat+': False, 'BB%': False, 'K%': True, 'ISO': False,
    'BABIP': False, 'WAR': False
}

final_df = final_df.dropna(subset=stats_to_rank + ['Cleaned_Pos', 'PA', 'Team'])
final_df['Pos'] = final_df['Cleaned_Pos'].fillna('UNK')
final_df = final_df[['Player', 'Cleaned_Pos', 'PA', 'Team'] + stats_to_rank]
final_df = final_df[final_df['PA'] >= 200]

final_df = final_df.merge(salary_df[['Player', 'Salary', 'Team']], on=['Player', 'Team'], how='left')

position_dfs = {}
all_ranks = []

for pos in ['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']:
    df_pos = final_df[final_df['Cleaned_Pos'] == pos].copy()
    df_pos = compute_ranks(df_pos, stats_to_rank, stat_rank_order)
    position_dfs[pos] = df_pos
    all_ranks.append(df_pos)

batting_ranked = pd.concat(all_ranks, ignore_index=True)

batting_ranked = calc_value(batting_ranked).reset_index(drop=True)

batting_ranked['Salary_Display'] = batting_ranked['Salary'].apply(
    lambda x: f"${x:,.0f}" if pd.notnull(x) else "N/A"
)

batting_ranked[['Player', 'Team', 'Cleaned_Pos', 'PA', 'Overall_Rank', 'Value_Rank', 'Value_Score', 'Salary', 'Salary_Display'] + stats_to_rank].to_csv('../data/batting_ranked_2025.csv', index=False)
