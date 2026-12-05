from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class CheckoutPage:

    NOMBRE_INPUT = (By.ID, "first-name")
    APELLIDO_INPUT = (By.ID, "last-name")
    CP_INPUT = (By.ID, "postal-code")
    BOTON_CONTINUE = (By.ID, "continue")
    BOTON_FINISH = (By.ID, "finish")
    MSJE_COMPRA_EXITOSA = (By.CSS_SELECTOR, '[data-test="complete-header"]')