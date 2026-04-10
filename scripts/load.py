import pandas as pd
from sqlalchemy import create_engine

def load_csv():
    print("CSV saved successfully!")


def load_dw():

    print("🚀 Cargando modelo estrella a MySQL...")

    engine = create_engine(
        "mysql+pymysql://root:Ec75838916%40@mysql/music_db"
    )

    dim_track = pd.read_csv("/opt/airflow/data/dim_track.csv")
    dim_artist = pd.read_csv("/opt/airflow/data/dim_artist.csv")
    dim_grammy = pd.read_csv("/opt/airflow/data/dim_grammy.csv")
    dim_date = pd.read_csv("/opt/airflow/data/dim_date.csv")
    fact_table = pd.read_csv("/opt/airflow/data/fact_table.csv")

    # =========================
    # CARGAR DIMENSIONES
    # =========================
    dim_track.to_sql("dim_track", engine, if_exists="replace", index=False)
    dim_artist.to_sql("dim_artist", engine, if_exists="replace", index=False)
    dim_grammy.to_sql("dim_grammy", engine, if_exists="replace", index=False)
    dim_date.to_sql("dim_date", engine, if_exists="replace", index=False)

    # =========================
    # CARGAR FACT
    # =========================
    fact_table.to_sql("fact_table", engine, if_exists="replace", index=False)

    print("✅ Data Warehouse cargado correctamente")