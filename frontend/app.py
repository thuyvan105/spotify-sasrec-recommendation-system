import requests
import streamlit as st
import streamlit.components.v1 as components

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Spotify SASRec",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #121212;
    color: white;
}
h1, h2, h3, p, span, div {
    color: white;
}
.song-card {
    background-color: #181818;
    padding: 16px;
    border-radius: 14px;
    margin-bottom: 12px;
}
.song-card:hover {
    background-color: #282828;
}
.sidebar-box {
    background-color: #181818;
    padding: 18px;
    border-radius: 14px;
}
.spotify-green {
    color: #1DB954;
}
</style>
""", unsafe_allow_html=True)


def spotify_embed(embed_url):
    components.html(
        f"""
        <iframe style="border-radius:12px"
        src="{embed_url}"
        width="100%"
        height="152"
        frameBorder="0"
        allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"
        loading="lazy"></iframe>
        """,
        height=170
    )


if "recommendations" not in st.session_state:
    st.session_state["recommendations"] = []

if "now_playing" not in st.session_state:
    st.session_state["now_playing"] = None


left, main, right = st.columns([1.2, 3, 1.6])

with left:
    st.markdown("<h2 class='spotify-green'>Spotify SASRec</h2>", unsafe_allow_html=True)
    st.markdown("### Library")
    st.write("Search songs from MPD catalog.")
    st.write("Model: SASRec V3")
    st.write("Catalog: 131k tracks")

    if st.button("Reset Listening History"):
        requests.post(f"{API_URL}/reset")
        st.session_state["recommendations"] = []
        st.session_state["now_playing"] = None
        st.success("History cleared")

with main:
    st.title("Music Recommendation System")

    query = st.text_input(
        "Search songs in model catalog",
        placeholder="Search: Starboy, Drake, The Weeknd..."
    )

    if query:
        response = requests.get(
            f"{API_URL}/search",
            params={"query": query}
        )

        results = response.json()

        if not results:
            st.warning("No songs found in the trained catalog.")
        else:
            st.subheader("Search Results")

            for song in results:
                st.markdown(
                    f"""
                    <div class="song-card">
                        <h4>{song['track_name']}</h4>
                        <p>{song['artist_name']} • {song['album_name']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                col_a, col_b = st.columns([1, 4])

                with col_a:
                    if st.button("Play", key=f"play_{song['track_idx']}"):
                        play_response = requests.post(
                            f"{API_URL}/play",
                            json={"track_idx": int(song["track_idx"])}
                        )

                        data = play_response.json()

                        st.session_state["recommendations"] = data["recommendations"]
                        st.session_state["now_playing"] = song

                with col_b:
                    st.link_button(
                        "Open in Spotify",
                        song["spotify_url"]
                    )

    if st.session_state["now_playing"]:
        st.divider()
        st.subheader("Now Playing")

        now = st.session_state["now_playing"]

        st.write(f"**{now['track_name']}** - {now['artist_name']}")
        st.caption(now["album_name"])

        spotify_embed(now["embed_url"])

with right:
    st.subheader("Up Next")

    recommendations = st.session_state["recommendations"]

    if not recommendations:
        st.write("Play a song to get recommendations.")
    else:
        for i, rec in enumerate(recommendations, 1):
            st.markdown(
                f"""
                <div class="song-card">
                    <b>{i}. {rec['track_name']}</b>
                    <p>{rec['artist_name']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.link_button(
                "Spotify",
                rec["spotify_url"],
                key=f"spotify_{rec['track_idx']}"
            )