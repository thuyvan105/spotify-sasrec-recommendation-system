import torch
import torch.nn as nn
import pandas as pd

from backend.spotify_service import get_spotify_details


MODEL_PATH = "models/best_sasrec_v2_model.pt"
TRACK_METADATA_PATH = "data/track_metadata.csv"
MAX_SEQ_LEN = 50
TOP_K = 10


class SASRecV3(nn.Module):
    def __init__(
        self,
        num_items,
        max_seq_len=50,
        embed_dim=256,
        num_heads=4,
        num_layers=2,
        dropout=0.2
    ):
        super().__init__()

        self.num_items = num_items

        self.item_embedding = nn.Embedding(
            num_items + 1,
            embed_dim,
            padding_idx=0
        )

        self.position_embedding = nn.Embedding(
            max_seq_len,
            embed_dim
        )

        encoder_layer = nn.TransformerEncoderLayer(
            d_model=embed_dim,
            nhead=num_heads,
            dim_feedforward=embed_dim * 4,
            dropout=dropout,
            batch_first=True
        )

        self.transformer_encoder = nn.TransformerEncoder(
            encoder_layer,
            num_layers=num_layers
        )

        self.layer_norm = nn.LayerNorm(embed_dim)
        self.dropout = nn.Dropout(dropout)

    def encode_sequence(self, input_seq):
        batch_size, seq_len = input_seq.size()

        positions = torch.arange(
            seq_len,
            device=input_seq.device
        ).unsqueeze(0).expand(batch_size, seq_len)

        item_emb = self.item_embedding(input_seq)
        pos_emb = self.position_embedding(positions)

        x = item_emb + pos_emb
        x = self.layer_norm(x)
        x = self.dropout(x)

        padding_mask = input_seq.eq(0)

        x = self.transformer_encoder(
            x,
            src_key_padding_mask=padding_mask
        )

        return x[:, -1, :]


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

track_metadata = pd.read_csv(TRACK_METADATA_PATH)

checkpoint = torch.load(
    MODEL_PATH,
    map_location=device,
    weights_only=False
)

model = SASRecV3(
    num_items=checkpoint["num_items"],
    max_seq_len=checkpoint["max_seq_len"],
    embed_dim=checkpoint["embed_dim"],
    num_heads=checkpoint["num_heads"],
    num_layers=checkpoint["num_layers"],
    dropout=checkpoint["dropout"]
).to(device)

model.load_state_dict(checkpoint["model_state_dict"])
model.eval()


def pad_sequence(sequence, max_seq_len=50):
    sequence = sequence[-max_seq_len:]
    padding_len = max_seq_len - len(sequence)
    return [0] * padding_len + sequence

def get_track_info_by_idx(track_idx):
    matched = track_metadata[
        track_metadata["track_idx"] == track_idx
    ]

    if matched.empty:
        return None

    row = matched.iloc[0]
    spotify = get_spotify_details(row["track_id"])

    return {
        "track_idx": int(row["track_idx"]),
        "track_id": row["track_id"],
        "track_name": row["track_name"],
        "artist_name": row["artist_name"],
        "album_name": row["album_name"],
        **spotify
    }


def recommend_next_tracks(history_track_idx, top_k=10):
    if not history_track_idx:
        return []

    input_seq = pad_sequence(
        history_track_idx,
        MAX_SEQ_LEN
    )

    input_tensor = torch.tensor(
        [input_seq],
        dtype=torch.long
    ).to(device)

    with torch.no_grad():
        seq_emb = model.encode_sequence(input_tensor)

        item_emb_matrix = model.item_embedding.weight
        scores = torch.matmul(
            seq_emb,
            item_emb_matrix.T
        )

        scores[:, 0] = -1e9

        # Không recommend lại bài user vừa nghe
        for idx in history_track_idx:
            scores[:, idx] = -1e9

        top_items = torch.topk(
            scores,
            k=top_k,
            dim=1
        ).indices[0].cpu().tolist()

    recommendations = []

    for track_idx in top_items:
        info = get_track_info_by_idx(track_idx)

        if info is not None:
            recommendations.append(info)

    return recommendations


if __name__ == "__main__":
    test_history = [
        int(track_metadata.iloc[0]["track_idx"]),
        int(track_metadata.iloc[1]["track_idx"]),
        int(track_metadata.iloc[2]["track_idx"])
    ]

    results = recommend_next_tracks(
        test_history,
        top_k=10
    )

    for i, r in enumerate(results, 1):
        print(
            f"{i}. {r['track_name']} - {r['artist_name']}"
        )