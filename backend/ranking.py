import pandas as pd

def compute_ranks(df, stats_to_rank, stat_rank_order):
    for stat in stats_to_rank:
        ascending = stat_rank_order.get(stat, False)
        df[f'{stat}_Rank'] = df[stat].rank(ascending=ascending)
    df['Overall_Rank'] = df[[f'{stat}_Rank' for stat in stats_to_rank]].mean(axis=1)
    return df.sort_values(by='Overall_Rank')