# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones

- `posiciones(base)` ejecuta `sql/posiciones.sql` y devuelve `list[dict]`.
- Puntos: 3 por victoria, 1 por empate; orden por puntos, diferencia, goles a favor y nombre.
- Los partidos con goles vacíos no cuentan.

Probar: `python -m pytest -m "not e2e"`, `python -m pytest -m e2e` y `python liga.py`.
