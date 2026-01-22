"""Importaciones necesarias para la interfaz, imágenes y pedidos HTTP."""


import customtkinter as ctk
from PIL import Image, ImageOps
from config import URL_IMAGEN_POKEMON,URL_POKE_API, URL_SONIDO_POKEMON
from api import obtener_imagen_pkmn, obtener_informacion_pkmn,obtener_sonido_pkmn

class App(ctk.CTk):
    """Clase app"""

    def __init__(self):
        super().__init__()
        self.title("PYkedex")
        self.geometry(self._centrar_pantalla(800,800))
        self.resizable(False,False)
        self.imagenes_ui = self.imagenes_interfaz()
        self.id_pokemon = 1

        ctk.FontManager.load_font("app/assets/PKMN RBYGSC.ttf")

        ### INTERFAZ

        self.fondo_pantalla = ctk.CTkLabel(self,
                                           image=self.imagenes_ui[0])
        self.fondo_pantalla.place(x=0,y=0)

        self.pokedex_frame = ctk.CTkLabel(self,
                                          image=self.imagenes_ui[1])
        self.pokedex_frame.place(x=139, y=140)
        self.titulo = ctk.CTkLabel(self,
                                   image=self.imagenes_ui[2],
                                   text="",
                                   fg_color="#d7bbf2")
        self.titulo.place(x=250,y=20)


        ### IMAGEN

        self.imagen_pokemon = ctk.CTkLabel(self,
                                           width= 300,
                                           height=300,
                                           text="",
                                           fg_color="#ffffff")

        self.imagen_pokemon.place(x=250,y=220)

        ### ETIQUETAS

        self.nombre_pokemon_etiqueta = ctk.CTkLabel(self,
                                                text="",
                                                font=("PKMN RBYGSC", 30),
                                                text_color="#ffffff",
                                                fg_color="#c8a8e8",
                                                compound="center",
                                                anchor="center",
                                                corner_radius=0)
        self.nombre_pokemon_etiqueta.place(x=270,y=170)

        self.id_pokemon_etiqueta = ctk.CTkLabel(self,
                                       text="",
                                       font=("PKMN RBYGSC", 30),
                                        text_color="#ffffff",
                                        fg_color="#c8a8e8")
        self.id_pokemon_etiqueta.place(x=340,y=600)

        self.tipo_pokemon_etiqueta = ctk.CTkLabel(self,
                                       text="",
                                       font=("PKMN RBYGSC", 30),
                                        text_color="#ffffff",
                                        fg_color="#c8a8e8")
        self.tipo_pokemon_etiqueta.place(x=200,y=650)


        self.lupa_etiqueta = ctk.CTkLabel(self,
                                        text="",
                                        width=0,
                                        height=0,
                                        fg_color="#d7bbf2",
                                        image=self.imagenes_ui[11]
                                        )
        self.lupa_etiqueta.place(x=240,y=560)




        ### BOTONES


        self.flecha_derecha = ctk.CTkButton(self,
                                            text="",
                                            image=self.imagenes_ui[3],
                                            width=0,
                                            height=0,
                                            border_width=0,
                                            fg_color="#c8a8e8",
                                            hover_color="#c8a8e8",
                                            command=self.siguiente_pokemon)
        self.flecha_derecha.place(x=700,y=270)
        self.botones_hover(self.flecha_derecha,self.imagenes_ui[3],self.imagenes_ui[4])
        self.flecha_izquierda = ctk.CTkButton(self,
                                            text="",
                                            image=self.imagenes_ui[5],
                                            width=0,
                                            height=0,
                                            border_width=0,
                                            fg_color="#c8a8e8",
                                            hover_color="#c8a8e8",
                                            command=self.volver_atras_pokemon)
        self.flecha_izquierda.place(x=30,y=270)
        self.botones_hover(self.flecha_izquierda,self.imagenes_ui[5],self.imagenes_ui[6])


        self.boton_sonido = ctk.CTkButton(self,
                                          image = self.imagenes_ui[7],
                                          width=0,
                                          height=0,
                                          border_width=0,
                                          text="",
                                          corner_radius=0,
                                          fg_color="#cc58ce",
                                          bg_color="#cc58ce",
                                          hover_color="#9a269c",
                                          command=self.reproducir_sonido
                                          )
        self.boton_sonido.place(x=332,y=717)
        self.botones_hover(self.boton_sonido,self.imagenes_ui[7],self.imagenes_ui[8])

        self.boton_buscar = ctk.CTkButton(self,
                                          image=self.imagenes_ui[9],
                                          width=0,
                                          height=0,
                                          border_width=0,
                                          text="",
                                          corner_radius=0,
                                          fg_color="#cc58ce",
                                          bg_color="#cc58ce",
                                          hover_color="#9a269c",
                                          command=self.buscar_pokemon)

        self.boton_buscar.place(x=520,y=550)
        self.botones_hover(self.boton_buscar,self.imagenes_ui[9],self.imagenes_ui[10])

        ### BUSCADOR
        self.buscador = ctk.CTkEntry(self,
                                     width=230,
                                     corner_radius= 0,
                                     fg_color="#ffffff",
                                     text_color="#ff4f4f",
                                     font=("PKMN RBYGSC", 10),
                                     placeholder_text="SEARCH ID POKEMON",
                                     placeholder_text_color="#907fff"
                                     )
        self.buscador.place(x=280,y= 560)

        self.obtener_imagen()
        self.obtener_informacion()


    def buscar_pokemon(self):
        """Busca el pokemon segun su ID"""
        if not isinstance(int(self.buscador.get()),int):
            return

        self.id_pokemon = self.buscador.get()
        self.buscador.delete(0,ctk.END)
        self.establecer_pokemon()

    def reproducir_sonido(self):
        """Reproduce sonido de pokemon elegido"""
        url = f"{URL_SONIDO_POKEMON}{self.id_pokemon}.ogg"

        obtener_sonido_pkmn(url)

    def volver_atras_pokemon(self):
        """Disminuye el ID del Pokémon y actualiza la imagen y la información mostrada."""

        if self.id_pokemon - 1 < 1 :
            self.flecha_izquierda.configure(state="deactivate")
        else:
            self.id_pokemon -=1
            self.flecha_izquierda.configure(state="activate")

        self.establecer_pokemon()


    def establecer_pokemon(self):
        "Establece los datos del pokemon"
        self.obtener_imagen()
        self.obtener_informacion()


    def siguiente_pokemon(self):
        """Incrementa el ID del Pokémon y actualiza la imagen y la información mostrada."""

        self.id_pokemon +=1
        self.establecer_pokemon()




    def _centrar_pantalla(self,x,y):
        """Calcula la geometría necesaria para centrar la ventana en la pantalla."""

        pantalla_x = self.winfo_screenwidth()
        pantalla_y = self.winfo_screenheight()

        centrar_x = (pantalla_x - x) // 2
        centrar_y = (pantalla_y - y) // 2

        return f"{x}x{y}+{centrar_x}+{centrar_y}"


    def obtener_imagen(self):
        """Obtiene la imagen del pokemon """
        url = f"{URL_IMAGEN_POKEMON}{self.id_pokemon}.png"
        imagen_devuelta = obtener_imagen_pkmn(url)

        self._imagen_pokemon(imagen_devuelta)


    def _imagen_pokemon(self,imagen):
        """Muestra la imagen del pokemon elegido"""
        imagen_pokemon = ctk.CTkImage(imagen,
                              imagen,
                              size=(300,300))
        self.imagen_pokemon.configure(image=imagen_pokemon)

    def obtener_informacion(self):
        """Obtiene informacion del pokemon elegido"""
        url = f"{URL_POKE_API}{self.id_pokemon}"

        obtencion_informacion_pkmn = obtener_informacion_pkmn(url)
        self._exponer_informacion(obtencion_informacion_pkmn)

    def _exponer_informacion(self,datos):
        """Muestra en la interfaz la información obtenida del Pokémon."""

        nombre =  datos[0]
        self.id_pokemon = datos[1]
        tipo = datos[2]
        self.id_pokemon_etiqueta.configure(text=f"ID: {self.id_pokemon}")
        self.nombre_pokemon_etiqueta.configure(text=nombre.upper())
        self.tipo_pokemon_etiqueta.configure(text=f"TYPE: {",".join(tipo)}")

    def imagenes_interfaz(self):
        """Carga y devuelve las imágenes utilizadas en la interfaz."""
        fondo_pantalla_imagen = ctk.CTkImage(Image.open("app/assets/PYkedex_bg.png"),
                                      Image.open("app/assets/PYkedex_bg.png"),
                                      size=(800,800))

        pokedex_frame = ctk.CTkImage(Image.open("app/assets/Pokedex_frame.png"),
                                     Image.open("app/assets/Pokedex_frame.png"),
                                     size=(523,400))

        pykedex_titulo = ctk.CTkImage(Image.open("app/assets/PYkedex_title.png"),
                                      Image.open("app/assets/PYkedex_title.png"),
                                      size=(309,106))


        imagen_flecha_idle = Image.open("app/assets/arrow_idle.png")
        imagen_flecha_hover = Image.open("app/assets/arrow_hover.png")
        imagen_flecha_rotada_idle = ImageOps.mirror(imagen_flecha_idle)
        imagen_flecha_rotada_hover = ImageOps.mirror(imagen_flecha_hover)

        flecha_derecha_idle = ctk.CTkImage(imagen_flecha_idle,
                                   imagen_flecha_idle,
                                   size=(60,115))

        flecha_derecha_hover = ctk.CTkImage(imagen_flecha_hover,
                                   imagen_flecha_hover,
                                   size=(60,115))

        flecha_izquierda_idle = ctk.CTkImage(imagen_flecha_rotada_idle,
                                   imagen_flecha_rotada_idle,
                                   size=(60,115))

        flecha_izquierda_hover = ctk.CTkImage(imagen_flecha_rotada_hover,
                                              imagen_flecha_rotada_hover,
                                              size=(60,115))

        sonido_boton_idle = ctk.CTkImage(Image.open("app/assets/Sound_idle.png"),
                                         Image.open("app/assets/Sound_idle.png"),
                                         size=(136,68))

        sonido_boton_hover = ctk.CTkImage(Image.open("app/assets/Sound_hover.png"),
                                          Image.open("app/assets/Sound_hover.png"),
                                          size=(136,68))

        buscar_boton_idle = ctk.CTkImage(Image.open("app/assets/Search_idle.png"),
                                         Image.open("app/assets/Search_idle.png"),
                                         size=(123,51))

        buscar_boton_hover = ctk.CTkImage(Image.open("app/assets/Search_hover.png"),
                                         Image.open("app/assets/Search_hover.png"),
                                         size=(123,51))

        lupa = ctk.CTkImage(Image.open("app/assets/Lupa.png"),
                            Image.open("app/assets/Lupa.png"),
                            size=(27,28))

        return fondo_pantalla_imagen,pokedex_frame,pykedex_titulo, flecha_derecha_idle, flecha_derecha_hover,flecha_izquierda_idle,flecha_izquierda_hover,sonido_boton_idle,sonido_boton_hover,buscar_boton_idle,buscar_boton_hover,lupa


    def botones_hover(self,btn,idle,hover):
        """Configura el cambio de imagen del botón al presionar y soltar el click."""

        btn.bind("<Button-1>",lambda e: btn.configure(image=hover))
        btn.bind("<ButtonRelease-1>",lambda e: btn.configure(image=idle))
