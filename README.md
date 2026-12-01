# Proyecto Final - Automation QA

Este es mi trabajo final para el curso de QA Automation. Armé un framework de pruebas automatizadas en Python para testear tanto la página de práctica SauceDemo (login, catálogo, carrito y compra completa) como una API REST.

# Tecnologías que usé
- Python 3
- Pytest
- Selenium WebDriver (con webdriver-manager)
- Requests
- pytest-html
- Git y GitHub

# Cómo está organizado el proyecto
- `pages/`: clases con el patrón Page Object Model (`LoginPage.py`, `InventoryPage.py` y `CheckoutPage.py`).
- `tests/`: pruebas web sobre SauceDemo (`test_login.py` y `test_flujo_compra.py`).
- `test_api/`: métodos HTTP, validaciones y tests de API (`GET`, `POST`, `DELETE` y error `404`).
- `data/`: archivo `usuarios.csv` con los datos para parametrizar el login.
- `utils/` y `logs/`: configuración del logger para ir guardando el paso a paso.
- `reports/`: acá se guarda el reporte HTML y las capturas de pantalla si falla algún test.
- `conftest.py`: configuración de Chrome y captura automática en caso de error.
- `pytest.ini`: opciones por defecto de Pytest y ruta del reporte.
- `requirements.txt`: librerías necesarias para correr el proyecto.

# Cómo instalarlo
1. Clonar el repositorio:
```bash
git clone [https://github.com/](https://github.com/)<danialbarenga>/proyecto-final-automation-testing-daniela-albarenga.git
cd proyecto-final-automation-testing-daniela-albarenga