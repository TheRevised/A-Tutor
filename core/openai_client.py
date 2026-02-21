import os
import time

from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, NotFoundError, OpenAI, RateLimitError

from config.settings import (
    API_MAX_RETRIES,
    API_RETRY_BACKOFF_SECONDS,
    API_TIMEOUT_SECONDS,
    DEFAULT_MODEL,
)

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


def ask_gpt(prompt, system_role="Eres un asistente util"):
    if client is None:
        return "[Error] OPENAI_API_KEY no configurada. Revisa tu archivo .env."

    model = os.getenv("OPENAI_MODEL", DEFAULT_MODEL)
    max_attempts = API_MAX_RETRIES + 1

    for attempt in range(max_attempts):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_role},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
                timeout=API_TIMEOUT_SECONDS,
            )
            content = response.choices[0].message.content
            if not content:
                return "[Error] El modelo no devolvio contenido."
            return content
        except NotFoundError:
            return f"[Error] El modelo '{model}' no existe o no esta disponible en tu cuenta."
        except AuthenticationError:
            return "[Error] API key invalida o faltante. Revisa OPENAI_API_KEY."
        except (RateLimitError, APIConnectionError) as exc:
            if attempt < max_attempts - 1:
                sleep_seconds = API_RETRY_BACKOFF_SECONDS * (attempt + 1)
                time.sleep(sleep_seconds)
                continue

            if isinstance(exc, RateLimitError):
                return "[Error] Cuota o saldo insuficiente en OpenAI (429). Revisa billing/usage."
            return "[Error] No se pudo conectar con OpenAI. Revisa tu conexion a internet."
        except Exception as exc:
            return f"[Error] Fallo inesperado al consultar OpenAI: {exc}"
