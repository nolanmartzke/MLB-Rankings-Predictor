import pandas as pd

position_map = {
    '1': 'P', '2': 'C', '3': '1B', '4': '2B', '5': '3B',
    '6': 'SS', '7': 'LF', '8': 'CF', '9': 'RF', 'D': 'DH'
}

def clean_pos(pos_str):
    if pd.isna(pos_str):
        return 'UNK'
    pos_str = pos_str.strip().replace('*', '').replace('/', '')
    for char in pos_str:
        if char == 'D':
            return 'DH'
        if char in position_map:
            return position_map[char]
    return 'UNK'
