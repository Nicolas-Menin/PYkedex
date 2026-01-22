"""Funciones para obtener información y recursos de Pokémon."""

import io
import requests
from PIL import Image
from pygame import mixer

def obtener_imagen_pkmn(url):
    """Realiza un pedido HTTP GET a la URL indicada para obtener la imagen de un Pokémon."""
    pedido = requests.get(url,timeout=5)

    if pedido.status_code == 200:
        imagen = Image.open(io.BytesIO(pedido.content))
        return imagen
    else:
        print("No se ah podido completar el pedido")


def obtener_informacion_pkmn(url):
    """Realiza un pedido HTTP GET a la URL indicada para obtener información de un Pokémon."""
    pedido = requests.get(url,timeout=5)


    if pedido.status_code == 200:
        datos = pedido.json()

        return datos["name"],datos["id"],[t["type"]["name"] for t in datos["types"]]

def obtener_sonido_pkmn(url):
    """Realiza un pedido HTTP GET a la URL indicada para obtener un sonido y reproducirlo."""

    pedido = requests.get(url,timeout=2)


    mixer.init()
    sonido = mixer.Sound(io.BytesIO(pedido.content))

    sonido.play()

