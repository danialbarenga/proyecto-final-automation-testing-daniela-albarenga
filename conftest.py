import base64
import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-infobars")
    options.add_argument("--guest")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    navegador = webdriver.Chrome(service=service, options=options)
    navegador.maximize_window()
    navegador.implicitly_wait(10)

    yield navegador
    navegador.quit()


def pytest_html_report_title(report):
    report.title = "Reporte de Pruebas Automatizadas"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        navegador = item.funcargs.get("driver")

        if navegador:
            carpeta_capturas = Path("reports/screenshots")
            carpeta_capturas.mkdir(parents=True, exist_ok=True)

            fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            nombre_test = re.sub(r"[^a-zA-Z0-9_-]", "_", item.name)
            ruta_captura = carpeta_capturas / f"{nombre_test}_{fecha_hora}.png"

            if navegador.save_screenshot(str(ruta_captura)):
                imagen_base64 = base64.b64encode(
                    ruta_captura.read_bytes()
                ).decode("utf-8")

                extras = getattr(reporte, "extras", [])
                extras.append(
                    pytest_html.extras.png(
                        imagen_base64,
                        name=f"Fallo_{nombre_test}",
                    )
                )
                reporte.extras = extras