from dataclasses import dataclass
from pathlib import Path
from typing import Callable
import inspect

from utils.helpers import build_session_context, format_cli_error, read_text_file
from utils.validators import ValidationResult, validate_name, validate_user_text


@dataclass
class SessionProfile:
    student_name: str | None = None
    learning_goal: str | None = None
    level: str | None = None
    interaction_count: int = 0


class TutorCore:
    def __init__(self, soul_path: str | Path | None = None):
        default_path = Path(__file__).resolve().parent / "soul.md"
        self.soul_path = Path(soul_path) if soul_path else default_path
        self.profile = SessionProfile()
        self._soul_prompt_cache: str | None = None

    def load_soul_prompt(self) -> str:
        if self._soul_prompt_cache is None:
            default_prompt = "Eres TutorIA, un tutor amable, claro y profesional."
            self._soul_prompt_cache = read_text_file(self.soul_path, default=default_prompt)
        return self._soul_prompt_cache

    def update_profile(self, name=None, goal=None, level=None) -> None:
        if name is not None:
            name_result = validate_name(name)
            if name_result.ok and name_result.cleaned:
                self.profile.student_name = name_result.cleaned

        if goal is not None:
            goal_result = validate_user_text(goal, min_len=2, max_len=120)
            if goal_result.ok and goal_result.cleaned:
                self.profile.learning_goal = goal_result.cleaned

        if level is not None:
            level_result = validate_user_text(level, min_len=2, max_len=40)
            if level_result.ok and level_result.cleaned:
                self.profile.level = level_result.cleaned

    def build_system_role(self, agent_role: str) -> str:
        soul_prompt = self.load_soul_prompt()
        session_context = build_session_context(self.profile)
        return (
            f"{soul_prompt}\n\n"
            f"## Rol especializado activo\n{agent_role}\n\n"
            f"## Contexto de sesion\n{session_context}"
        )

    def prepare_user_text(self, raw_text: str) -> ValidationResult:
        return validate_user_text(raw_text)

    def run_agent(self, agent_fn: Callable[..., str], user_text: str, agent_role: str) -> str:
        validated = self.prepare_user_text(user_text)
        if not validated.ok:
            return format_cli_error(validated.error)

        system_role = self.build_system_role(agent_role)
        self.profile.interaction_count += 1

        try:
            signature = inspect.signature(agent_fn)
            if "system_role" in signature.parameters:
                return agent_fn(validated.cleaned, system_role=system_role)
            return agent_fn(validated.cleaned)
        except Exception as exc:
            return format_cli_error(f"Ocurrio un problema al ejecutar el agente: {exc}")
