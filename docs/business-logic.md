# Lógica de negocio — Capacitaciones (RRHH)

Plantilla para documentar lo que se identifique al perfilar el Excel de origen
(`etl/scripts/explore_excel.py`) antes de fijar el esquema definitivo. Completar
esta sección es el criterio de salida de la Fase 1 del roadmap.

## Entidades

- **Empleado**: ¿qué identificador es único (código, DNI)? ¿qué atributos importan
  (área, puesto, sede)?
- **Capacitación**: ¿qué la identifica (nombre, código de curso)? ¿se repite en el
  tiempo (ediciones de un mismo curso) o cada fila es una capacitación distinta?
- **Inscripción / asistencia**: ¿qué estados existen (inscrito, completado,
  ausente, reprogramado)? ¿hay nota o calificación?

## Reglas y casos particulares a confirmar

- Duplicados: ¿un mismo empleado puede repetirse en varias filas para la misma
  capacitación? ¿cómo se deben tratar?
- Fechas: formato original, capacitaciones sin fecha de fin, rangos inválidos.
- Valores faltantes: qué columnas son obligatorias en la práctica.
- Jerarquías: ¿existen categorías o programas que agrupan varias capacitaciones?

## Decisiones tomadas

_(ir registrando aquí las decisiones de mapeo Excel → base de datos a medida que
se confirmen con el área de RRHH, con fecha y motivo.)_
