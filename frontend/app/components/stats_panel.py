from __future__ import annotations

import flet as ft

from app.state.app_state import AppState


def _metric_card(title: str, value: int, accent: str) -> ft.Container:
    return ft.Container(
        bgcolor=ft.Colors.WHITE,
        border_radius=20,
        padding=20,
        col={"xs": 6, "md": 3},
        content=ft.Column(
            spacing=8,
            controls=[
                ft.Text(title, size=13, color=ft.Colors.BLUE_GREY_500),
                ft.Text(str(value), size=30, weight=ft.FontWeight.BOLD, color=accent),
            ],
        ),
    )


def build_stats_panel(state: AppState) -> ft.ResponsiveRow:
    stats = state.stats
    return ft.ResponsiveRow(
        controls=[
            _metric_card("Pendientes", stats.pending_tasks, "#1D4ED8"),
            _metric_card("Vencidas", stats.overdue_tasks, "#DC2626"),
            _metric_card("Completadas hoy", stats.completed_today, "#059669"),
            _metric_card("Activas", stats.active_tasks, "#7C3AED"),
        ]
    )
