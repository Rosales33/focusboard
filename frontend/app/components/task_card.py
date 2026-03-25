from __future__ import annotations

from datetime import date

import flet as ft

from app.state.app_state import TaskItem


def build_task_card(
    task: TaskItem,
    on_toggle_complete,
    on_edit,
    on_delete,
) -> ft.Container:
    due_text = task.due_date.isoformat() if isinstance(task.due_date, date) else "Sin fecha"
    priority_color = {"low": "#0EA5E9", "medium": "#F59E0B", "high": "#DC2626"}[task.priority]
    status_color = {
        "pending": "#64748B",
        "in_progress": "#2563EB",
        "completed": "#059669",
    }[task.status]
    return ft.Container(
        bgcolor=ft.Colors.WHITE,
        border_radius=20,
        padding=18,
        content=ft.Column(
            spacing=12,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text(task.title, size=18, weight=ft.FontWeight.BOLD),
                                ft.Text(task.description or "Sin descripcion", color=ft.Colors.BLUE_GREY_500),
                            ],
                            expand=True,
                        ),
                        ft.Checkbox(
                            value=task.status == "completed",
                            label="Done",
                            on_change=lambda _: on_toggle_complete(task),
                        ),
                    ],
                ),
                ft.Row(
                    wrap=True,
                    spacing=8,
                    controls=[
                        ft.Container(
                            bgcolor=f"{priority_color}20",
                            border_radius=999,
                            padding=ft.padding.symmetric(horizontal=10, vertical=6),
                            content=ft.Text(f"Priority: {task.priority}", color=priority_color),
                        ),
                        ft.Container(
                            bgcolor=f"{status_color}20",
                            border_radius=999,
                            padding=ft.padding.symmetric(horizontal=10, vertical=6),
                            content=ft.Text(f"Status: {task.status}", color=status_color),
                        ),
                        ft.Container(
                            bgcolor="#0F172A10",
                            border_radius=999,
                            padding=ft.padding.symmetric(horizontal=10, vertical=6),
                            content=ft.Text(f"Due: {due_text}", color="#334155"),
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.END,
                    controls=[
                        ft.TextButton("Editar", icon=ft.Icons.EDIT, on_click=lambda _: on_edit(task)),
                        ft.TextButton(
                            "Borrar",
                            icon=ft.Icons.DELETE_OUTLINE,
                            style=ft.ButtonStyle(color="#B91C1C"),
                            on_click=lambda _: on_delete(task),
                        ),
                    ],
                ),
            ],
        ),
    )
