import json
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage

DATA_PATH = Path(__file__).parent / "data" / "lista_productos.json"

with DATA_PATH.open(encoding="utf-8") as file:
    LISTA_PRODUCTOS = json.load(file)

def test_catalogo_cargado(inventory_page):
    assert inventory_page.obtener_titulo_seccion() == "Products"
    assert inventory_page.obtener_cantidad_items() > 0