# Revisión: Tabla de posiciones

**Revisión `datos/specs/tabla-posiciones/`**

- HU-1: cumplida — E2E `test_hu1_muestra_la_tabla_en_orden` (+ CA-7 sobre el CSV real).
- CA-1 `test_ca1_calcula_columnas_y_puntos`; CA-2 `test_ca2_desempata_por_diferencia_de_gol`; CA-3 `test_ca3_desempata_por_goles_a_favor`; CA-4 `test_ca4_desempata_por_nombre`; CA-5 `test_ca5_excluye_partidos_sin_jugar`; CA-6 `test_ca6_suma_goles_de_local_y_visitante`; CA-7 E2E. Los 7 cumplen y el orden esperado coincide con `partidos.csv` (lo recalculé).
- T3: no puedo verificar que se marcara *antes* de los E2E (no hay commits); en el repo ya está `[x]` junto a T1/T2/T4/T5.
- `tasks.md`: todas marcadas y coinciden con lo hecho (README actualizado, `spec.md` en `implementada`). 7 unitarios + 2 E2E pasan en verde.
- Casos borde sin test: partido con solo uno de los dos goles `NULL` (el SQL solo filtra `goles_local`); tabla vacía (sin partidos jugados).
- Estándar menor: CA-5 y el E2E HU-1 usan comprensión de listas dentro del test (`for` implícito), contra "sin lógica dentro del test".
- Código solo-para-test: ninguno detectable. Sin cambios fuera de alcance: todo el diff está en `datos/` y respeta spec/plan.

## Comentarios para la clase

- Utilice opencode con deepseek v4.1 flash con el sdd mini
- Antes de aprobar la spec pedí tres cambios: separar el desempate en tres CA (diferencia, goles a favor, nombre), agregar un ejemplo con números a cada CA y sumar un E2E con el CSV real. La primera versión tenía un CA con tres desempates mezclados.
- Verifiqué a mano la tabla esperada del E2E contra `partidos.csv` antes de aprobar, para que el test no validara un número equivocado.
- Pedí que el E2E verificara el orden completo de los 8 equipos y no solo el primero, porque con solo el primero un `ORDER BY` roto en las otras posiciones pasaría igual.
- Pedí cubrir el 0-0 jugado, que es el caso que se confunde con un partido sin jugar (`NULL`).
- El agente tocó `datos/README.md`, que no estaba en la spec (solo agregó una sección al final).
- Los estándares que escribí fueron (CTE, `ORDER BY` determinista, constantes de puntos, datos propios en los tests) 
- Verifiqué con `git diff` que el agente no modificó ningún test existente.


- El revisor no marcó que el E2E nuevo se llama `test_hu1_...` y mi estándar pide el ID del criterio en el nombre, o sea `test_ca7_...`.
- Ese mismo E2E busca en lo que imprime `liga.py` la línea exacta "Tabla de posiciones". Si cambia ese título, el test falla aunque el orden de los equipos esté bien. 