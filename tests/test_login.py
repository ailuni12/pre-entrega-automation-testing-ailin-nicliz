import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

DATA_PATH = Path(__file__).parent / "data" / "casos_login.json"

with DATA_PATH.open(encoding="utf-8") as file:
    CASOS_LOGIN = json.load(file)

@pytest.mark.parametrize("case", CASOS_LOGIN, ids=lambda case: case["id"])
def test_login_valido(driver, case):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(case["username"], case["password"])

    if case["expected"] == "success":
        inventory_page = InventoryPage(driver)
        assert inventory_page.obtener_titulo_seccion() == "Products"
    else:
        mensaje = login_page.get_error_message()
        assert case["expected_error"] in mensaje