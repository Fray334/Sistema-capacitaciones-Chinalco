"""
Carga el Excel transformado a Postgres.

Este script es un punto de partida: la limpieza y el mapeo de columnas
reales se completan después de perfilar el archivo (ver explore_excel.py)
y de documentar la lógica de negocio en docs/business-logic.md.

Uso:
    python etl/scripts/load_to_postgres.py etl/data/capacitaciones.xlsx
"""

import os
import sys
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/capacitaciones",
)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    # TODO: normalizar tipos, fechas y valores según lo documentado
    # en docs/business-logic.md una vez definida la lógica de negocio.
    return df


def load(excel_path: Path, table_name: str) -> None:
    engine = create_engine(DATABASE_URL)
    df = pd.read_excel(excel_path)
    df = clean_dataframe(df)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
    )
    print(f"Cargadas {len(df)} filas en la tabla '{table_name}'.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python etl/scripts/load_to_postgres.py <ruta_al_excel>")
        sys.exit(1)

    excel_path = Path(sys.argv[1])
    if not excel_path.exists():
        print(f"No se encontró el archivo: {excel_path}")
        sys.exit(1)

    load(excel_path, table_name="capacitaciones_staging")
