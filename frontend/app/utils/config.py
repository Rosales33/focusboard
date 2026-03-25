from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class FrontendSettings:
    api_base_url: str = os.getenv("FOCUSBOARD_FRONTEND_API_BASE_URL", "http://127.0.0.1:8000")
    session_file: str = os.getenv("FOCUSBOARD_FRONTEND_SESSION_FILE", ".flet/session.json")
