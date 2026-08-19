-- Esquema inicial (borrador) — Sistema de capacitaciones - Chinalco
--
-- Este esquema es tentativo. Se debe confirmar/ajustar con la lógica de
-- negocio real, identificada al perfilar y documentar el Excel de origen
-- (ver etl/README.md y docs/business-logic.md). Una vez validado, se
-- traduce a modelos SQLAlchemy + migración Alembic en backend/.

CREATE EXTENSION IF NOT EXISTS vector; -- pgvector, para el hito de RAG

CREATE TABLE IF NOT EXISTS empleados (
    id              SERIAL PRIMARY KEY,
    codigo_empleado VARCHAR(50) UNIQUE NOT NULL,
    nombres         VARCHAR(200) NOT NULL,
    area            VARCHAR(120),
    puesto          VARCHAR(120),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS capacitaciones (
    id              SERIAL PRIMARY KEY,
    nombre          VARCHAR(255) NOT NULL,
    descripcion     TEXT,
    instructor      VARCHAR(200),
    fecha_inicio    DATE,
    fecha_fin       DATE,
    horas           NUMERIC(6, 2),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS inscripciones (
    id                  SERIAL PRIMARY KEY,
    empleado_id         INTEGER NOT NULL REFERENCES empleados(id),
    capacitacion_id     INTEGER NOT NULL REFERENCES capacitaciones(id),
    estado              VARCHAR(30) NOT NULL DEFAULT 'inscrito', -- inscrito | completado | ausente
    fecha_registro      TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (empleado_id, capacitacion_id)
);

-- Tabla de soporte para el hito de RAG (embeddings sobre contenido textual
-- de capacitaciones, para búsqueda semántica y consultas en lenguaje natural).
CREATE TABLE IF NOT EXISTS capacitaciones_embeddings (
    id                  SERIAL PRIMARY KEY,
    capacitacion_id     INTEGER NOT NULL REFERENCES capacitaciones(id),
    contenido           TEXT NOT NULL,
    embedding           vector(1536),
    created_at          TIMESTAMPTZ NOT NULL DEFAULT now()
);
