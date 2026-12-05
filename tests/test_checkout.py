from pages.cart_page import CartPage
from pages.checkout_information_page import CheckoutInformationPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage


def test_completar_checkout(driver, inventory_page):
    producto = "Sauce Labs Backpack"

    inventory_page.agregar_item_carrito(producto)
    inventory_page.click_carrito_link()

    cart_page = CartPage(driver)
    assert producto in cart_page.listar_productos()

    cart_page.proceder_checkout()
    information_page = CheckoutInformationPage(driver)
    information_page.completar_datos("Nombre", "Apellido", "1234")

    overview_page = CheckoutOverviewPage(driver)
    assert overview_page.obtener_titulo() == "Checkout: Overview"
    assert producto in overview_page.listar_productos()

    overview_page.finalizar_compra()

    complete_page = CheckoutCompletePage(driver)
    assert complete_page.obtener_mensaje_confirmacion() == "Thank you for your order!"