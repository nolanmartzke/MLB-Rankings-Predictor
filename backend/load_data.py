import pandas as pd

def load_data():
    url_standard = "https://www.baseball-reference.com/leagues/majors/2025-standard-batting.shtml"
    url_advanced = "https://www.baseball-reference.com/leagues/majors/2025-advanced-batting.shtml"

    # Read tables
    df_std = pd.read_html(url_standard, header=0)[1]
    df_adv = pd.read_html(url_advanced, header=1)[1]

    df_std = df_std.rename(columns= {'BA': 'AVG'})
    df_adv = df_adv.rename(columns= {'BAbip': 'BABIP', 'BA': 'AVG', 'SO%': 'K%'})

    # Remove repeated headers inside the table
    df_std = df_std[df_std['Rk'].notna()]
    df_adv = df_adv[df_adv['Rk'].notna()]

    # Merge on Player with suffixes
    merged_df = pd.merge(df_std, df_adv, on='Player', how='outer', suffixes=('_std', '_adv'))

    # Columns to keep as the main one (you can pick standard first)
    stats_to_rank = ['AVG', 'OBP', 'SLG', 'OPS', 'Rbat+', 'BB%', 'K%', 'ISO', 'BABIP', 'WAR']

    for stat in stats_to_rank:
        # if the stat exists in either table
        col_std = stat + '_std'
        col_adv = stat + '_adv'
        if col_std in merged_df.columns:
            merged_df[stat] = merged_df[col_std]
        elif col_adv in merged_df.columns:
            merged_df[stat] = merged_df[col_adv]
    # Handle Team and Pos
    merged_df['Team'] = merged_df['Team_std'] if 'Team_std' in merged_df.columns else merged_df.get('Team_adv')
    merged_df['Pos'] = merged_df['Pos_std'] if 'Pos_std' in merged_df.columns else merged_df.get('Pos_adv')
    merged_df['PA'] = merged_df['PA_std'] if 'PA_std' in merged_df.columns else merged_df.get('PA_adv')
    merged_df['Lg'] = merged_df['Lg_std'] if 'Lg_std' in merged_df.columns else merged_df.get('Lg_adv')

    # Drop redundant columns with suffixes
    merged_df = merged_df.drop(columns=[c for c in merged_df.columns if c.endswith('_std') or c.endswith('_adv')])

    # Reset index and numeric conversion
    merged_df = merged_df.reset_index(drop=True)
    merged_df = merged_df.apply(pd.to_numeric, errors='ignore')

    merged_df.to_csv('../data/br_batting_ranked_2025.csv', index=False)
    return merged_df
