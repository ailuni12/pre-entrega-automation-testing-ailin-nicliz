from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import logging

logger = logging.getLogger(__name__)

class CheckoutInformationPage:
    NOMBRE_INPUT = (By.ID, "first-name")
    APELLIDO_INPUT = (By.ID, "last-name")
    CP_INPUT = (By.ID, "postal-code")
    BOTON_CONTINUE = (By.ID, "continue")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_datos(
        self, nombre: str, apellido: str, codigo_postal: str
    ) -> None:
        logger.info("Completando Datos")
        campos = (
            (self.NOMBRE_INPUT, nombre),
            (self.APELLIDO_INPUT, apellido),
            (self.CP_INPUT, codigo_postal),
        )

        for locator, valor in campos:
            campo = self.wait.until(EC.visibility_of_element_located(locator))
            campo.clear()
            campo.send_keys(valor)
        logger.info("Avanzando a la siguiente pantalla")
        self.wait.until(EC.element_to_be_clickable(self.BOTON_CONTINUE)).click()
        self.wait.until(EC.url_contains("checkout-step-two.html"))