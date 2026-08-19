"""
Perfila el Excel de origen (>50k filas) antes de diseñar el esquema de Postgres.

Uso:
    python etl/scripts/explore_excel.py etl/data/capacitaciones.xlsx

Genera un reporte en etl/data/reporte_perfilado.txt con: hojas, columnas,
tipos inferidos, % de nulos y una muestra de filas por hoja. Este reporte
es el insumo para documentar la lógica de negocio en docs/business-logic.md
antes de definir los modelos SQLAlchemy y la migración inicial.
"""

import sys
from pathlib import Path

import pandas as pd


def profile_excel(path: Path, output: Path) -> None:
    sheets = pd.read_excel(path, sheet_name=None)

    lines: list[str] = []
    for sheet_name, df in sheets.items():
        lines.append(f"## Hoja: {sheet_name}")
        lines.append(f"Filas: {len(df)}, Columnas: {len(df.columns)}")
        lines.append("")
        lines.append("Columna | Tipo | % nulos | Valores únicos")
        lines.append("--- | --- | --- | ---")
        for col in df.columns:
            n_nulls_pct = df[col].isna().mean() * 100
            n_unique = df[col].nunique(dropna=True)
            lines.append(f"{col} | {df[col].dtype} | {n_nulls_pct:.1f}% | {n_unique}")
        lines.append("")
        lines.append("Muestra (5 filas):")
        lines.append(df.head(5).to_string())
        lines.append("\n" + "=" * 80 + "\n")

    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Reporte generado en {output}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python etl/scripts/explore_excel.py <ruta_al_excel>")
        sys.exit(1)

    excel_path = Path(sys.argv[1])
    if not excel_path.exists():
        print(f"No se encontró el archivo: {excel_path}")
        sys.exit(1)

    output_path = Path("etl/data/reporte_perfilado.txt")
    profile_excel(excel_path, output_path)
