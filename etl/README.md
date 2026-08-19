# ETL — Excel a PostgreSQL

Flujo de trabajo para migrar el Excel de capacitaciones de RRHH (+50k filas) a PostgreSQL.

## Pasos

1. Coloca el Excel original en `etl/data/` (la carpeta está en `.gitignore`, el archivo no se sube al repo).
2. Perfílalo para entender su estructura real:
   ```bash
   python etl/scripts/explore_excel.py etl/data/<archivo>.xlsx
   ```
   Esto genera `etl/data/reporte_perfilado.txt` con columnas, tipos, % de nulos y muestras por hoja.
3. Documenta en `docs/business-logic.md` las reglas de negocio que se identifiquen (qué es una "capacitación", cómo se relaciona con el empleado, estados, duplicados, fechas, etc.).
4. Con eso definido, se crean los modelos SQLAlchemy en `backend/app/models/` y la migración inicial con Alembic.
5. Ajusta `load_to_postgres.py` (limpieza, mapeo de columnas, tabla destino) y ejecútalo para cargar los datos:
   ```bash
   python etl/scripts/load_to_postgres.py etl/data/<archivo>.xlsx
   ```

## Entorno

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r etl/requirements.txt
cp .env.example .env  # y ajusta DATABASE_URL
```
