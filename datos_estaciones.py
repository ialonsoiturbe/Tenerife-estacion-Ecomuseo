#Al ser tan grande el archivo de datos, se decidió separar los datos de cada estación en un archivo diferente.
import pandas as pd
from pathlib import Path


#Carpeta donde se encuentran los CSV de las estaciones
carpeta = Path(__file__).resolve().parent / "data"

#DataFrame de cada estación
for archivo in carpeta.glob("*.csv"):

    globals()[f"df_{archivo.stem}"] = pd.read_csv(archivo)

    print(f"Estación cargada: {archivo.stem}")