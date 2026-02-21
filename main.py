from functions.agent_selector import select_agent


def show_welcome():
    print("\n" + "=" * 50)
    print("TutorIA - Asistente Inteligente")
    print("Estoy listo para ayudarte a escribir, corregir, aprender y resumir.")
    print("Escribe una opcion del menu para comenzar.")
    print("=" * 50)


def main():
    show_welcome()

    while True:
        select_agent()


if __name__ == "__main__":
    main()
