import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"
EQUIPOS_EN_ORDEN = [
    "boca-unidos",
    "sportivo",
    "camba-cua",
    "mandiyu",
    "alvear",
    "boca",
    "river",
    "curupay",
]


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_muestra_la_tabla_en_orden():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    lineas = salida.stdout.splitlines()
    inicio = lineas.index("Tabla de posiciones") + 2
    equipos = [linea.split()[0] for linea in lineas[inicio:]]

    assert equipos == EQUIPOS_EN_ORDEN
