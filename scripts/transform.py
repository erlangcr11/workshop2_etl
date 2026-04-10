import pandas as pd

def transform_merge():

    print("🚀 Iniciando transformación modelo estrella...")

    df = pd.read_csv("/opt/airflow/data/final_dataset.csv")

    # =========================
    # DIM TRACK
    # =========================
    dim_track = df[['track_id','track_name','album_name','track_genre','danceability']].drop_duplicates()
    dim_track = dim_track.rename(columns={'track_genre': 'gender'})
    dim_track['track_key'] = range(1, len(dim_track)+1)

    # =========================
    # DIM ARTIST
    # =========================
    dim_artist = df[['artists','workers','img']].drop_duplicates()
    dim_artist['artist_key'] = range(1, len(dim_artist)+1)

    # =========================
    # DIM GRAMMY
    # =========================
    dim_grammy = df[['title','category','winner']].drop_duplicates()
    dim_grammy['grammy_key'] = range(1, len(dim_grammy)+1)

    # =========================
    # DIM DATE
    # =========================
    dim_date = df[['year','published_at','updated_at']].drop_duplicates()
    dim_date['date_key'] = range(1, len(dim_date)+1)

    # =========================
    # MERGE PARA FACT TABLE
    # =========================

    # 🔥 FIX AQUÍ (left_on / right_on)
    fact = df.merge(
        dim_track,
        left_on=['track_id','track_name','album_name','track_genre','danceability'],
        right_on=['track_id','track_name','album_name','gender','danceability'],
        how='left'
    )

    fact = fact.merge(
        dim_artist,
        on=['artists','workers','img'],
        how='left'
    )

    fact = fact.merge(
        dim_grammy,
        on=['title','category','winner'],
        how='left'
    )

    fact = fact.merge(
        dim_date,
        on=['year','published_at','updated_at'],
        how='left'
    )

    # =========================
    # FACT TABLE FINAL
    # =========================
    fact_table = fact[['track_key','artist_key','grammy_key','date_key','popularity','duration_ms']]

    # =========================
    # VALIDACIÓN (CLAVE)
    # =========================
    print("Filas fact_table:", len(fact_table))
    print("Nulos en keys:")
    print(fact_table[['track_key','artist_key','grammy_key','date_key']].isnull().sum())

    # =========================
    # GUARDAR CSVs
    # =========================
    dim_track.to_csv("/opt/airflow/data/dim_track.csv", index=False)
    dim_artist.to_csv("/opt/airflow/data/dim_artist.csv", index=False)
    dim_grammy.to_csv("/opt/airflow/data/dim_grammy.csv", index=False)
    dim_date.to_csv("/opt/airflow/data/dim_date.csv", index=False)
    fact_table.to_csv("/opt/airflow/data/fact_table.csv", index=False)

    print("✅ Modelo estrella creado correctamente")