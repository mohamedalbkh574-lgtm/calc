
import flet as ft
import ast
import operator

def main(page: ft.Page):
    page.title = "آلة حاسبة"
    page.bgcolor = "#121212"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.END
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 15

    display = ft.TextField(
        value="",
        text_align=ft.TextAlign.RIGHT,
        read_only=True,
        text_size=40,
        color="white",
        bgcolor="#1e1e1e",
        border_color="transparent",
        border_radius=12,
        height=85,
    )

    # العمليات الحسابية المسموح بها
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def calculate(expression):
        expression = expression.replace("×", "*").replace("÷", "/")
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value

            if isinstance(node, ast.BinOp) and type(node.op) in operators:
                left = evaluate(node.left)
                right = evaluate(node.right)
                return operators[type(node.op)](left, right)

            if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
                return operators[type(node.op)](evaluate(node.operand))

            raise ValueError("عملية غير مسموحة")

        return evaluate(tree)

    def on_click(e):
        val = e.control.text

        if val == "C":
            display.value = ""

        elif val == "=":
            try:
                if display.value:
                    result = calculate(display.value)

                    if isinstance(result, float):
                        display.value = str(round(result, 10))
                    else:
                        display.value = str(result)

            except ZeroDivisionError:
                display.value = "لا يمكن القسمة على صفر"

            except Exception:
                display.value = "خطأ"

        else:
            if display.value in ["خطأ", "لا يمكن القسمة على صفر"]:
                display.value = ""

            if val == ".":
                display.value += val
            else:
                display.value += val

        page.update()

    def make_btn(text, color="#2c2c2c"):
        return ft.ElevatedButton(
            text=text,
            bgcolor=color,
            color="white",
            expand=True,
            height=75,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                text_style=ft.TextStyle(
                    size=26,
                    weight=ft.FontWeight.BOLD,
                ),
            ),
            on_click=on_click,
        )

    rows = [
        [
            make_btn("7"),
            make_btn("8"),
            make_btn("9"),
            make_btn("÷", "#ff9500"),
        ],
        [
            make_btn("4"),
            make_btn("5"),
            make_btn("6"),
            make_btn("×", "#ff9500"),
        ],
        [
            make_btn("1"),
            make_btn("2"),
            make_btn("3"),
            make_btn("-", "#ff9500"),
        ],
        [
            make_btn("C", "#d32f2f"),
            make_btn("0"),
            make_btn("=", "#2e7d32"),
            make_btn("+", "#ff9500"),
        ],
    ]

    page.add(display)

    for row in rows:
        page.add(
            ft.Row(
                controls=row,
                spacing=10,
                expand=True,
            )
        )


ft.app(target=main)
