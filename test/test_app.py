from pathlib import Path
from streamlit.testing.v1 import AppTest
from utils import charger_donnees, calculer_total_ventes


def test_total_ventes():
    assert calculer_total_ventes(charger_donnees()) == 780


def test_interface_streamlit():
    app_path = Path(__file__).resolve().parent.parent / "app.py"
    at = AppTest.from_file(str(app_path)).run()
    assert not at.exception
    assert at.title[0].value == "Tableau de bord des ventes 2027"