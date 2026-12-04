def pause(prompt: str = "Press Enter to continue") -> None:
    try:
        input(prompt)
    except EOFError:
        print()
