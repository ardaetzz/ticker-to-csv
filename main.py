import sys


def main():
    args = sys.argv[1:]

    if args:
        mode = args[0].lower().lstrip("-")
    else:
        print("\nSelect mode:")
        print("  1  GUI")
        print("  2  Console")
        choice = input("Choice [1]: ").strip()
        mode = "console" if choice in ("2", "console") else "gui"

    if mode in ("gui", "1"):
        try:
            import tkinter  # noqa: F401
        except ModuleNotFoundError:
            import subprocess, sys as _sys
            py = f"{_sys.version_info.major}.{_sys.version_info.minor}"
            print(f"Tkinter is not installed. Fix with: brew install python-tk@{py}")
            print("Falling back to console mode.\n")
            mode = "console"

    if mode in ("gui", "1"):
        from src.gui import run_gui
        run_gui()
    elif mode in ("console", "2"):
        from src.console import run_console
        run_console()
    else:
        print(f"Unknown mode '{mode}'. Use --gui or --console.")
        sys.exit(1)


if __name__ == "__main__":
    main()
