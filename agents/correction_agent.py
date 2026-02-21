from core.openai_client import ask_gpt

def _legacy_correct_text(text):
    prompt = f"Corrige gramática, ortografía y estilo:\n\n{text}"
    return ask_gpt(prompt, "Eres un corrector experto.")


def correct_text(text, system_role=None):
    prompt = f"Corrige gramatica, ortografia y estilo:\n\n{text}"
    role = system_role or "Eres un corrector experto en espanol."
    return ask_gpt(prompt, role)
