# Roadmap

## Fase 1 — ETL y modelo de datos
- Perfilar el Excel de capacitaciones (+50k filas) con `etl/scripts/explore_excel.py`.
- Documentar la lógica de negocio real en `docs/business-logic.md`.
- Definir el esquema definitivo (`database/schema.sql`), los modelos SQLAlchemy
  (`backend/app/models/`) y la migración inicial de Alembic.
- Cargar los datos limpios a PostgreSQL con `etl/scripts/load_to_postgres.py`.

## Fase 2 — Sistema de registro y consulta
- API CRUD (FastAPI) para empleados, capacitaciones e inscripciones.
- Registro de capacitaciones por empleado.
- Dashboard (Next.js) con reportes: asistencia, cumplimiento, horas por área/empleado.

## Fase 3 — RAG (consultas en lenguaje natural)
- Vectorización del contenido de capacitaciones (tabla `capacitaciones_embeddings`,
  extensión `pgvector` ya incluida en `database/schema.sql` y `docker-compose.yml`).
- Evaluar Insforge (u otra opción) para el almacenamiento/orquestación de vectores.
- Traducción de lenguaje natural a consultas SQL/procedures sobre los datos ya migrados.
