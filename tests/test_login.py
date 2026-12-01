import csv
from pathlib import Path

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.LoginPage import LoginPage
from utils.helpers import logger

RUTA_CSV = Path(__file__).resolve().parents[1] / "data" / "usuarios.csv"


def cargar_usuarios_csv():
    """Lee credenciales desde el archivo."""
    usuarios = []
    with open(RUTA_CSV, mode="r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            usuarios.append((fila["usuario"], fila["password"]))
    return usuarios


@pytest.mark.parametrize("usuario,password", cargar_usuarios_csv())
def test_login_exitoso_desde_csv(driver, usuario, password):
    """Valida el inicio de sesión."""
    logger.info(f"Iniciando prueba de login exitoso para usuario: {usuario}")
    login_page = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.hacer_login(usuario, password)

    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
    logger.info("Redirección correctamente.")
    assert "/inventory.html" in driver.current_url, "No se redirigió al catálogo de productos."


@pytest.mark.parametrize(
    "usuario_invalido,clave_invalida",
    [
        ("usuario_inexistente", "clave_erronea"),
        ("locked_out_user", "secret_sauce"),
    ],
)
def test_login_credenciales_invalidas(driver, usuario_invalido, clave_invalida):
    """Escenario negativo: verifica mensaje de error."""
    logger.info(f"Probando login negativo con usuario: {usuario_invalido}")
    login_page = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.hacer_login(usuario_invalido, clave_invalida)

    mensaje_error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    logger.info(f"Mensaje de error detectado: {mensaje_error.text}")
    assert "Epic sadface" in mensaje_error.text