# src/etl_script.py
import pandas as pd
import os
from pymongo import MongoClient

# Rutas
DATA_DIR = "/opt/airflow/data"
INPUT_FILE = os.path.join(DATA_DIR, 'mynta_page(all_page).csv')
OUTPUT_FILE = os.path.join(DATA_DIR, 'clean_data.csv')

# MongoDB settings
MONGO_URI = "mongodb://root:example@mongo:27017/"
MONGO_DB = "info_db"
MONGO_COLLECTION = "clean_data"

def snake_case(s):
    return s.strip().lower().replace(' ', '_').replace('-', '_')

def etl_process():
    print("📥 Leyendo archivo CSV...")
    df = pd.read_csv(INPUT_FILE)

    print("🧹 Limpiando datos...")
    df.columns = [snake_case(col) for col in df.columns]
    df.drop_duplicates(inplace=True)
    df.dropna(how='all', inplace=True)

    print("💾 Guardando archivo limpio...")
    df.to_csv(OUTPUT_FILE, index=False)

    print("📤 Cargando datos en MongoDB...")
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    collection = db[MONGO_COLLECTION]

    collection.drop()  # opcional: limpiar antes de insertar
    collection.insert_many(df.to_dict(orient='records'))

    print(f"✅ {len(df)} registros cargados en MongoDB")

if __name__ == "__main__":
    etl_process()
