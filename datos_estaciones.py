#Al ser tan grande el archivo de datos, se decidió separar los datos de cada estación en un archivo diferente.
import pandas as pd
from pathlib import Path


#Carpeta donde se encuentran los CSV de las estaciones
carpeta = Path(__file__).resolve().parent / "data"

#DataFrame de cada estación
estaciones = {}

for archivo in sorted(carpeta.glob("*.csv")):

    df = pd.read_csv(
        archivo,
        parse_dates=["fecha_observacion"]
    )

    estaciones[archivo.stem] = df
    globals()[f"df_{archivo.stem}"] = df

lista_estaciones = list(estaciones.values())