from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import logging

logger = logging.getLogger(__name__)

class InventoryPage:
    
    TITULO_SECCION = (By.CLASS_NAME, "title")
    CATALOGO_ITEM = (By.CLASS_NAME, "inventory_item")
    NOMBRE_ITEM = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    BOTON_AGREGAR = (By.CSS_SELECTOR, 'button[data-test^="add-to-cart-"]')
    CARRITO_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CARRITO_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def __init__(self, driver: WebDriver):
          self.driver = driver
          self.wait = WebDriverWait(driver, 10)

    def obtener_titulo_pestana(self) -> str:
          logger.info("Obteniendo el Título de la pestaña")
          return self.driver.title

    def obtener_titulo_seccion(self) -> str:
          logger.info("Obteniendo el título de la sección")
          elemento = self.wait.until(
               EC.visibility_of_element_located(self.TITULO_SECCION)
          )
          return elemento.text

    def obtener_cantidad_items(self) -> int:
          logger.info("Obteniendo cantidad de items")
          return len(self.driver.find_elements(*self.CATALOGO_ITEM))

    def listar_productos(self) -> list[str]:
            logger.info("Listando items encontrados")
            elementos = self.wait.until(
                  EC.presence_of_all_elements_located(self.NOMBRE_ITEM)
            )
            return [elemento.text for elemento in elementos]

    def agregar_item_carrito(self, nombre_producto: str) -> None:
          logger.info("Esperando la carga completa de los items")
          items = self.wait.until(
                EC.presence_of_all_elements_located(self.CATALOGO_ITEM)
          )

          logger.info("Agregando items al carrito")
          for item in items:
               nombre = item.find_element(*self.NOMBRE_ITEM).text

               if nombre == nombre_producto:
                    boton = item.find_element(*self.BOTON_AGREGAR)
                    self.wait.until(EC.element_to_be_clickable(boton)).click()
                    return
          logger.info("Los items se agregaron al carrito")
          raise ValueError(f"No se encontró el producto: {nombre_producto}")

    def obtener_cantidad_carrito(self) -> int:
          logger.info("Obteniendo cantidad de elementos agregados al carrito...")
          self.wait.until(
                EC.visibility_of_element_located(self.CARRITO_LINK)
            )
          badge = self.driver.find_elements(*self.CARRITO_BADGE)

          logger.info("Hay {badge} productos agregados en el carrito")
          return int(badge[0].text) if badge else 0

    def click_carrito_link(self) -> None:
          logger.info("Haciendo click en el carrito")
          self.wait.until(
                EC.element_to_be_clickable(self.CARRITO_LINK)
          ).click()