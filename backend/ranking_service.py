def rerank_recommendations(history_tracks, recommendations):
    if not history_tracks:
        return recommendations

    history_artists = set()
    history_genres = set()

    for song in history_tracks:
        history_artists.add(song["artist_name"])

        for genre in song.get("genres", []):
            history_genres.add(genre)

    reranked = []

    for rec in recommendations:
        score = 0

        # Artist similarity
        if rec["artist_name"] in history_artists:
            score += 0.25

        # Genre similarity
        rec_genres = set(rec.get("genres", []))
        common_genres = history_genres.intersection(rec_genres)

        if common_genres:
            score += 0.15 * len(common_genres)

        # Spotify popularity
        if rec.get("popularity") is not None:
            score += rec["popularity"] / 1000

        rec["ranking_score"] = score
        reranked.append(rec)

    reranked = sorted(
        reranked,
        key=lambda x: x["ranking_score"],
        reverse=True
    )

    return reranked