# 🎵 Spotify Recommendation System using SASRec

A personalized music recommendation system inspired by Spotify, built using the SASRec (Self-Attentive Sequential Recommendation) model and integrated with Spotify APIs for music playback.

---

## 📌 Project Overview

This project predicts the next song a user is likely to listen to based on listening history.

The system combines:

- SASRec sequential recommendation model
- Spotify Million Playlist Dataset (MPD)
- FastAPI backend
- React frontend
- Spotify OAuth & Web Playback integration
- Personalized playlist generation
- Artist-based re-ranking

---

## 🚀 Features

### Music Search

Search songs from the MPD catalog.

### Sequential Recommendation

Generate personalized next-song recommendations using SASRec.

### Listening History

Track recently played songs and use them as recommendation context.

### Personalized Playlist Generator

Generate a dynamic playlist based on user listening behavior.

### Spotify Integration

- Spotify OAuth Login
- Spotify Premium Playback Support
- Album Artwork
- Spotify Track Embeds

### Artist-Based Re-ranking

Improve recommendation relevance by boosting songs from artists the user frequently listens to.

---

## 🏗️ System Architecture

```
User
 │
 ▼
React Frontend
 │
 ▼
FastAPI Backend
 │
 ├── Catalog Search
 ├── SASRec Recommendation
 ├── Artist Re-ranking
 ├── Playlist Generator
 └── Spotify API Integration
 │
 ▼
Recommended Songs
```

---

## 📂 Dataset

### Spotify Million Playlist Dataset (MPD)

Dataset used:

- Playlist interactions
- Track metadata
- User listening sequences

Processed Dataset:

- 131,000+ tracks
- Sequential listening histories
- Training / Validation / Test splits

---

## 🧠 Model

### SASRec (Self-Attentive Sequential Recommendation)

SASRec uses Transformer-style self-attention to model listening sequences.

Input:

```
Song A → Song B → Song C
```

Output:

```
Predict next song
```

---

## 📊 Model Versions

### V1

Baseline SASRec implementation.

### V2

Improved SASRec architecture.

Final model selected for deployment.

### V3

Negative Sampling version.

Faster training but lower recommendation quality on MPD.

---

## 📈 Evaluation Metrics

Metrics used:

- HitRate@10
- NDCG@10
- MRR@10

### V3 Training Result

| Metric | Score |
|----------|----------|
| HitRate@10 | 0.0632 |
| NDCG@10 | 0.0295 |
| MRR@10 | 0.0195 |

---

## ⚙️ Backend

### FastAPI

Run:

```bash
uvicorn backend.app:app --reload
```

Backend Features:

- Search API
- Recommendation API
- Playlist API
- Spotify OAuth
- Spotify Playback Control

---

## 🎨 Frontend

### React + Vite

Run:

```bash
cd spotify-ui

npm install

npm run dev
```

Frontend Features:

- Spotify-like UI
- Search Songs
- Play Songs
- Recommendation Queue
- Personalized Playlist

---

## 🔐 Spotify Authentication

Create a Spotify Developer App:

https://developer.spotify.com/dashboard

Add Redirect URI:

```
http://127.0.0.1:8000/callback
```

Environment Variables:

```env
SPOTIFY_CLIENT_ID=YOUR_CLIENT_ID
SPOTIFY_CLIENT_SECRET=YOUR_CLIENT_SECRET
```

Login:

```
http://127.0.0.1:8000/login
```

---

## 📁 Project Structure

```
Spotify Recommendation System
│
├── backend
│   ├── app.py
│   ├── auth.py
│   ├── catalog_service.py
│   ├── recommendation_service.py
│   ├── ranking_service.py
│
├── data
│   ├── track_metadata.csv
│   ├── user_sequences.pkl
│   ├── best_sasrec_v2_model.pt
│
├── spotify-ui
│   ├── src
│   ├── package.json
│
└── README.md
```

---

## 🎯 Demo Workflow

1. Login with Spotify
2. Search a song
3. Play a song
4. System records listening history
5. SASRec generates recommendations
6. Artist re-ranking improves recommendation relevance
7. Generate a personalized playlist

---

## 🛠 Technologies

- Python
- PyTorch
- FastAPI
- React
- Vite
- Spotify API
- SASRec
- Pandas
- NumPy

---

## 👨‍💻 Author

Spotify Recommendation System

Built as a Sequential Recommendation System project using SASRec and Spotify APIs.