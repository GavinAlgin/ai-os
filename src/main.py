# Entry Point 
import flet as ft
from userinterface import build_ui


def main(page: ft.Page):
    build_ui(page)


if __name__ == "__main__":
    ft.run(main)
    

# python -m venv venv
# run the project (flet run)
