from __future__ import annotations

import flet as ft

from app.state.app_state import AppState


def build_login_view(page: ft.Page, state: AppState, on_submit, on_go_signup) -> ft.View:
    email_field = ft.TextField(label="Email", keyboard_type=ft.KeyboardType.EMAIL)
    password_field = ft.TextField(label="Password", password=True, can_reveal_password=True)
    error_text = ft.Text("", color="#B91C1C")

    def submit(_: ft.ControlEvent) -> None:
        if not email_field.value or not password_field.value:
            error_text.value = "Email y password son obligatorios."
            page.update()
            return
        error_text.value = ""
        on_submit(email_field.value.strip(), password_field.value)

    return ft.View(
        route="/login",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=420,
                bgcolor=ft.Colors.WHITE,
                border_radius=24,
                padding=32,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=18,
                    controls=[
                        ft.Text("FocusBoard", size=30, weight=ft.FontWeight.BOLD),
                        ft.Text("Planifica tu dia con foco", color=ft.Colors.BLUE_GREY_500),
                        email_field,
                        password_field,
                        error_text,
                        ft.FilledButton(
                            "Iniciar sesion",
                            width=360,
                            on_click=submit,
                            disabled=state.loading,
                        ),
                        ft.TextButton("Crear cuenta", on_click=lambda _: on_go_signup()),
                    ],
                ),
            )
        ],
    )
