import pandas as pd
import unicodedata

def clean_reference_df(df, col='Player'):
    # Clean player names
    df[col] = df[col].str.replace(r"[\\*#]", "", regex=True).str.strip()

    # Sort for duplicate handling (highest PA first)
    df = df.sort_values(by=['Player', 'PA'], ascending=[True, False])

    # Identify players with 2TM, 3TM, etc.
    multi_team_mask = df['Team'].str.contains('TM', na=False)
    multi_team_players = df.loc[multi_team_mask, 'Player'].unique()

    # Create maps from player to their last actual (non-TM) team and league
    last_team_map = {}
    last_league_map = {}

    for player in multi_team_players:
        rows = df[df['Player'] == player]
        real_teams = rows[~rows['Team'].str.contains('TM')]
        if not real_teams.empty:
            last_team = real_teams.iloc[-1]['Team']
            last_league = real_teams.iloc[-1]['Lg']
            last_team_map[player] = last_team
            last_league_map[player] = last_league

    # Replace '2TM', '3TM', etc. with actual team and league
    def fix_row(row):
        if row['Player'] in last_team_map and 'TM' in row['Team']:
            row['Team'] = last_team_map[row['Player']]
            row['Lg'] = last_league_map[row['Player']]
        return row

    df = df.apply(fix_row, axis=1)

    # Drop remaining duplicate players, keep row with highest PA
    df = df.drop_duplicates(subset=['Player', 'Team', 'Lg', 'OBP'], keep='first')

    def remove_accents(input_str):
        # Normalize to NFD form (decomposed)
        nfkd_form = unicodedata.normalize('NFD', input_str)
        # Keep only characters that are not combining marks (accents)
        return ''.join([c for c in nfkd_form if not unicodedata.combining(c)])

    df['Player'] = df['Player'].apply(remove_accents)

    return df