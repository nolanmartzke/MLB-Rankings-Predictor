from scipy.stats import zscore

def calc_value(df):

    df['Value_Score'] = float('nan')
    df['Value_Rank'] = float('nan')

      # Filter out invalid salary rows
    df = df[df['Salary'].notnull() & (df['Salary'] > 0)].copy()

    # Group by position and calculate value metrics
    def compute_group(group):
        group['inverse_rank'] = group['Overall_Rank'].max() - group['Overall_Rank'] + 1
        group['z_inverse_rank'] = zscore(group['inverse_rank'])
        group['z_salary'] = zscore(group['Salary'])
        group['Value_Score'] = group['z_inverse_rank'] - group['z_salary']

        mean_value = group['Value_Score'].mean()
        group['Value_Score'] = 100 * (group['Value_Score'] - mean_value)

        group['Value_Rank'] = group['Value_Score'].rank(ascending=False)
        return group

    df = df.groupby('Cleaned_Pos', group_keys=False).apply(compute_group)

    return df