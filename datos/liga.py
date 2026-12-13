import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent
PUNTOS_VICTORIA = 3
PUNTOS_EMPATE = 1
COLUMNAS_POSICIONES = (
    "equipo",
    "jugados",
    "ganados",
    "empatados",
    "perdidos",
    "goles_favor",
    "goles_contra",
    "diferencia",
    "puntos",
)


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre, parametros=()):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql, parametros).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def posiciones(base: sqlite3.Connection) -> list[dict]:
    """Devuelve la tabla de posiciones ordenada."""
    filas = consultar(base, "posiciones", (PUNTOS_VICTORIA, PUNTOS_EMPATE))
    return [dict(zip(COLUMNAS_POSICIONES, fila)) for fila in filas]


if __name__ == "__main__":
    base = cargar()
    for fecha, goles in goles_por_fecha(base):
        print(f"Fecha {fecha}: {goles} goles")
    print()
    print("Tabla de posiciones")
    print("Equipo J G E P GF GC DG Pts")
    for fila in posiciones(base):
        print(" ".join(str(fila[columna]) for columna in COLUMNAS_POSICIONES))
