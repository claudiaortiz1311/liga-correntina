import subprocess
import sys
from pathlib import Path

import liga

from liga import cargar, goles_por_fecha

RAIZ = Path(__file__).parents[1]


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_incluye_equipo_sin_partidos_completos_con_estadisticas_en_cero():
    base = cargar()
    base.execute(
        "INSERT INTO partidos VALUES (?, ?, ?, ?, ?)",
        (3, "equipo-nuevo", "camba-cua", None, None),
    )

    fila = next(fila for fila in liga.posiciones(base) if fila[0] == "equipo-nuevo")

    assert fila == ("equipo-nuevo", 0, 0, 0, 0, 0, 0, 0, 0)


def test_ca2_calcula_estadisticas_solo_con_partidos_completos():
    filas = liga.posiciones(cargar())

    assert next(fila for fila in filas if fila[0] == "camba-cua") == (
        "camba-cua",
        2,
        1,
        1,
        0,
        4,
        3,
        1,
        4,
    )


def test_ca3_ordena_por_puntos_diferencia_goles_y_nombre():
    filas = liga.posiciones(cargar())

    assert [fila[0] for fila in filas] == [
        "boca-unidos",
        "sportivo",
        "camba-cua",
        "mandiyu",
        "alvear",
        "boca",
        "river",
        "curupay",
    ]


def test_ca4_imprime_encabezados_y_una_fila_por_equipo():
    resultado = subprocess.run(
        [sys.executable, str(RAIZ / "liga.py")],
        capture_output=True,
        text=True,
        check=True,
    )

    assert len(resultado.stdout.splitlines()) == 9
    assert "equipo" in resultado.stdout.splitlines()[0].lower()
