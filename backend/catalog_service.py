import pandas as pd
from backend.spotify_service import get_spotify_details

TRACK_METADATA_PATH = "data/track_metadata.csv"

track_metadata = pd.read_csv(TRACK_METADATA_PATH)

track_metadata["search_text"] = (
    track_metadata["track_name"].astype(str).str.lower().str.strip()
    + " "
    + track_metadata["artist_name"].astype(str).str.lower().str.strip()
)

def enrich_track(row):
    spotify = get_spotify_details(row["track_id"])

    return {
        "track_idx": int(row["track_idx"]),
        "track_id": row["track_id"],
        "track_name": row["track_name"],
        "artist_name": row["artist_name"],
        "album_name": row["album_name"],
        **spotify
    }

def search_catalog(query, limit=12):
    query = query.lower().strip()

    df = track_metadata.copy()

    results = df[
        df["search_text"].str.contains(
            query,
            na=False,
            regex=False
        )
    ].head(limit)

    return [enrich_track(row) for _, row in results.iterrows()]