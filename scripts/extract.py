import pandas as pd


# =========================
# EXTRACT SPOTIFY
# =========================
def extract_spotify():

    print("Extrayendo Spotify dataset...")

    df = pd.read_csv(
        "/opt/airflow/data/spotify_dataset.csv"
    )

    df.to_csv(
        "/opt/airflow/data/spotify_raw.csv",
        index=False
    )

    print("Spotify extraído correctamente")


# =========================
# EXTRACT GRAMMYS
# =========================
def extract_grammys():

    print("Extrayendo Grammys dataset...")

    df = pd.read_csv(
        "/opt/airflow/data/the_grammy_awards.csv"
    )

    df.to_csv(
        "/opt/airflow/data/grammys_raw.csv",
        index=False
    )

    print("Grammys extraído correctamente")