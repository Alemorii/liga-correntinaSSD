# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
Ruta del único archivo de código que se toca (según el estándar del módulo):

- `liga.py`
- `sql/posiciones.sql` (consulta nueva, exigida por el README del módulo)

## Enfoque
CTE `resultados` con local y visitante (`UNION ALL`), filtrando `goles_local IS NOT NULL`.
Agregación por equipo; los puntos se calculan en SQL con `?` que reciben `PUNTOS_VICTORIA` y
`PUNTOS_EMPATE` desde `liga.py`. `consultar` acepta parámetros opcionales y `posiciones` devuelve
`list[dict]`. `python liga.py` imprime la tabla después de la salida actual.

## Estándares que aplican
- Nombres en `snake_case`; type hints y docstring de una línea en funciones nuevas.
- SQL: alias con `AS`, CTE para pasos intermedios, sin `SELECT *`, `ORDER BY` total, máximo 20 líneas.
- Puntos por victoria y empate como constantes en `liga.py`, no sueltos en el SQL.
- Tests: un test por CA, con datos mínimos propios en memoria.

## Riesgos y casos borde
- `SUM(condición)` usa el booleano 1/0 de SQLite; se verifica con los tests.
- El desempate final por `equipo` garantiza orden determinista.
- `consultar` gana un parámetro opcional: las llamadas existentes no cambian.
- Equipos con solo partidos pendientes no aparecen en la tabla.
