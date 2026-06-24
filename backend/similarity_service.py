import pandas as pd
from rapidfuzz import fuzz

TRACK_METADATA_PATH = "data/track_metadata.csv"

track_metadata = pd.read_csv(TRACK_METADATA_PATH)

track_metadata["track_name_clean"] = (
    track_metadata["track_name"]
    .astype(str)
    .str.lower()
    .str.strip()
)

track_metadata["artist_name_clean"] = (
    track_metadata["artist_name"]
    .astype(str)
    .str.lower()
    .str.strip()
)


def find_similar_track(
    track_name,
    artist_name,
    artist_threshold=92,
    track_threshold=65
):
    query_track = str(track_name).lower().strip()
    query_artist = str(artist_name).lower().strip()

    candidates = track_metadata.copy()

    # Artist phải thật sự giống
    candidates["artist_score"] = candidates["artist_name_clean"].apply(
        lambda x: fuzz.token_set_ratio(query_artist, x)
    )

    candidates = candidates[
        candidates["artist_score"] >= artist_threshold
    ].copy()

    if candidates.empty:
        return None

    candidates["track_score"] = candidates["track_name_clean"].apply(
        lambda x: fuzz.token_set_ratio(query_track, x)
    )

    candidates = candidates[
        candidates["track_score"] >= track_threshold
    ].copy()

    if candidates.empty:
        return None

    candidates["final_score"] = (
        candidates["artist_score"] * 0.75
        + candidates["track_score"] * 0.25
    )

    best = candidates.sort_values(
        "final_score",
        ascending=False
    ).iloc[0]

    return {
        "score": float(best["final_score"]),
        "artist_score": float(best["artist_score"]),
        "track_score": float(best["track_score"]),
        "track_idx": int(best["track_idx"]),
        "track_id": best["track_id"],
        "track_name": best["track_name"],
        "artist_name": best["artist_name"],
        "album_name": best["album_name"]
    }


if __name__ == "__main__":
    result = find_similar_track(
        "Blinding Lights",
        "The Weeknd"
    )

    print(result)