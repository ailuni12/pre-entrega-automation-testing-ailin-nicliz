from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import logging

logger = logging.getLogger(__name__)

class CheckoutOverviewPage:
    TITULO = (By.CLASS_NAME, "title")
    NOMBRE_PRODUCTOS = (By.CLASS_NAME, "inventory_item_name")
    BOTON_FINISH = (By.ID, "finish")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self) -> str:
        logger.info("Obteniendo Título de la sección")
        elemento = self.wait.until(EC.visibility_of_element_located(self.TITULO))
        logger.info("Título obtenido: %s", elemento.text)
        return elemento.text

    def listar_productos(self) -> list[str]:
        logger.info("Identificando productos en el carrito")
        self.wait.until(EC.visibility_of_element_located(self.TITULO))
        elementos = self.driver.find_elements(*self.NOMBRE_PRODUCTOS)
        return [elemento.text for elemento in elementos]

    def finalizar_compra(self) -> None:
        logger.info("Finalizando compra.")
        self.wait.until(EC.element_to_be_clickable(self.BOTON_FINISH)).click()