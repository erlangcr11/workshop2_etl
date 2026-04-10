# Music ETL Pipeline & Data Warehouse

#  Descripción del Proyecto

Este proyecto implementa un pipeline ETL completo utilizando Apache Airflow para procesar datos de Spotify y premios Grammy, integrarlos y almacenarlos en un Data Warehouse en MySQL.

El objetivo es transformar datos crudos en información estructurada para análisis mediante un modelo estrella y visualización en Power BI.

-------------

# Tecnologías Utilizadas

- Python
- Apache Airflow
- Docker & Docker Compose
- MySQL
- Pandas
- SQLAlchemy
- Power BI

--------

# Proceso ETL

# 1. Extract
Se extraen datos desde dos fuentes:
- Dataset de Spotify
- Dataset de premios Grammy

-------

# 2. Clean
Se realiza limpieza de datos:
- Eliminación de valores nulos
- Normalización de columnas
- Estandarización de formatos

---

#   3. Transform
Se implementa un modelo estrella (Star Schema), separando los datos en:

#  Dimensiones:
- `dim_track`: información de canciones
- `dim_artist`: información de artistas
- `dim_grammy`: categorías y premios
- `dim_date`: información temporal

#    Tabla de hechos:
- `fact_table`: contiene métricas como:
  - popularidad
  - duración
  - claves foráneas a dimensiones

Este enfoque mejora la eficiencia en consultas analíticas y evita redundancia.

-----

# 4. Load
Los datos transformados se cargan en MySQL utilizando SQLAlchemy.

------

#  Modelo de Datos

Se implementó un modelo estrella con relaciones:

- fact_table → dim_track
- fact_table → dim_artist
- fact_table → dim_grammy
- fact_table → dim_date

Relaciones tipo: Muchos a Uno



--------

# Visualización (Power BI)

Se desarrolló un dashboard interactivo con:

# Tablas y Gráficas:
- Popularidad por artista
- Duración por álbum
- Popularidad por género
- Popularidad por track


---

#  Validación de Datos

- Total de registros en fact_table: 114,000
- No se presentan valores nulos en claves
- Integridad referencial garantizada

---

#  Conclusiones

- Se logró integrar múltiples fuentes de datos en un solo modelo analítico
- El modelo estrella facilita consultas eficientes y análisis estructurado
- Se identificaron tendencias de popularidad por artista, género y tiempo
- La visualización en Power BI permite análisis interactivo y toma de decisiones

------

#   Autor

Erlang