import pandas as pd
from sqlalchemy import create_engine
import os

# Configuración de conexión (Apunta a tu Celeron)
DB_USER = 'jesusf'
DB_PASS = '1108'
DB_HOST = '192.168.40.18' # La IP del servidor
DB_PORT = '5432'
DB_NAME = 'fintech_fraud_db'

# Crear el motor de conexión
engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

def upload_csvs():
    folder = 'raw_data'
    files = ['users.csv', 'accounts.csv', 'transactions.csv']
    table_names = ['usuarios', 'cuentas', 'transacciones']

    for file, table in zip(files, table_names):
        path = os.path.join(folder, file)
        if os.path.exists(path):
            print(f"⏳ Cargando {file} a la tabla {table}...")
            df = pd.read_csv(path)
            # if_exists='append' para no borrar lo que ya hay
            df.to_sql(table, engine, if_exists='append', index=False)
            print(f"✅ {file} cargado exitosamente.")

if __name__ == "__main__":
    upload_csvs()