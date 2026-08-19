# Sistema de capacitaciones - Chinalco

Sistema de registro y consulta de capacitaciones del área de Recursos Humanos.
Permite registrar qué capacitaciones recibe cada empleado, gestionar cursos y
consultar reportes agregados (asistencia, cumplimiento, horas).

> Nota: el nombre del repositorio en GitHub (`valijas_dashboard`) todavía no
> refleja este nombre — cambiarlo requiere ir a **Settings → General → Repository
> name** en GitHub, ya que no es una operación disponible desde aquí.

## Roadmap

Ver [`docs/ROADMAP.md`](docs/ROADMAP.md). En resumen:

1. **ETL**: migrar el Excel de origen (+50k filas) a PostgreSQL, documentando la
   lógica de negocio real antes de fijar el esquema.
2. **Sistema**: API + dashboard para registrar capacitaciones por empleado,
   gestionar cursos y ver reportes.
3. **RAG**: consultas en lenguaje natural sobre los datos ya migrados, usando
   vectorización (pgvector) y, en evaluación, Insforge.

## Estructura del repositorio

```
backend/    API (FastAPI + SQLAlchemy + Alembic)
frontend/   Dashboard (Next.js + TypeScript + Tailwind)
etl/        Perfilado y carga del Excel de origen a PostgreSQL
database/   Esquema SQL y migraciones
docs/       Roadmap y documentación de la lógica de negocio
```

## Puesta en marcha

### 1. Base de datos

```bash
cp .env.example .env
docker compose up -d db
```

Levanta PostgreSQL con la extensión `pgvector` (necesaria para el hito de RAG)
en `localhost:5432`, usando las credenciales de `.env.example`.

### 2. Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API disponible en `http://localhost:8000`, con verificación de estado en
`GET /api/v1/health`.

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Disponible en `http://localhost:3000`.

### 4. ETL

Ver [`etl/README.md`](etl/README.md) para el flujo de perfilado y carga del Excel.

## Estado actual

Esqueleto base del proyecto: estructura, configuración y health check listos
para empezar a programar. Los modelos de datos, endpoints y vistas del
dashboard se implementan sobre esta base, empezando por la Fase 1 (ETL).
