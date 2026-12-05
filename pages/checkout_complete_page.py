from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import logging

logger = logging.getLogger(__name__)

class CheckoutCompletePage:
    HEADER_CONFIRMACION = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_mensaje_confirmacion(self) -> str:
        logger.info("Observando mensaje de confirmación")
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.HEADER_CONFIRMACION)
        )
        logger.info("Se obtuvo el mensaje: %s", elemento.text)
        return elemento.text