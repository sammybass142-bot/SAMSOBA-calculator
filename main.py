from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

Window.clearcolor = (0.05, 0.07, 0.1, 1)

class CalculatorApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=12, spacing=12)
        layout.add_widget(Label(text="SAMSOBA CALCULATOR", font_size=30, bold=True, color=(0,1,0.6,1), size_hint_y=0.1))
        self.display = Label(text="0", font_size=48, bold=True, color=(1,1,1,1), halign="right", valign="middle", size_hint_y=0.2)
        self.display.bind(size=self.display.setter("text_size"))
        layout.add_widget(self.display)
        grid = GridLayout(cols=4, spacing=10)
        buttons = ["C","(",")","/","7","8","9","*","4","5","6","-","1","2","3","+","0",".","DEL","="]
        for text in buttons:
            color = (0,0.7,0.4,1) if text == "=" else (0.9,0.2,0.2,1) if text == "C" else (0.12,0.16,0.22,1)
            btn = Button(text=text, font_size=30, bold=True, background_color=color, color=(1,1,1,1))
            btn.bind(on_press=self.press)
            grid.add_widget(btn)
        layout.add_widget(grid)
        return layout

    def press(self, btn):
        text = btn.text
        if text == "C":
            self.display.text = "0"
        elif text == "DEL":
            self.display.text = self.display.text[:-1] or "0"
        elif text == "=":
            try:
                self.display.text = str(eval(self.display.text))
            except:
                self.display.text = "Error"
        else:
            if self.display.text in ["0", "Error"]:
                self.display.text = text
            else:
                self.display.text += text

CalculatorApp().run()
