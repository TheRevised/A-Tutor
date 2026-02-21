from core.openai_client import ask_gpt
from config.settings import TUTOR_PERSONA


def generate_text(topic, system_role=None):
    prompt = f"Escribe un texto claro sobre: {topic}"
    role = system_role or TUTOR_PERSONA
    return ask_gpt(prompt, role)
