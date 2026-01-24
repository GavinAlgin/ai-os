import flet as ft


def main(page: ft.Page):
    page.title = "Apex Voice UI"
    page.bgcolor = "#FFFFFF"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # =========================
    # Avatar
    # =========================
    avatar = ft.Container(
        width=48,
        height=48,
        border_radius=24,
        gradient=ft.LinearGradient(
            colors=["#E6D9FF", "#C6B7FF"],
            begin=ft.Alignment(-1, -1),
            end=ft.Alignment(1, 1),
        ),
    )

    # =========================
    # Text
    # =========================
    title = ft.Text(
        "Hello, I am Apex, powered by\nAX-Prime technology.",
        size=14,
        weight=ft.FontWeight.BOLD,
        color="#1F1F1F",
    )

    subtitle = ft.Text(
        "I am a highly advanced AI model designed to handle complex\n"
        "data with ease, particularly in the medical field.",
        size=11,
        color="#6B6B6B",
    )

    text_column = ft.Column(
        spacing=4,
        controls=[title, subtitle],
    )

    # =========================
    # Waveform
    # =========================
    waveform = ft.Row(
        spacing=4,
        controls=[
            ft.Container(
                width=3,
                height=h,
                bgcolor="#D8CCFF",
                border_radius=2,
            )
            for h in [6, 10, 14, 8, 16, 12, 18, 10, 14, 6]
        ],
    )

    # =========================
    # Play Button (string icon)
    # =========================
    play_button = ft.Container(
        width=32,
        height=32,
        border_radius=16,
        bgcolor="#7C5CFF",
        content=ft.Icon(
            "play_arrow",   # ✅ works on all Flet versions
            color="white",
            size=18,
        ),
    )

    # =========================
    # Audio Bar
    # =========================
    audio_bar = ft.Container(
        padding=ft.padding.symmetric(horizontal=12, vertical=8),
        border_radius=20,
        bgcolor="#F4F1FF",
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row(
                    spacing=10,
                    controls=[
                        ft.Text("0:44", size=10, color="#6B6B6B"),
                        waveform,
                    ],
                ),
                play_button,
            ],
        ),
    )

    # =========================
    # Card
    # =========================
    card = ft.Container(
        width=420,
        padding=16,
        border_radius=16,
        bgcolor="#FAFAFF",
        shadow=ft.BoxShadow(
            blur_radius=20,
            color="#00000010",
            offset=ft.Offset(0, 6),
        ),
        content=ft.Column(
            spacing=16,
            controls=[
                ft.Row(spacing=12, controls=[avatar, text_column]),
                audio_bar,
            ],
        ),
    )

    page.add(card)


if __name__ == "__main__":
    ft.run(main)
