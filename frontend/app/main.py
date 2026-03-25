from __future__ import annotations

import flet as ft

from app.services.api_client import ApiError, ApiClient
from app.state.app_state import AppState
from app.utils.config import FrontendSettings
from app.utils.notifications import show_error, show_success
from app.views.dashboard_view import build_dashboard_view
from app.views.login_view import build_login_view
from app.views.signup_view import build_signup_view


def main(page: ft.Page) -> None:
    settings = FrontendSettings()
    page.title = "FocusBoard"
    page.window_width = 1200
    page.window_height = 840
    page.padding = 24
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(
        color_scheme_seed=ft.Colors.BLUE_GREY,
        font_family="Aptos",
    )
    page.bgcolor = "#F3F7F8"

    api_client = ApiClient(settings.api_base_url)
    state = AppState(page=page, api_client=api_client, settings=settings)
    state.restore_session()

    def handle_route_change(_: ft.RouteChangeEvent) -> None:
        render_route()

    def go(route: str) -> None:
        if page.route != route:
            page.go(route)
        else:
            render_route()

    def require_auth(route: str) -> None:
        if state.session:
            go(route)
        else:
            go("/login")

    def login_submit(email: str, password: str) -> None:
        state.set_loading(True)
        try:
            state.login(email=email, password=password)
            show_success(page, "Sesion iniciada.")
            go("/app")
        except ApiError as exc:
            show_error(page, exc.message)
        finally:
            state.set_loading(False)

    def signup_submit(display_name: str, email: str, password: str) -> None:
        state.set_loading(True)
        try:
            state.signup(display_name=display_name, email=email, password=password)
            state.login(email=email, password=password)
            show_success(page, "Cuenta creada.")
            go("/app")
        except ApiError as exc:
            show_error(page, exc.message)
        finally:
            state.set_loading(False)

    def logout() -> None:
        state.logout()
        show_success(page, "Sesion cerrada.")
        go("/login")

    def refresh_dashboard() -> None:
        state.set_loading(True)
        try:
            state.load_dashboard_data()
        except ApiError as exc:
            show_error(page, exc.message)
            if exc.status_code == 401:
                logout()
        finally:
            state.set_loading(False)
        render_route()

    def render_route() -> None:
        route = page.route or "/"
        page.views.clear()

        if route == "/":
            require_auth("/app")
            return

        if route == "/login":
            if state.session:
                go("/app")
                return
            page.views.append(build_login_view(page, state, login_submit, lambda: go("/signup")))
            page.update()
            return

        if route == "/signup":
            if state.session:
                go("/app")
                return
            page.views.append(
                build_signup_view(page, state, signup_submit, lambda: go("/login"))
            )
            page.update()
            return

        if route == "/app":
            if not state.session:
                go("/login")
                return
            try:
                if not state.tasks:
                    state.load_dashboard_data()
            except ApiError as exc:
                show_error(page, exc.message)
                if exc.status_code == 401:
                    logout()
                    return
            page.views.append(
                build_dashboard_view(
                    page=page,
                    state=state,
                    on_logout=logout,
                    on_refresh=refresh_dashboard,
                )
            )
            page.update()
            return

        go("/app" if state.session else "/login")

    page.on_route_change = handle_route_change
    render_route()


if __name__ == "__main__":
    ft.run(main)
