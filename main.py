"""Entry point for the University Management System."""

import sys


def main() -> int:
    try:
        import customtkinter as ctk
    except ImportError:
        print("CustomTkinter is not installed.")
        print("Run: pip install -r requirements.txt")
        return 1

    from app.ui.welcome_window import WelcomeWindow

    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    app = WelcomeWindow()
    app.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())