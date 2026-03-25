from __future__ import annotations

from datetime import date

import flet as ft

from app.state.app_state import TaskItem


class TaskFormDialog(ft.AlertDialog):
    def __init__(self, page: ft.Page, task: TaskItem | None, on_submit) -> None:
        self.host_page = page
        self.task = task
        self.on_submit = on_submit
        self.title_field = ft.TextField(
            label="Titulo",
            value=task.title if task else "",
            autofocus=True,
        )
        self.description_field = ft.TextField(
            label="Descripcion",
            multiline=True,
            min_lines=3,
            max_lines=5,
            value=task.description if task else "",
        )
        self.priority_field = ft.Dropdown(
            label="Prioridad",
            value=task.priority if task else "medium",
            options=[
                ft.dropdown.Option("low"),
                ft.dropdown.Option("medium"),
                ft.dropdown.Option("high"),
            ],
        )
        self.status_field = ft.Dropdown(
            label="Estado",
            value=task.status if task else "pending",
            options=[
                ft.dropdown.Option("pending"),
                ft.dropdown.Option("in_progress"),
                ft.dropdown.Option("completed"),
            ],
        )
        self.due_date_field = ft.TextField(
            label="Fecha limite (YYYY-MM-DD)",
            value=task.due_date.isoformat() if task and task.due_date else "",
        )
        self.error_text = ft.Text("", color="#B91C1C")
        super().__init__(
            modal=True,
            title=ft.Text("Editar tarea" if task else "Nueva tarea"),
            content=ft.Container(
                width=420,
                content=ft.Column(
                    tight=True,
                    controls=[
                        self.title_field,
                        self.description_field,
                        self.priority_field,
                        self.status_field,
                        self.due_date_field,
                        self.error_text,
                    ],
                ),
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=self.close),
                ft.FilledButton("Guardar", on_click=self.submit),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

    def close(self, _: ft.ControlEvent | None = None) -> None:
        self.host_page.pop_dialog()
        self.host_page.update()

    def submit(self, _: ft.ControlEvent) -> None:
        due_date_value = self.due_date_field.value.strip()
        parsed_due_date = None
        if due_date_value:
            try:
                parsed_due_date = date.fromisoformat(due_date_value)
            except ValueError:
                self.error_text.value = "La fecha debe seguir el formato YYYY-MM-DD."
                self.host_page.update()
                return

        title = self.title_field.value.strip()
        if not title:
            self.error_text.value = "El titulo es obligatorio."
            self.host_page.update()
            return

        payload = {
            "title": title,
            "description": self.description_field.value.strip() or None,
            "priority": self.priority_field.value,
            "status": self.status_field.value,
            "due_date": parsed_due_date.isoformat() if parsed_due_date else None,
        }
        self.on_submit(payload, self.task)
        self.close()
