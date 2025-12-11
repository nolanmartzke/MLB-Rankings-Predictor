from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

CSV_PATH = 'batting_ranked_2025.csv'

@app.get("/leaderboard")
def get_leaderboard(minPA: int = 0):
    df = pd.read_csv(CSV_PATH)

    filtered = df[df['PA'] >= minPA].copy()

    return filtered.to_dict(orient='records')

@app.get("/player/{name}")
def get_player(name: str):
    df = pd.read_csv(CSV_PATH)
    player = df[df["Player"].str.lower().contains(name, case=False, na=False)]
    return player.to_dict(orient='records')