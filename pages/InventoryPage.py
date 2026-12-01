from selenium.webdriver.common.by import By


class InventoryPage:
    """Page Object para la pantalla de catálogo de productos."""

    def __init__(self, driver):
        self.driver = driver
        self.logo = (By.CLASS_NAME, "app_logo")
        self.items_inventario = (By.CLASS_NAME, "inventory_item")
        self.btn_agregar_mochila = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.btn_quitar_mochila = (By.ID, "remove-sauce-labs-backpack")
        self.badge_carrito = (By.CLASS_NAME, "shopping_cart_badge")
        self.link_carrito = (By.CLASS_NAME, "shopping_cart_link")

    def obtener_logo(self):
        return self.driver.find_element(*self.logo).text

    def contar_productos(self):
        return len(self.driver.find_elements(*self.items_inventario))

    def agregar_mochila_al_carrito(self):
        self.driver.find_element(*self.btn_agregar_mochila).click()

    def quitar_mochila_del_carrito(self):
        self.driver.find_element(*self.btn_quitar_mochila).click()

    def obtener_cantidad_carrito(self):
        badges = self.driver.find_elements(*self.badge_carrito)
        return int(badges[0].text) if badges else 0

    def ir_al_carrito(self):
        self.driver.find_element(*self.link_carrito).click()