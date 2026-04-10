import pandas as pd

def clean_data():

    spotify = pd.read_csv("/opt/airflow/data/spotify_raw.csv")
    grammys = pd.read_csv("/opt/airflow/data/grammys_raw.csv")

    spotify.drop_duplicates(inplace=True)
    grammys.drop_duplicates(inplace=True)

    spotify.columns = spotify.columns.str.lower()
    grammys.columns = grammys.columns.str.lower()

    spotify.to_csv("/opt/airflow/data/spotify_clean.csv", index=False)
    grammys.to_csv("/opt/airflow/data/grammys_clean.csv", index=False)