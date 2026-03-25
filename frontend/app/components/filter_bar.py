from __future__ import annotations

import flet as ft

from app.state.app_state import AppState


def build_filter_bar(state: AppState, on_apply_filters, on_new_task) -> ft.Container:
    return ft.Container(
        bgcolor=ft.Colors.WHITE,
        border_radius=20,
        padding=20,
        content=ft.ResponsiveRow(
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 4},
                    content=ft.Dropdown(
                        label="Estado",
                        value=state.status_filter or "",
                        options=[
                            ft.dropdown.Option("", "Todos"),
                            ft.dropdown.Option("pending", "Pending"),
                            ft.dropdown.Option("in_progress", "In progress"),
                            ft.dropdown.Option("completed", "Completed"),
                        ],
                        on_select=lambda e: on_apply_filters(status=e.control.value, priority=None),
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 4},
                    content=ft.Dropdown(
                        label="Prioridad",
                        value=state.priority_filter or "",
                        options=[
                            ft.dropdown.Option("", "Todas"),
                            ft.dropdown.Option("low", "Low"),
                            ft.dropdown.Option("medium", "Medium"),
                            ft.dropdown.Option("high", "High"),
                        ],
                        on_select=lambda e: on_apply_filters(status=None, priority=e.control.value),
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 4},
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.FilledButton(
                                "Nueva tarea",
                                icon=ft.Icons.ADD_TASK,
                                on_click=lambda _: on_new_task(),
                            )
                        ],
                    ),
                ),
            ]
        ),
    )
