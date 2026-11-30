from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class CalculatorApp(App):
    def build(self):
        self.operators = ['/', '*', '+', '-']
        self.last_was_operator = None
        self.last_button = None

        main_layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        self.solution = TextInput(
            multiline=False, readonly=True, halign="right", font_size=55,
            background_color=(0.1, 0.1, 0.1, 1), foreground_color=(1, 1, 1, 1),
            size_hint=(1, 0.25)
        )
        main_layout.add_widget(self.solution)

        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+'],
        ]

        grid = GridLayout(cols=4, spacing=8)
        for row in buttons:
            for label in row:
                btn_color = (1, 0.58, 0, 1) if label in self.operators else (0.2, 0.2, 0.2, 1)
                if label == 'C': btn_color = (0.8, 0.2, 0.2, 1)
                if label == '=': btn_color = (0.2, 0.7, 0.3, 1)

                button = Button(
                    text=label, pos_hint={"center_x": 0.5, "center_y": 0.5},
                    font_size=32, background_normal='', background_color=btn_color
                )
                button.bind(on_press=self.on_button_press)
                grid.add_widget(button)

        main_layout.add_widget(grid)
        return main_layout

    def on_button_press(self, instance):
        current = self.solution.text
        button_text = instance.text

        if button_text == 'C':
            self.solution.text = ""
        elif button_text == '=':
            try:
                self.solution.text = str(eval(current))
            except Exception:
                self.solution.text = "Error"
        else:
            if current and (self.last_was_operator and button_text in self.operators):
                return
            elif current == "" and button_text in self.operators:
                return
            self.solution.text = current + button_text

        self.last_button = button_text
        self.last_was_operator = self.last_button in self.operators

if __name__ == "__main__":
    CalculatorApp().run()
