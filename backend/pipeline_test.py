from spotify_service import search_track
from metadata_service import find_track_in_metadata
from similarity_service import find_similar_track
from recommendation_service import recommend_next_tracks


def recommend_from_spotify_query(query):
    search_results = search_track(query, limit=5)

    history = []

    for item in search_results:
        metadata = find_track_in_metadata(item["spotify_id"])

        if metadata is not None:
            history.append(int(metadata["track_idx"]))
            print(
                "Exact match:",
                metadata["track_name"],
                "-",
                metadata["artist_name"]
            )
            break

        similar = find_similar_track(
            item["name"],
            item["artist"]
        )

        if similar is not None:
            history.append(int(similar["track_idx"]))
            print(
                "Fuzzy match:",
                item["name"],
                "-",
                item["artist"],
                "→",
                similar["track_name"],
                "-",
                similar["artist_name"],
                f"(artist_score={similar['artist_score']:.1f}, "
                f"track_score={similar['track_score']:.1f})"
            )
            break

        print(
            "Skipped:",
            item["name"],
            "-",
            item["artist"],
            "(not found in model dataset)"
        )

    if not history:
        print("No matching or similar track found.")
        return []

    recommendations = recommend_next_tracks(
        history,
        top_k=10
    )

    return recommendations


if __name__ == "__main__":
    results = recommend_from_spotify_query("Blinding Lights")

    print("\nRecommended Next Songs:")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r['track_name']} - {r['artist_name']}")