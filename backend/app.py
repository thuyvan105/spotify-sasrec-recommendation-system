from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import RedirectResponse
from backend.auth import get_auth_url
from fastapi import Request
import requests

from backend.catalog_service import search_catalog
from backend.recommendation_service import recommend_next_tracks

from backend.recommendation_service import (
    recommend_next_tracks,
    get_track_info_by_idx
)

from backend.ranking_service import rerank_recommendations

app = FastAPI()

class SpotifyPlayRequest(BaseModel):
    track_id: str
    device_id: str

@app.get("/login")
def login():
    return RedirectResponse(get_auth_url())

from fastapi import Request
from backend.auth import get_auth_url, exchange_code_for_token

spotify_tokens = {}

@app.get("/callback")
def spotify_callback(request: Request):
    code = request.query_params.get("code")
    error = request.query_params.get("error")

    if error:
        return {
            "error": error
        }

    token_data = exchange_code_for_token(code)

    spotify_tokens["access_token"] = token_data.get("access_token")
    spotify_tokens["refresh_token"] = token_data.get("refresh_token")
    spotify_tokens["expires_in"] = token_data.get("expires_in")

    return {
        "message": "Spotify login successful",
        "has_access_token": spotify_tokens["access_token"] is not None,
        "expires_in": spotify_tokens["expires_in"]
    }


@app.get("/token")
def get_token():
    return {
        "access_token": spotify_tokens.get("access_token")
    }

@app.post("/spotify/play")
def spotify_play(request: SpotifyPlayRequest):
    access_token = spotify_tokens.get("access_token")

    if not access_token:
        return {"error": "Not logged in"}

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    # 1. Transfer playback sang device đang chọn
    transfer_response = requests.put(
        "https://api.spotify.com/v1/me/player",
        headers=headers,
        json={
            "device_ids": [request.device_id],
            "play": True
        }
    )

    # 2. Play bài được chọn
    play_response = requests.put(
        f"https://api.spotify.com/v1/me/player/play?device_id={request.device_id}",
        headers=headers,
        json={
            "uris": [
                f"spotify:track:{request.track_id}"
            ]
        }
    )

    return {
        "transfer_status": transfer_response.status_code,
        "play_status": play_response.status_code,
        "play_response": play_response.text
    }

@app.get("/playlist")
def generate_playlist():
    if not listening_history:
        return {
            "playlist": []
        }

    history_tracks = []

    for idx in listening_history:
        info = get_track_info_by_idx(idx)
        if info is not None:
            history_tracks.append(info)

    raw_recommendations = recommend_next_tracks(
        listening_history,
        top_k=30
    )

    playlist = rerank_recommendations(
        history_tracks,
        raw_recommendations
    )[:20]

    return {
        "playlist_name": "SASRec Personalized Mix",
        "seed_history": history_tracks,
        "playlist": playlist
    }

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/spotify/devices")
def get_devices():
    access_token = spotify_tokens.get("access_token")

    if not access_token:
        return {
            "error": "Not logged in. Please open /login first."
        }

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    r = requests.get(
        "https://api.spotify.com/v1/me/player/devices",
        headers=headers
    )

    return {
        "status_code": r.status_code,
        "data": r.json()
    }


listening_history = []


class PlayRequest(BaseModel):
    track_idx: int


@app.get("/")
def home():
    return {
        "message": "Spotify SASRec Recommendation API is running"
    }


@app.get("/search")
def search(query: str):
    return search_catalog(query, limit=10)


@app.post("/play")
def play_song(request: PlayRequest):
    track_idx = request.track_idx

    if track_idx not in listening_history:
        listening_history.append(track_idx)

    history_tracks = []

    for idx in listening_history:
        info = get_track_info_by_idx(idx)
        if info is not None:
            history_tracks.append(info)

    raw_recommendations = recommend_next_tracks(
        listening_history,
        top_k=20
    )

    final_recommendations = rerank_recommendations(
        history_tracks,
        raw_recommendations
    )[:10]

    return {
        "history": listening_history,
        "history_tracks": history_tracks,
        "recommendations": final_recommendations
    }


@app.get("/history")
def get_history():
    return {
        "history": listening_history
    }


@app.post("/reset")
def reset_history():
    listening_history.clear()

    return {
        "message": "History cleared"
    }