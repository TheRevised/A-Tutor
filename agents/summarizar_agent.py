from core.openai_client import ask_gpt


def summarize(text, system_role=None):
    prompt = f"Resume el siguiente texto de forma clara:\n\n{text}"
    role = system_role or "Eres experto en sintesis de informacion."
    return ask_gpt(prompt, role)


def _legacy_summarize(text):
    prompt = f"Resume el siguiente texto de forma clara:\n\n{text}"
    return ask_gpt(prompt, "Eres experto en síntesis de información.")
