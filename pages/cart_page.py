from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    CART_ICON = (By.CSS_SELECTOR, ".shopping_cart_link")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir_carrito(self) -> None:

        self.wait.until(
        EC.element_to_be_clickable(self.CART_ICON)
        ).click()

        self.wait.until(EC.visibility_of_element_located(self.CHECKOUT_BUTTON))

    def listar_productos(self) -> None:
        