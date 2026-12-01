from selenium.webdriver.common.by import By


class LoginPage:
    """Page Object para la pantalla de inicio de sesión de SauceDemo."""

    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver
        self.input_usuario = (By.ID, "user-name")
        self.input_password = (By.ID, "password")
        self.boton_login = (By.ID, "login-button")
        self.mensaje_error = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        self.driver.get(self.URL)

    def ingresar_usuario(self, usuario):
        campo = self.driver.find_element(*self.input_usuario)
        campo.clear()
        campo.send_keys(usuario)

    def ingresar_password(self, password):
        campo = self.driver.find_element(*self.input_password)
        campo.clear()
        campo.send_keys(password)

    def presionar_login(self):
        self.driver.find_element(*self.boton_login).click()

    def hacer_login(self, usuario, password):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.presionar_login()

    def obtener_mensaje_error(self):
        return self.driver.find_element(*self.mensaje_error).text