import os
import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyClientCredentials

load_dotenv()

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET")
    )
)

_cache = {}

def get_spotify_details(track_id):
    if track_id in _cache:
        return _cache[track_id]

    try:
        track = sp.track(track_id)

        images = track.get("album", {}).get("images", [])
        artists = track.get("artists", [])

        genres = []

        if artists:
            artist_id = artists[0]["id"]
            artist_info = sp.artist(artist_id)
            genres = artist_info.get("genres", [])

        data = {
            "spotify_url": track.get("external_urls", {}).get("spotify"),
            "embed_url": f"https://open.spotify.com/embed/track/{track_id}",
            "image": images[0]["url"] if images else None,
            "popularity": track.get("popularity"),
            "preview_url": track.get("preview_url"),
            "genres": genres
        }

        _cache[track_id] = data
        return data

    except Exception:
        return {
            "spotify_url": f"https://open.spotify.com/track/{track_id}",
            "embed_url": f"https://open.spotify.com/embed/track/{track_id}",
            "image": None,
            "popularity": None,
            "preview_url": None,
            "genres": []
        }