import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.nombre_producto_carrito = (By.CLASS_NAME, "inventory_item_name")
        self.btn_checkout = (By.ID, "checkout")
        self.input_nombre = (By.ID, "first-name")
        self.input_apellido = (By.ID, "last-name")
        self.input_codigo_postal = (By.ID, "postal-code")
        self.btn_continuar = (By.ID, "continue")
        self.btn_finalizar = (By.ID, "finish")
        self.mensaje_confirmacion = (By.CLASS_NAME, "complete-header")

    def obtener_producto_en_carrito(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.nombre_producto_carrito)
        ).text

    def iniciar_checkout(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.btn_checkout)
        ).click()

    def completar_datos_envio(self, nombre, apellido, codigo_postal):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.input_nombre)
        ).send_keys(nombre)
        self.driver.find_element(*self.input_apellido).send_keys(apellido)
        self.driver.find_element(*self.input_codigo_postal).send_keys(codigo_postal)
        time.sleep(0.5)
        self.driver.find_element(*self.btn_continuar).click()

    def finalizar_compra(self):
        time.sleep(0.5)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.btn_finalizar)
        ).click()

    def obtener_mensaje_confirmacion(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.mensaje_confirmacion)
        ).text