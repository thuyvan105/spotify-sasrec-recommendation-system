import { useState } from "react";
import axios from "axios";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [nowPlaying, setNowPlaying] = useState(null);
  const [history, setHistory] = useState([]);

  const searchSongs = async (e) => {
    e.preventDefault();

    const res = await axios.get(`${API_URL}/search`, {
      params: { query }
    });

    setResults(res.data);
  };

  const playSong = async (song) => {
    const res = await axios.post(`${API_URL}/play`, {
      track_idx: song.track_idx
    });

    setNowPlaying(song);
    setRecommendations(res.data.recommendations);
    setHistory(res.data.history);
  };

  const resetHistory = async () => {
  await axios.post(`${API_URL}/reset`);
  setRecommendations([]);
  setNowPlaying(null);
  setHistory([]);
  };

  const [playlist, setPlaylist] = useState([]);

  const generatePlaylist = async () => {
    const res = await axios.get(`${API_URL}/playlist`);
    setPlaylist(res.data.playlist || []);
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="logo">
          Spotify<br />SASRec
        </div>

        <div className="nav-item">Home</div>
        <div className="nav-item">Search</div>
        <div className="nav-item">Your Library</div>

        <div className="nav-section">
          <div className="nav-item">SASRec V3</div>
          <div className="nav-item">MPD Catalog</div>
          <div className="nav-item">131K Tracks</div>
        </div>

        <div className="history">
          <h3>Listening History</h3>
          <p>{history.length} songs played</p>
        </div>

        <button className="reset-btn" onClick={resetHistory}>
          Reset History
        </button>
        <button className="reset-btn" onClick={generatePlaylist}>
          Generate Playlist
        </button>
      </aside>

      <main className="main">
        <form className="search-bar" onSubmit={searchSongs}>
          <input
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search songs in catalog..."
          />
          <button>Search</button>
        </form>

        <h2>Search Results</h2>


        {playlist.length > 0 && (
          <>
            <h2>SASRec Personalized Mix</h2>

            <div className="grid">
              {playlist.map((song) => (
                <div className="card" key={`playlist_${song.track_idx}`}>
                  <img
                    src={song.image || "https://placehold.co/300x300/181818/1DB954?text=Music"}
                    alt={song.track_name}
                  />

                  <h3>{song.track_name}</h3>
                  <p>{song.artist_name}</p>

                  <button onClick={() => playSong(song)}>
                    ▶ Play
                  </button>
                </div>
              ))}
            </div>
          </>
        )}

        <div className="grid">
          {results.map((song) => (
            <div className="card" key={song.track_idx}>
              <img
                src={song.image || "https://placehold.co/300x300/181818/1DB954?text=Music"}
                alt={song.track_name}
              />

              <h3>{song.track_name}</h3>
              <p>{song.artist_name}</p>

              <button onClick={() => playSong(song)}>
                ▶ Play
              </button>
            </div>
          ))}
        </div>
      </main>

      <aside className="queue">
        <h2>Up Next</h2>

        {recommendations.length === 0 && (
          <p>Play a song to get recommendations.</p>
        )}

        {recommendations.map((song, index) => (
          <div
            className="queue-item"
            key={song.track_idx}
            onClick={() => playSong(song)}
          >
            <img
              src={song.image || "https://placehold.co/80x80/181818/1DB954?text=♪"}
              alt={song.track_name}
            />
            <div>
              <strong>{index + 1}. {song.track_name}</strong>
              <p>{song.artist_name}</p>
            </div>
          </div>
        ))}
      </aside>

      {nowPlaying && (
        <div className="player">
          <div className="player-info">
            <img
              src={nowPlaying.image || "https://placehold.co/80x80/181818/1DB954?text=♪"}
              alt={nowPlaying.track_name}
            />
            <div>
              <h4>{nowPlaying.track_name}</h4>
              <p>{nowPlaying.artist_name}</p>
            </div>
          </div>

          <iframe
            title="spotify-player"
            src={nowPlaying.embed_url}
            width="100%"
            height="90"
            frameBorder="0"
            allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"
          />

          <p className="playback-note">
            Playback uses Spotify Web Player. If music does not start automatically, press Play on the Spotify player.
          </p>
        </div>
        
      )}
    </div>
  );
}

export default App;