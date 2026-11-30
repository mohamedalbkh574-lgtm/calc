import flet as ft

def main(page: ft.Page):
    page.title = "آلة حاسبة"
    page.bgcolor = "#121212"
    page.vertical_alignment = ft.MainAxisAlignment.END

    display = ft.TextField(
        value="",
        text_align=ft.TextAlign.RIGHT,
        read_only=True,
        text_size=40,
        color="white",
        bgcolor="#1e1e1e",
        border_color="transparent",
    )

    def on_click(e):
        val = e.control.text
        if val == "C":
            display.value = ""
        elif val == "=":
            try:
                expr = display.value.replace("×", "*").replace("÷", "/")
                display.value = str(eval(expr))
            except Exception:
                display.value = "Error"
        else:
            display.value += val
        page.update()

    def make_btn(text, color="#2c2c2c"):
        return ft.ElevatedButton(
            text=text,
            bgcolor=color,
            color="white",
            expand=True,
            height=70,
            style=ft.ButtonStyle(text_style=ft.TextStyle(size=24, weight=ft.FontWeight.BOLD)),
            on_click=on_click,
        )

    rows = [
        [make_btn("7"), make_btn("8"), make_btn("9"), make_btn("÷", "#ff9500")],
        [make_btn("4"), make_btn("5"), make_btn("6"), make_btn("×", "#ff9500")],
        [make_btn("1"), make_btn("2"), make_btn("3"), make_btn("-", "#ff9500")],
        [make_btn("C", "#d32f2f"), make_btn("0"), make_btn("=", "#2e7d32"), make_btn("+", "#ff9500")],
    ]

    page.add(display)
    for r in rows:
        page.add(ft.Row(r, spacing=8))

ft.app(main)
