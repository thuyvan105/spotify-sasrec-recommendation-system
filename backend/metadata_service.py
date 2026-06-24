import pandas as pd

TRACK_METADATA_PATH = "data/track_metadata.csv"

track_metadata = pd.read_csv(TRACK_METADATA_PATH)

def find_track_in_metadata(spotify_id):
    matched = track_metadata[
        track_metadata["track_id"] == spotify_id
    ]

    if matched.empty:
        return None

    return matched.iloc[0].to_dict()


if __name__ == "__main__":
    test_id = "0VjIjW4GlUZAMYd2vXMi3b"

    result = find_track_in_metadata(test_id)

    print(result)