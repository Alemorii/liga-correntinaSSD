import sqlite3

from liga import cargar, goles_por_fecha, posiciones


def base_con(partidos):
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", partidos)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_columnas_y_puntos():
    tabla = posiciones(base_con([
        (1, "a", "b", 2, 1),
        (2, "a", "c", 1, 1),
        (3, "b", "c", 3, 0),
    ]))

    assert tabla == [
        {"equipo": "a", "jugados": 2, "ganados": 1, "empatados": 1, "perdidos": 0, "goles_favor": 3, "goles_contra": 2, "diferencia": 1, "puntos": 4},
        {"equipo": "b", "jugados": 2, "ganados": 1, "empatados": 0, "perdidos": 1, "goles_favor": 4, "goles_contra": 2, "diferencia": 2, "puntos": 3},
        {"equipo": "c", "jugados": 2, "ganados": 0, "empatados": 1, "perdidos": 1, "goles_favor": 1, "goles_contra": 4, "diferencia": -3, "puntos": 1},
    ]


def test_ca2_desempata_por_diferencia_de_gol():
    tabla = posiciones(base_con([
        (1, "a", "b", 3, 0),
        (1, "c", "d", 1, 0),
    ]))

    assert tabla[0]["equipo"] == "a"
    assert tabla[1]["equipo"] == "c"


def test_ca3_desempata_por_goles_a_favor():
    tabla = posiciones(base_con([
        (1, "a", "b", 2, 0),
        (1, "c", "d", 3, 1),
    ]))

    assert tabla[0]["equipo"] == "c"
    assert tabla[1]["equipo"] == "a"


def test_ca4_desempata_por_nombre():
    tabla = posiciones(base_con([
        (1, "alfa", "x", 1, 0),
        (1, "beta", "y", 1, 0),
    ]))

    assert tabla[0]["equipo"] == "alfa"
    assert tabla[1]["equipo"] == "beta"


def test_ca5_excluye_partidos_sin_jugar():
    tabla = posiciones(base_con([
        (1, "a", "b", 1, 0),
        (1, "e", "f", 0, 0),
        (2, "c", "d", None, None),
    ]))

    assert [fila["equipo"] for fila in tabla] == ["a", "e", "f", "b"]
    assert [fila["puntos"] for fila in tabla] == [3, 1, 1, 0]


def test_ca6_suma_goles_de_local_y_visitante():
    tabla = posiciones(base_con([
        (1, "a", "b", 2, 1),
        (2, "b", "a", 3, 0),
    ]))

    assert tabla == [
        {"equipo": "b", "jugados": 2, "ganados": 1, "empatados": 0, "perdidos": 1, "goles_favor": 4, "goles_contra": 2, "diferencia": 2, "puntos": 3},
        {"equipo": "a", "jugados": 2, "ganados": 1, "empatados": 0, "perdidos": 1, "goles_favor": 2, "goles_contra": 4, "diferencia": -2, "puntos": 3},
    ]
