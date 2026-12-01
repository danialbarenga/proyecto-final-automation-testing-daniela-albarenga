from pages.CheckoutPage import CheckoutPage
from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage
from utils.helpers import logger


def test_03_verificar_catalogo_productos(driver):
    """Valida el catálogo de productos."""
    logger.info("Verificación de catálogo de productos.")
    login = LoginPage(driver)
    inventario = InventoryPage(driver)

    login.abrir()
    login.hacer_login("standard_user", "secret_sauce")

    assert inventario.obtener_logo() == "Swag Labs"
    assert inventario.contar_productos() == 6
    logger.info("Catálogo verificado: 6 productos visibles.")


def test_04_agregar_y_quitar_producto_carrito(driver):
    """Valida agregar y eliminar producto del carrito."""
    logger.info("Probando agregar y eliminar producto del carrito.")
    login = LoginPage(driver)
    inventario = InventoryPage(driver)

    login.abrir()
    login.hacer_login("standard_user", "secret_sauce")

    inventario.agregar_mochila_al_carrito()
    assert inventario.obtener_cantidad_carrito() == 1

    inventario.quitar_mochila_del_carrito()
    assert inventario.obtener_cantidad_carrito() == 0
    logger.info("Carrito actualizado.")


def test_05_flujo_completo_checkout(driver):
    """Login, selección de producto, carrito y confirmación de compra."""
    logger.info("Flujo de compra.")
    login = LoginPage(driver)
    inventario = InventoryPage(driver)
    checkout = CheckoutPage(driver)

    login.abrir()
    login.hacer_login("standard_user", "secret_sauce")

    inventario.agregar_mochila_al_carrito()
    inventario.ir_al_carrito()

    assert checkout.obtener_producto_en_carrito() == "Sauce Labs Backpack"

    checkout.iniciar_checkout()
    checkout.completar_datos_envio("Daniela", "Albarenga", "1236")
    checkout.finalizar_compra()

    confirmacion = checkout.obtener_mensaje_confirmacion()
    logger.info(f"Finalizado.  {confirmacion}")
    assert confirmacion == "Thank you for your order!"