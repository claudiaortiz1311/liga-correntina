import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).parents[1]


@pytest.mark.e2e
def test_hu1_muestra_la_tabla_de_posiciones_del_torneo():
    resultado = subprocess.run(
        [sys.executable, str(RAIZ / "liga.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    filas = resultado.stdout.splitlines()

    assert "equipo" in filas[0].lower()
    assert filas[1].startswith("boca-unidos | ")
    assert len(filas) == 9
