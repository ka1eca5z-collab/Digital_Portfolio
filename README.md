# GameMatch — Content-Based Game Recommender

A fun personal project that recommends games by comparing their **genres, moods, play mode, pace and gameplay tags**.

## How it works
1. A curated catalogue of 50 games is cleaned into a combined text profile.
2. `TfidfVectorizer` converts those profiles into numerical feature vectors.
3. Cosine similarity measures how close every pair of games is.
4. The recommender returns the top neighbours for the selected title.

## Example: Minecraft
- Terraria: 0.37 cosine similarity
- Core Keeper: 0.34 cosine similarity
- Raft: 0.27 cosine similarity
- Satisfactory: 0.27 cosine similarity
- No Man's Sky: 0.23 cosine similarity

The catalogue deliberately avoids review scores and popularity so recommendations are driven by **what the games are like**, not which games are most famous.

Average local ranking time in this small catalogue during a 1,000-call timing check: about **0.066 ms** per request (environment-dependent).

## Run
```bash
pip install -r requirements.txt
python gamematch.py
```

## Dataset
`data/games.csv` is a small manually curated learning dataset created for this project. It contains descriptive categories only — no scraped ratings or personal user data.
