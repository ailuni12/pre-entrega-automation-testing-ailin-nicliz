from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    TITULO = (By.CLASS_NAME, "title")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def observar_titulo(self) -> str:
        titulo = self.wait.until(
            EC.visibility_of_element_located(self.TITULO)
        )
        return titulo.text

    def listar_productos(self) -> list[str]:
        self.wait.until(
            EC.visibility_of_element_located(self.TITULO)
        )
        elementos = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [elemento.text for elemento in elementos]

    def proceder_checkout(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()

    def continuar_comprando(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_SHOPPING)
        ).click()