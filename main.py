

import flet as ft
import random
from datetime import date


def main(page: ft.Page):

    page.title = "NoelHouse"
    page.bgcolor = "#102C20"
    page.padding = 0
    page.assets_dir = "assets"

    # Colores
    dorado = "#C9A44C"
    crema = "#FFF9ED"
    verde = "#174C37"
    rojo = "#8B1E2D"

    # Titulo y bienvenida
    titulo = ft.Text(
        "NoelHouse",
        size=50,
        color=dorado,
        weight=ft.FontWeight.BOLD
    )

    frase = ft.Text(
        "Where Christmas feels like home.",
        size=20,
        color=crema
    )

    # Regresar al lobby
    def volver_lobby(e):
        page.clean()
        construir_lobby()

    # Christmas Countdown
    def abrir_countdown(e):
        hoy = date.today()
        navidad = date(hoy.year, 12, 25)

        if hoy > navidad:
            navidad = date(hoy.year + 1, 12, 25)

        dias = (navidad - hoy).days

        page.clean()
        page.add(
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Christmas Countdown",
                            size=32,
                            color=dorado,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            f"¡Faltan {dias} días para Navidad!",
                            size=25,
                            color=crema
                        ),
                        ft.Button(
                            "Volver al lobby",
                            on_click=volver_lobby
                        )
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=30
                ),
                bgcolor=verde,
                padding=40,
                border_radius=20,
                alignment=ft.Alignment.CENTER
            )
        )

    # Secret Santa
    def abrir_secret(e):
        page.clean()

        participantes = []

        nombre = ft.TextField(
            label="Nombre del participante",
            width=300
        )

        lista = ft.Column(spacing=8)

        resultado = ft.Text(
            "",
            color=crema,
            size=18
        )

        def agregar_participante(e):
            nuevo = nombre.value.strip()

            if nuevo and nuevo not in participantes:
                participantes.append(nuevo)
                lista.controls.append(
                    ft.Text(nuevo, color=crema, size=18)
                )
                nombre.value = ""
                page.update()

        def realizar_sorteo(e):
            if len(participantes) < 2:
                resultado.value = "Agrega al menos 2 participantes."
            else:
                mezclados = participantes.copy()

                while True:
                    random.shuffle(mezclados)

                    if all(
                        participantes[i] != mezclados[i]
                        for i in range(len(participantes))
                    ):
                        break

                resultado.value = "\n".join(
                    f"{participantes[i]} → {mezclados[i]}"
                    for i in range(len(participantes))
                )

            page.update()

        page.add(
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Secret Santa",
                            size=32,
                            color=dorado,
                            weight=ft.FontWeight.BOLD
                        ),
                        nombre,
                        ft.Button(
                            "Agregar participante",
                            on_click=agregar_participante
                        ),
                        lista,
                        ft.Button(
                            "Realizar sorteo",
                            on_click=realizar_sorteo
                        ),
                        resultado,
                        ft.Button(
                            "Volver al lobby",
                            on_click=volver_lobby
                        )
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                    scroll=ft.ScrollMode.AUTO
                ),
                bgcolor=verde,
                padding=30,
                border_radius=20,
                alignment=ft.Alignment.CENTER
            )
        )

    # Lobby principal
    def construir_lobby():

        botones = ft.Row(
            controls=[
                ft.Button(
                    "Christmas Countdown",
                    on_click=abrir_countdown
                ),
                ft.Button(
                    "Secret Santa",
                    on_click=abrir_secret
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20
        )

        contenido = ft.Column(
            controls=[
                ft.Text(
                    "WELCOME TO",
                    size=20,
                    color=crema
                ),
                titulo,
                frase,
                ft.Text(
                    "A little magic, a lot of memories",
                    size=16,
                    color=crema
                ),
                botones
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=25
        )

        lobby = ft.Container(
            content=contenido,
            bgcolor="#102C20",
            opacity=0.88,
            padding=35,
            border_radius=20,
            width=750,
            height=450,
            alignment=ft.Alignment.CENTER
        )

        page.add(
            ft.Stack(
                controls=[
                    ft.Image(
                        src="sala_navidad.png",
                        width=1100,
                        height=700,
                        fit=ft.BoxFit.COVER
                    ),
                    ft.Container(
                        content=lobby,
                        width=1100,
                        height=700,
                        alignment=ft.Alignment.CENTER
                    )
                ],
                width=1100,
                height=700
            )
        )

    construir_lobby()


ft.run(main)
