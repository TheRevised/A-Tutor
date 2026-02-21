from dataclasses import dataclass

from utils.text_processing import sanitize_for_prompt


@dataclass
class ValidationResult:
    ok: bool
    cleaned: str = ""
    error: str = ""


def _ok(cleaned: str) -> ValidationResult:
    return ValidationResult(ok=True, cleaned=cleaned, error="")


def _error(message: str, cleaned: str = "") -> ValidationResult:
    return ValidationResult(ok=False, cleaned=cleaned, error=message)


def validate_menu_option(option: str, allowed: set[str]) -> ValidationResult:
    cleaned = sanitize_for_prompt(option, max_len=4)
    if cleaned in allowed:
        return _ok(cleaned)
    return _error("Opcion invalida. Selecciona una opcion del menu.", cleaned)


def validate_user_text(text: str, min_len: int = 2, max_len: int = 3000) -> ValidationResult:
    cleaned = sanitize_for_prompt(text, max_len=max_len)
    if not cleaned:
        return _error("La entrada esta vacia. Escribe un texto antes de continuar.")
    if len(cleaned) < min_len:
        return _error(f"La entrada es muy corta. Debe tener al menos {min_len} caracteres.", cleaned)
    return _ok(cleaned)


def validate_name(name: str, max_len: int = 40) -> ValidationResult:
    cleaned = sanitize_for_prompt(name, max_len=max_len)
    if not cleaned:
        return _error("Nombre vacio.")
    if len(cleaned) > max_len:
        return _error(f"Nombre demasiado largo. Maximo {max_len} caracteres.", cleaned)
    return _ok(cleaned)
