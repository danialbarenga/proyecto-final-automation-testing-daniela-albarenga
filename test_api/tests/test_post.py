import pytest
from test_api.metodos_http import (
    crear_publicacion,
    eliminar_publicacion,
    obtener_endpoint_inexistente,
    obtener_publicaciones,
)
from test_api.validaciones import validacion
from utils.helpers import logger


def test_obtener_publicaciones():
    logger.info("Obtener publicaciones")
    respuesta = obtener_publicaciones()

    validacion(respuesta, 200)
    assert respuesta.elapsed.total_seconds() < 2

    datos = respuesta.json()
    assert isinstance(datos, dict)
    assert "id" in datos
    assert "title" in datos
    assert "body" in datos
    assert datos["id"] == 1
    assert len(datos["title"]) > 0


def test_crear_publicacion():
    logger.info("Crear publicacion")
    respuesta = crear_publicacion()

    validacion(respuesta, 201)
    datos = respuesta.json()

    assert datos["title"] == "Sauce Labs Remake"
    assert datos["body"] == "This classic Sauce Labs bag is perfect to wear when cozying up to your keyboard to automate a few tests"
    assert datos["userId"] == 11


def test_eliminar_publicacion():
    logger.info("Eliminar publicacion")
    respuesta = eliminar_publicacion()

    validacion(respuesta, 200)
    datos = respuesta.json()
    assert isinstance(datos, dict)


def test_obtener_endpoint_inexistente():
    logger.info("Validar endpoint inexistente")
    respuesta = obtener_endpoint_inexistente()

    validacion(respuesta, 404)