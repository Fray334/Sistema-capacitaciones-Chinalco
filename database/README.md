# Base de datos

- `schema.sql`: borrador del esquema inicial (empleados, capacitaciones, inscripciones)
  y una tabla de embeddings para el hito de RAG. Es un punto de partida para discutir
  la estructura real, no la fuente de verdad definitiva.
- Las migraciones versionadas viven en `backend/alembic/versions/` una vez que el
  esquema se valide contra la lógica de negocio (ver `docs/business-logic.md`).
- `migrations/` queda como espacio para scripts SQL puntuales (backfills, ajustes
  manuales) que no encajen como migración de Alembic.
