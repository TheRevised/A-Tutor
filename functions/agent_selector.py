from agents.correction_agent import correct_text
from agents.summarizar_agent import summarize
from agents.teaching_agent import teach_topic
from agents.writing_agent import generate_text
from core.tutor import TutorCore
from utils.validators import validate_menu_option

TUTOR_CORE = TutorCore()
PROFILE_READY = False


def _setup_profile_once():
    global PROFILE_READY
    if PROFILE_READY:
        return

    print("\nAntes de empezar, cuentame un poco para personalizar la sesion.")
    name = input("Como te gustaria que te llame? (opcional): ").strip()
    goal = input("Cual es tu objetivo principal hoy? (opcional): ").strip()
    level = input("Nivel actual (ej. basico/intermedio/avanzado, opcional): ").strip()

    TUTOR_CORE.update_profile(
        name=name or None,
        goal=goal or None,
        level=level or None,
    )
    PROFILE_READY = True


def _run_agent(agent_fn, user_input, agent_role):
    result = TUTOR_CORE.run_agent(agent_fn, user_input, agent_role)
    print(result)


def select_agent():
    _setup_profile_once()

    print("\n=== Tutor Virtual Inteligente ===")
    print("1) Generar texto")
    print("2) Corregir texto")
    print("3) Aprender un tema")
    print("4) Resumir texto")
    print("5) Salir")

    option = input("Selecciona una opcion: ")
    option_result = validate_menu_option(option, {"1", "2", "3", "4", "5"})
    if not option_result.ok:
        print(option_result.error)
        return

    if option_result.cleaned == "1":
        topic = input("Tema: ")
        _run_agent(
            generate_text,
            topic,
            "Eres especialista en redaccion clara y estructurada.",
        )

    elif option_result.cleaned == "2":
        text = input("Texto a corregir: ")
        _run_agent(
            correct_text,
            text,
            "Eres especialista en correccion de ortografia, gramatica y estilo.",
        )

    elif option_result.cleaned == "3":
        topic = input("Tema a explicar: ")
        _run_agent(
            teach_topic,
            topic,
            "Eres especialista en ensenanza paso a paso y ejemplos practicos.",
        )

    elif option_result.cleaned == "4":
        text = input("Texto a resumir: ")
        _run_agent(
            summarize,
            text,
            "Eres especialista en sintesis, resumen y extraccion de ideas clave.",
        )

    elif option_result.cleaned == "5":
        print("Hasta luego")
        raise SystemExit(0)
