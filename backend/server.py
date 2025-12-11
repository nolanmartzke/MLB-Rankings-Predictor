from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

base_dir = os.path.dirname(__file__)
data_dir = os.path.join(base_dir, "..", "data")
csv_path = os.path.join(data_dir, "batting_ranked_2025.csv")

@app.get("/")
def root():
    return {"message": "Backend running successfully"}

@app.get("/leaderboard")
def get_leaderboard(minPA: int = Query(200)):
    if not os.path.exists(csv_path):
        return {"error": f"File not found: {csv_path}"}
    df = pd.read_csv(csv_path)
    df = df[df["PA"] >= minPA]
    return df.to_dict(orient="records")
