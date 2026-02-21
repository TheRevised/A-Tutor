from core.openai_client import ask_gpt


def teach_topic(topic, system_role=None):
    prompt = f"Explica de forma sencilla el siguiente tema: {topic}"
    role = system_role or "Eres un tutor academico."
    return ask_gpt(prompt, role)


def _legacy_teach_topic(topic):
    prompt = f"Explica de forma sencilla el siguiente tema: {topic}"
    return ask_gpt(prompt, "Eres un tutor académico.")
