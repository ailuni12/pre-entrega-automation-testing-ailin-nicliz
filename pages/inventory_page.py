from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class InventoryPage:
    
    TITULO_SECCION = (By.CLASS_NAME,"title")
    CATALOGO_ITEM = (By.CLASS_NAME,"inventory_item")
    NOMBRE_ITEM = (By.CLASS_NAME,"inventory_item_name")
    BOTON_AGREGAR = (By.TAG_NAME,"button")
    CARRITO_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver: WebDriver):
            self.driver = driver
            self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self) -> str:
          elemento = self.wait.until(
              EC.visibility_of_element_located(self.driver.title)
          )
          return elemento.text

    def obtener_titulo_seccion(self) -> str:
          elemento = self.wait.until(
               EC.visibility_of_element_located(self.TITULO_SECCION)
          )
          return elemento.text

    