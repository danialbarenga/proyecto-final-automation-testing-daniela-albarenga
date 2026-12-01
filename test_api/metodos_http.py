import requests



URL= 'https://jsonplaceholder.typicode.com/posts'

def obtener_publicaciones():
    return requests.get(f"{URL}/1")



def crear_publicacion():
    datos ={
        "title": "Sauce Labs Remake",
        "body": "This classic Sauce Labs bag is perfect to wear when cozying up to your keyboard to automate a few tests",
        "userId": 11
    }

    respuesta = requests.post(URL,json=datos)


    return respuesta




def eliminar_publicacion():
    return requests.delete(f"{URL}/1")


def obtener_endpoint_inexistente():
    return requests.get(f"{URL}/endpoint_inexistente")