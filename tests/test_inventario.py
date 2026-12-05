import json
from pathlib import Path

from pages.cart_page import CartPage

DATA_PATH = Path(__file__).parent / "data" / "lista_productos.json"

with DATA_PATH.open(encoding="utf-8") as file:
    LISTA_PRODUCTOS = json.load(file)

def test_catalogo_cargado(inventory_page):
    assert inventory_page.obtener_titulo_seccion() == "Products"
    assert inventory_page.obtener_cantidad_items() > 0

def test_productos_esperados_en_catalogo(inventory_page):
    productos_visibles = inventory_page.listar_productos()
    faltantes = [
        nombre for nombre in LISTA_PRODUCTOS
        if nombre not in productos_visibles
    ]

    assert not faltantes, f"No se encontraron estos productos: {faltantes}"

def test_agregar_productos_json_al_carrito(driver, inventory_page):
    for nombre in LISTA_PRODUCTOS:
        inventory_page.agregar_item_carrito(nombre)

    assert inventory_page.obtener_cantidad_carrito() == len(LISTA_PRODUCTOS)

    inventory_page.click_carrito_link()
    cart_page = CartPage(driver)
    productos_en_carrito = cart_page.listar_productos()

    assert sorted(productos_en_carrito) == sorted(LISTA_PRODUCTOS)