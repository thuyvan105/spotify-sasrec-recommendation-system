import { useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

function SpotifyPlayer({ currentTrack }) {
  const [deviceId, setDeviceId] = useState(null);

  useEffect(() => {
    const script = document.createElement("script");
    script.src = "https://sdk.scdn.co/spotify-player.js";
    script.async = true;
    document.body.appendChild(script);

    window.onSpotifyWebPlaybackSDKReady = async () => {
      const tokenRes = await axios.get(`${API_URL}/token`);
      const token = tokenRes.data.access_token;

      const player = new window.Spotify.Player({
        name: "Spotify SASRec Web Player",
        getOAuthToken: cb => cb(token),
        volume: 0.8
      });

      player.addListener("ready", ({ device_id }) => {
        console.log("Spotify player ready:", device_id);
        setDeviceId(device_id);
      });

      player.addListener("not_ready", ({ device_id }) => {
        console.log("Device offline:", device_id);
      });

      player.connect();
    };
  }, []);

  const playTrack = async () => {
    if (!deviceId || !currentTrack) return;

    await axios.post(`${API_URL}/spotify/play`, {
      track_id: currentTrack.track_id,
      device_id: deviceId
    });
  };

  return (
    <button className="real-play-btn" onClick={playTrack}>
      ▶ Play on Spotify
    </button>
  );
}

export default SpotifyPlayer;