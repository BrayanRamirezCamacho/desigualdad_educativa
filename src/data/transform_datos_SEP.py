import pandas as pd
import openpyxl
import glob
import os

def join_df():
    csv_files = sorted(glob.glob("/Datos_SEP/formato_911_basica_*.csv"))

# Leer los CSVs en DataFrames por separado
    dataframes = {}

    for file in csv_files:
    # Extraer el año del nombre del archivo sin extensión
        year = os.path.splitext(os.path.basename(file))[0].replace("formato_911_basica_", "")
    
    # Leer el CSV
        df = pd.read_csv(file)
    
    # Guardar en el diccionario
        dataframes[year] = df

# Combinar todos los DataFrames y añadir la columna 'periodo_escolar'
    combined_df = pd.concat([df.assign(periodo_escolar=year) for year, df in dataframes.items()], ignore_index=True)

return combined_df

if __name__ == '__join_df__':
    join_df()