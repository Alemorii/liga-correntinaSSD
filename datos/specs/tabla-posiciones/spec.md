# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
El módulo calcula goles por fecha pero no arma la tabla de posiciones del torneo.

## Decisiones
- Puntos: 3 por victoria, 1 por empate, 0 por derrota; constantes en `liga.py`.
- Orden: puntos DESC, diferencia DESC, goles a favor DESC, equipo ASC.
- Solo equipos con al menos un partido jugado; los partidos con goles `NULL` no cuentan.
- Columnas: `equipo`, `jugados`, `ganados`, `empatados`, `perdidos`, `goles_favor`, `goles_contra`, `diferencia`, `puntos`.
- `posiciones(base)` devuelve `list[dict]`.
- `python liga.py` mantiene la salida de goles y agrega la tabla.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | hincha de la liga | ver la tabla de posiciones ordenada | saber cómo va cada equipo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | los partidos `a 2-1 b`, `a 1-1 c`, `b 3-0 c` | consulto la tabla | `a` suma (2, 1, 1, 0, 3, 2, +1, 4), `b` (2, 1, 0, 1, 4, 2, +2, 3) y `c` (2, 0, 1, 1, 1, 4, -3, 1) |
| CA-2 | HU-1 | los partidos `a 3-0 b` y `c 1-0 d`, con `a` y `c` en 3 puntos | consulto la tabla | `a` (diferencia +3) queda antes que `c` (diferencia +1) |
| CA-3 | HU-1 | los partidos `a 2-0 b` y `c 3-1 d`, con `a` y `c` en 3 puntos y +2 | consulto la tabla | `c` (3 goles a favor) queda antes que `a` (2 goles a favor) |
| CA-4 | HU-1 | los partidos `alfa 1-0 x` y `beta 1-0 y`, todos con 3 puntos, +1 y 1 gol | consulto la tabla | `alfa` queda antes que `beta` por nombre |
| CA-5 | HU-1 | el partido jugado `a 1-0 b`, el jugado `e 0-0 f` y el pendiente `c` vs `d` (goles vacíos) | consulto la tabla | solo aparecen `a`, `e`, `f` y `b` en ese orden; `e` y `f` suman 1 punto cada uno y `c` y `d` no están |
| CA-6 | HU-1 | los partidos `a 2-1 b` y `b 3-0 a` | consulto la tabla | `a` tiene (2 goles a favor, 4 en contra, -2); `b` tiene (4, 2, +2) |
| CA-7 | HU-1 | `data/partidos.csv` real | corro `python liga.py` | imprime la tabla con el orden completo: boca-unidos, sportivo, camba-cua, mandiyu, alvear, boca, river, curupay |

## Fuera de alcance
- Promedios, descensos, tablas por zona o filtros por fecha.
- Cambiar la salida de goles por fecha.
