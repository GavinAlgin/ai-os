import flet as ft

WINDOW_WIDTH = 520
WINDOW_HEIGHT = 140


def main(page: ft.Page):
    page.title = "Prompt Input"

    # ── Window configuration ─────────────────────────────
    page.window.width = WINDOW_WIDTH
    page.window.height = WINDOW_HEIGHT
    page.window.resizable = False
    page.window.always_on_top = True

    # Remove native title bar
    page.window_title_bar_hidden = True
    page.window_frameless = True

    page.padding = 10
    page.bgcolor = ft.Colors.TRANSPARENT

    # ── Window actions ───────────────────────────────────
    def close_window(e):
        page.window.close()

    def minimize_window(e):
        page.window.minimized = True

    def hide_window(e):
        page.window.visible = False

    # ── Custom title bar ─────────────────────────────────
    title_bar = ft.Container(
        height=36,
        padding=ft.padding.symmetric(horizontal=8),
        bgcolor=ft.Colors.GREY_100,
        border_radius=ft.border_radius.only(top_left=16, top_right=16),
        on_mouse_down=lambda e: page.window.drag(),
        content=ft.Row(
            [
                ft.Text("Prompt Input", size=12, weight=ft.FontWeight.W_500),
                ft.Row(
                    [
                        ft.IconButton(
                            ft.Icons.REMOVE,
                            icon_size=16,
                            tooltip="Minimize",
                            on_click=minimize_window,
                        ),
                        ft.IconButton(
                            ft.Icons.VISIBILITY_OFF,
                            icon_size=16,
                            tooltip="Hide",
                            on_click=hide_window,
                        ),
                        ft.IconButton(
                            ft.Icons.CLOSE,
                            icon_size=16,
                            icon_color=ft.Colors.RED_400,
                            tooltip="Close",
                            on_click=close_window,
                        ),
                    ],
                    spacing=0,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
    )

    # ── Messaging logic ──────────────────────────────────
    def send_message():
        text = prompt_input.value.strip()
        if not text:
            return

        print("Message:", text)
        prompt_input.value = ""
        update_action_icon()
        page.update()

    send_button = ft.IconButton(
        icon=ft.Icons.SEND_ROUNDED,
        icon_color=ft.Colors.BLUE,
        visible=False,
        scale=0.8,
        animate_scale=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        on_click=lambda e: send_message(),
    )

    mic_button = ft.IconButton(
        icon=ft.Icons.MIC_ROUNDED,
        icon_color=ft.Colors.GREY_600,
        scale=1.0,
        animate_scale=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        on_click=lambda e: print("Voice input pressed"),
    )

    def update_action_icon():
        has_text = bool(prompt_input.value.strip())
        mic_button.visible = not has_text
        send_button.visible = has_text
        mic_button.scale = 0.8 if has_text else 1.0
        send_button.scale = 1.0 if has_text else 0.8

    prompt_input = ft.TextField(
        hint_text="Message...",
        multiline=True,
        min_lines=1,
        max_lines=4,
        border_radius=12,
        border_color=ft.Colors.GREY_300,
        focused_border_color=ft.Colors.BLUE,
        content_padding=12,
        expand=True,
        on_change=lambda e: (update_action_icon(), page.update()),
        on_submit=lambda e: send_message(),
    )

    input_container = ft.Container(
        padding=8,
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.border_radius.only(bottom_left=16, bottom_right=16),
        content=ft.Row(
            [
                prompt_input,
                ft.Stack([mic_button, send_button], width=40, height=40),
            ],
            vertical_alignment=ft.CrossAxisAlignment.END,
        ),
    )

    # ── Root layout ──────────────────────────────────────
    page.add(
        ft.Container(
            border_radius=16,
            bgcolor=ft.Colors.WHITE,
            shadow=ft.BoxShadow(
                blur_radius=16,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 4),
            ),
            content=ft.Column(
                spacing=0,
                controls=[title_bar, input_container],
            ),
        )
    )


ft.run(main)
