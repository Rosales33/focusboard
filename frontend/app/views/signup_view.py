from __future__ import annotations

import flet as ft

from app.state.app_state import AppState


def build_signup_view(page: ft.Page, state: AppState, on_submit, on_go_login) -> ft.View:
    display_name_field = ft.TextField(label="Display name")
    email_field = ft.TextField(label="Email", keyboard_type=ft.KeyboardType.EMAIL)
    password_field = ft.TextField(label="Password", password=True, can_reveal_password=True)
    error_text = ft.Text("", color="#B91C1C")

    def submit(_: ft.ControlEvent) -> None:
        if not email_field.value or not password_field.value:
            error_text.value = "Email y password son obligatorios."
            page.update()
            return
        if len(password_field.value) < 8:
            error_text.value = "La password debe tener al menos 8 caracteres."
            page.update()
            return
        error_text.value = ""
        on_submit(display_name_field.value.strip(), email_field.value.strip(), password_field.value)

    return ft.View(
        route="/signup",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=460,
                bgcolor=ft.Colors.WHITE,
                border_radius=24,
                padding=32,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=18,
                    controls=[
                        ft.Text("Crear cuenta", size=30, weight=ft.FontWeight.BOLD),
                        ft.Text("Tu espacio diario de foco", color=ft.Colors.BLUE_GREY_500),
                        display_name_field,
                        email_field,
                        password_field,
                        error_text,
                        ft.FilledButton(
                            "Registrarme",
                            width=380,
                            on_click=submit,
                            disabled=state.loading,
                        ),
                        ft.TextButton("Volver al login", on_click=lambda _: on_go_login()),
                    ],
                ),
            )
        ],
    )
