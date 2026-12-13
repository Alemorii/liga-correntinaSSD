# Estándares: datos/

Stack: Python, SQL (SQLite), pytest. Además de [general.md](general.md).

## Nombres

| Qué | Formato | Ejemplo |
|---|---|---|
| Módulos Python | `snake_case.py` | `liga.py` |
| Funciones y variables | `snake_case` | `goles_por_fecha` |
| Constantes | `UPPER_SNAKE_CASE` | `RAIZ` |
| Consultas SQL | `sql/<nombre_consulta>.sql` | `goles_por_fecha.sql` |
| CSV | `data/<plural>.csv` | `partidos.csv` |
| Tablas y columnas SQL | `snake_case`, plural la tabla | `partidos`, `goles_local` |
| Tests | `tests/test_<tema>.py` | `test_liga.py` |
| Funciones de test | `test_ca<N>_<frase>` | `test_ca1_suma_goles_por_fecha` |
| E2E | `tests/test_e2e.py`, `@pytest.mark.e2e` | |

## Arquitectura

```
liga.py       cargar (CSV -> SQLite) y consultar (ejecuta sql/<nombre>.sql)
sql/          una consulta por archivo
data/         CSV de ejemplo
tests/        pytest
```

- El SQL vive en `sql/`, nunca como string largo dentro de Python.
- Una función Python por consulta, que solo llama a `consultar`.
- Base SQLite en memoria; el CSV es la fuente.
- Sin pandas ni dependencias nuevas.

## SQL

- Palabras clave en MAYÚSCULA, una cláusula por línea.
- Siempre columnas explícitas; prohibido `SELECT *`.
- Siempre alias con `AS`. Parámetros con `?`, nunca concatenar strings.
- Partidos sin jugar tienen goles `NULL`: se tratan explícitamente.
- Los partidos sin jugar se excluyen con `WHERE ... IS NOT NULL`, no con valores por defecto.
- Para pasos intermedios usar CTE con nombre (`WITH ... AS`), no subconsultas anidadas.
- `ORDER BY` siempre explícito y con desempate total, para que el orden sea determinista.
- Consulta: máximo 20 líneas.

## Python

- Type hints en funciones nuevas.
- Docstring de una línea en funciones públicas.
- `pathlib.Path`, no concatenar rutas con strings.
- Valores de negocio (puntos por victoria, por empate) como constantes con nombre en `liga.py`, no dentro del SQL ni sueltos en el código.
- Las funciones de consulta devuelven `list[dict]`, no tuplas sueltas.

## Tests

- pytest. Comandos: `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.
- Los tests unitarios cargan datos mínimos propios (2 o 3 partidos) en una base en memoria; no dependen de `partidos.csv`.
- Solo el E2E usa el CSV real.
- Cada test arma su propia base, sin estado compartido entre tests.
