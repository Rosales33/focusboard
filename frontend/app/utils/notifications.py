from __future__ import annotations

import flet as ft


def show_error(page: ft.Page, message: str) -> None:
    page.snack_bar = ft.SnackBar(ft.Text(message), bgcolor="#B91C1C")
    page.snack_bar.open = True
    page.update()


def show_success(page: ft.Page, message: str) -> None:
    page.snack_bar = ft.SnackBar(ft.Text(message), bgcolor="#0F766E")
    page.snack_bar.open = True
    page.update()
