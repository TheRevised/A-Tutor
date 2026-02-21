from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.tutor import SessionProfile


def read_text_file(path: str | Path, default: str = "") -> str:
    file_path = Path(path)
    try:
        if not file_path.exists():
            return default
        return file_path.read_text(encoding="utf-8").strip() or default
    except OSError:
        return default


def format_cli_error(msg: str) -> str:
    cleaned = (msg or "").strip()
    if not cleaned:
        return "[Error] Ocurrio un problema inesperado."
    if cleaned.startswith("[Error]"):
        return cleaned
    return f"[Error] {cleaned}"


def build_session_context(profile: "SessionProfile") -> str:
    details = []

    if profile.student_name:
        details.append(f"Nombre del estudiante: {profile.student_name}")
    if profile.learning_goal:
        details.append(f"Objetivo de aprendizaje: {profile.learning_goal}")
    if profile.level:
        details.append(f"Nivel reportado: {profile.level}")

    details.append(f"Interacciones en esta sesion: {profile.interaction_count}")
    return "\n".join(details)
