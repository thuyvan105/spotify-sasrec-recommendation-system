# Spotify Recommendation System Using SASRec

## 1. Introduction

Music streaming platforms such as Spotify rely heavily on recommendation systems to improve user experience and content discovery.

Traditional recommendation methods often struggle to capture the sequential nature of music listening behavior. Users tend to listen to songs in patterns, where the next song depends on previous listening history.

This project proposes a Spotify-inspired recommendation system using SASRec (Self-Attentive Sequential Recommendation), a Transformer-based sequential recommendation model capable of learning user listening sequences and predicting the next song.

The system integrates:

- Spotify Million Playlist Dataset (MPD)
- SASRec recommendation model
- FastAPI backend
- React frontend
- Spotify OAuth authentication
- Spotify playback integration
- Personalized playlist generation

---

## 2. Objectives

The objectives of this project are:

- Predict the next song a user is likely to listen to.
- Generate personalized music recommendations.
- Build an end-to-end recommendation platform.
- Integrate Spotify playback capabilities.
- Evaluate recommendation quality using ranking metrics.

---

## 3. Dataset

### Spotify Million Playlist Dataset (MPD)

The Spotify Million Playlist Dataset contains playlist information collected from Spotify users.

Dataset components:

- Playlist metadata
- Track metadata
- Playlist-track interactions

After preprocessing:

| Item | Value |
|--------|--------|
| Tracks | 131,000+ |
| Playlists | Thousands |
| User Sequences | Generated |
| Train Split | Created |
| Validation Split | Created |
| Test Split | Created |

---

## 4. Data Preprocessing

The preprocessing pipeline performs:

### Track Indexing

Each Spotify track is assigned a unique integer index.

Example:

| Track | Index |
|---------|---------|
| Starboy | 94043 |
| Closer | 121047 |

---

### Sequence Construction

Listening histories are transformed into sequential samples.

Example:

Input:

```
A → B → C
```

Target:

```
Predict D
```

---

### Dataset Split

Data is divided into:

- Training set
- Validation set
- Test set

This allows unbiased evaluation of recommendation performance.

---

## 5. Methodology

### SASRec

SASRec (Self-Attentive Sequential Recommendation) is a Transformer-inspired recommendation model.

The model learns:

```
Past Songs
        ↓
Self-Attention
        ↓
Sequence Representation
        ↓
Next Song Prediction
```

Unlike traditional collaborative filtering methods, SASRec captures both:

- Long-term preferences
- Short-term listening behavior

---

## 6. Model Architecture

### Input Layer

User listening history:

```
Song 1
Song 2
Song 3
...
Song N
```

---

### Embedding Layer

Tracks are converted into dense vector representations.

```
Track ID
      ↓
Embedding Vector
```

---

### Positional Encoding

Song order is preserved using positional embeddings.

```
Song A
Song B
Song C
```

becomes

```
A + Position 1
B + Position 2
C + Position 3
```

---

### Self-Attention Layers

The model learns relationships between songs within listening sequences.

```
Previous Songs
      ↓
Self-Attention
      ↓
Context Representation
```

---

### Prediction Layer

Predicts the probability distribution of the next song.

---

## 7. Model Versions

### V1

Baseline SASRec implementation.

Characteristics:

- Standard architecture
- Initial hyperparameter configuration

---

### V2

Improved SASRec architecture.

Enhancements:

- Better hyperparameters
- Improved convergence
- Higher recommendation accuracy

V2 achieved the best performance and was selected as the final deployment model.

---

### V3

Negative Sampling SASRec.

Advantages:

- Faster training
- Lower memory usage

Disadvantages:

- Lower recommendation accuracy compared to V2

---

## 8. Evaluation Metrics

Three ranking metrics are used.

### HitRate@10

Measures whether the correct next song appears in the top 10 recommendations.

### NDCG@10

Evaluates recommendation quality while considering ranking positions.

### MRR@10

Measures how early the correct recommendation appears.

---

## 9. Experimental Results

### V3 Results

| Metric | Score |
|----------|----------|
| HitRate@10 | 0.0632 |
| NDCG@10 | 0.0295 |
| MRR@10 | 0.0195 |

Training observations:

- Training loss decreases consistently.
- Validation loss decreases consistently.
- No significant overfitting observed.

---

## 10. Recommendation Pipeline

The deployed recommendation pipeline follows:

```
Search Song
      ↓
Track Index
      ↓
SASRec Model
      ↓
Artist Re-ranking
      ↓
Final Recommendations
      ↓
Playlist Generation
```

---

## 11. System Architecture

```
User
 │
 ▼
React Frontend
 │
 ▼
FastAPI Backend
 │
 ├── Search Service
 ├── SASRec Model
 ├── Artist Re-ranking
 ├── Playlist Generator
 └── Spotify Integration
 │
 ▼
Recommendations
```

---

## 12. Frontend

The frontend is developed using React and Vite.

Features:

- Spotify-inspired UI
- Search songs
- Display album artwork
- Playback integration
- Listening history
- Personalized playlist generation

---

## 13. Backend

The backend is developed using FastAPI.

APIs:

### Search

```
GET /search
```

### Play Song

```
POST /play
```

### Playlist Generation

```
GET /playlist
```

### Spotify Login

```
GET /login
```

---

## 14. Spotify Integration

Spotify APIs are used for:

- Authentication
- Album artwork
- Metadata retrieval
- Playback control

OAuth Authorization Code Flow is implemented for user authentication.

---

## 15. Advantages

The proposed system provides:

- Personalized recommendations
- Sequential preference modeling
- Real Spotify integration
- Dynamic playlist generation
- Scalable architecture

---

## 16. Limitations

Current limitations include:

- Limited to tracks available in the processed dataset.
- Recommendation quality depends on dataset coverage.
- Genre metadata is not consistently available.
- Real-time recommendation updates are not implemented.

---

## 17. Future Work

Potential improvements:

- Audio feature integration
- Genre-aware recommendation
- Hybrid recommendation models
- Real-time recommendation updates
- Larger music catalogs
- Discover Weekly style playlists

---

## 18. Conclusion

This project successfully demonstrates a complete Spotify-inspired recommendation system using SASRec.

The system combines modern sequential recommendation techniques with Spotify integration to provide personalized song recommendations and playlist generation.

Experimental results show that SASRec effectively models user listening behavior and generates relevant next-song recommendations.

The project demonstrates the practical application of deep learning and recommendation systems in music streaming platforms.