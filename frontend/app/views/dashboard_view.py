from __future__ import annotations

import flet as ft

from app.components.filter_bar import build_filter_bar
from app.components.stats_panel import build_stats_panel
from app.components.task_card import build_task_card
from app.components.task_form_dialog import TaskFormDialog
from app.services.api_client import ApiError
from app.state.app_state import AppState, TaskItem
from app.utils.notifications import show_error, show_success


def build_dashboard_view(
    page: ft.Page,
    state: AppState,
    on_logout,
    on_refresh,
) -> ft.View:
    def open_task_dialog(task: TaskItem | None = None) -> None:
        dialog = TaskFormDialog(page, task, submit_task_form)
        page.show_dialog(dialog)

    def submit_task_form(payload: dict, task: TaskItem | None) -> None:
        try:
            if task:
                state.update_task(task.id, payload)
                show_success(page, "Tarea actualizada.")
            else:
                state.create_task(payload)
                show_success(page, "Tarea creada.")
            on_refresh()
        except ApiError as exc:
            show_error(page, exc.message)

    def delete_task(task: TaskItem) -> None:
        def confirm(_: ft.ControlEvent) -> None:
            page.pop_dialog()
            try:
                state.delete_task(task.id)
                show_success(page, "Tarea eliminada.")
                on_refresh()
            except ApiError as exc:
                show_error(page, exc.message)
            page.update()

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Eliminar tarea"),
            content=ft.Text(f"Se borrara '{task.title}'. Esta accion no se puede deshacer."),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: close_dialog(e)),
                ft.FilledButton("Eliminar", on_click=confirm),
            ],
        )

        def close_dialog(_: ft.ControlEvent) -> None:
            page.pop_dialog()
            page.update()

        page.show_dialog(dialog)

    def toggle_complete(task: TaskItem) -> None:
        try:
            state.toggle_task_completion(task)
            show_success(page, "Estado actualizado.")
            on_refresh()
        except ApiError as exc:
            show_error(page, exc.message)

    def apply_filters(status: str | None, priority: str | None) -> None:
        try:
            state.apply_filters(status=status, priority=priority)
            on_refresh()
        except ApiError as exc:
            show_error(page, exc.message)

    task_controls = (
        [
            build_task_card(task, toggle_complete, open_task_dialog, delete_task)
            for task in state.tasks
        ]
        if state.tasks
        else [
            ft.Container(
                bgcolor=ft.Colors.WHITE,
                border_radius=20,
                padding=24,
                content=ft.Text("No hay tareas para los filtros seleccionados."),
            )
        ]
    )

    return ft.View(
        route="/app",
        bgcolor="#F3F7F8",
        controls=[
            ft.Container(
                content=ft.Column(
                    spacing=20,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Column(
                                    spacing=4,
                                    controls=[
                                        ft.Text("FocusBoard", size=34, weight=ft.FontWeight.BOLD),
                                        ft.Text(
                                            f"Hola, {state.session.user.get('display_name') or state.session.user['email']}",
                                            color=ft.Colors.BLUE_GREY_600,
                                        ),
                                    ],
                                ),
                                ft.Row(
                                    controls=[
                                        ft.OutlinedButton(
                                            "Recargar",
                                            icon=ft.Icons.REFRESH,
                                            on_click=lambda _: on_refresh(),
                                        ),
                                        ft.TextButton(
                                            "Cerrar sesion",
                                            icon=ft.Icons.LOGOUT,
                                            on_click=lambda _: on_logout(),
                                        ),
                                    ]
                                ),
                            ],
                        ),
                        build_stats_panel(state),
                        build_filter_bar(state, apply_filters, lambda: open_task_dialog()),
                        ft.Column(spacing=14, controls=task_controls),
                    ],
                )
            )
        ],
    )
