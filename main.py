#!/usr/bin/env python3
"""
Calculadora Kivy para Android
Interface touch-friendly, responsiva, estilo Material Design
"""

from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.utils import platform
from kivy.metrics import dp, sp
from kivy.clock import Clock

# Configurar janela para desenvolvimento no desktop
if platform not in ('android', 'ios'):
    Window.size = (360, 640)
    Window.minimum_width, Window.minimum_height = 320, 500

KV = '''
<CalcButton@Button>:
    font_size: sp(24)
    bold: True
    background_normal: ''
    background_color: 0, 0, 0, 0
    canvas.before:
        Color:
            rgba: self.bg_color if self.state == 'normal' else self.bg_color_down
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(16),]
    on_press: root.dispatch('on_press')
    on_release: root.dispatch('on_release')

<NumberButton@CalcButton>:
    bg_color: 0.2, 0.2, 0.2, 1
    bg_color_down: 0.29, 0.29, 0.29, 1
    color: 1, 1, 1, 1

<OperatorButton@CalcButton>:
    bg_color: 1, 0.58, 0, 1
    bg_color_down: 0.8, 0.46, 0, 1
    color: 1, 1, 1, 1

<FunctionButton@CalcButton>:
    bg_color: 0.65, 0.65, 0.65, 1
    bg_color_down: 0.83, 0.83, 0.83, 1
    color: 0, 0, 0, 1

<ClearButton@CalcButton>:
    bg_color: 1, 0.23, 0.19, 1
    bg_color_down: 0.8, 0.18, 0.15, 1
    color: 1, 1, 1, 1

BoxLayout:
    orientation: 'vertical'
    padding: dp(12)
    spacing: dp(10)
    canvas.before:
        Color:
            rgba: 0.12, 0.12, 0.14, 1
        Rectangle:
            size: self.size
            pos: self.pos

    # Display Area
    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: dp(160)
        padding: dp(8)
        spacing: dp(4)

        # Previous expression
        Label:
            id: prev_display
            text: ''
            font_size: sp(18)
            color: 0.5, 0.5, 0.55, 1
            halign: 'right'
            valign: 'bottom'
            text_size: self.width, None
            size_hint_y: None
            height: dp(36)

        # Current number
        Label:
            id: curr_display
            text: '0'
            font_size: sp(56)
            bold: True
            color: 1, 1, 1, 1
            halign: 'right'
            valign: 'middle'
            text_size: self.width, None
            size_hint_y: None
            height: dp(80)

    # Buttons Grid
    GridLayout:
        id: buttons_grid
        cols: 4
        spacing: dp(8)
        row_default_height: dp(72)
        row_force_default: True

        # Row 0
        ClearButton:
            text: 'C'
            font_size: sp(20)
            on_release: app.clear_all()
        FunctionButton:
            text: '±'
            on_release: app.toggle_sign()
        FunctionButton:
            text: '%'
            on_release: app.percent()
        OperatorButton:
            text: '÷'
            on_release: app.set_operator('÷')

        # Row 1
        NumberButton:
            text: '7'
            on_release: app.add_digit('7')
        NumberButton:
            text: '8'
            on_release: app.add_digit('8')
        NumberButton:
            text: '9'
            on_release: app.add_digit('9')
        OperatorButton:
            text: '×'
            on_release: app.set_operator('×')

        # Row 2
        NumberButton:
            text: '4'
            on_release: app.add_digit('4')
        NumberButton:
            text: '5'
            on_release: app.add_digit('5')
        NumberButton:
            text: '6'
            on_release: app.add_digit('6')
        OperatorButton:
            text: '−'
            on_release: app.set_operator('−')

        # Row 3
        NumberButton:
            text: '1'
            on_release: app.add_digit('1')
        NumberButton:
            text: '2'
            on_release: app.add_digit('2')
        NumberButton:
            text: '3'
            on_release: app.add_digit('3')
        OperatorButton:
            text: '+'
            on_release: app.set_operator('+')

        # Row 4
        NumberButton:
            text: '0'
            on_release: app.add_digit('0')
        NumberButton:
            text: '00'
            on_release: app.add_digit('00')
        NumberButton:
            text: '.'
            on_release: app.add_decimal()
        OperatorButton:
            text: '='
            on_release: app.calculate()
'''


class CalculadoraApp(App):
    def build(self):
        self.title = "Calculadora"
        self.icon = 'icon.png'  # Opcional
        root = Builder.load_string(KV)
        
        # Estado da calculadora
        self.current = "0"
        self.previous = ""
        self.operator = None
        self.new_number = True
        self.just_calculated = False
        
        # Referências aos displays
        self.curr_display = root.ids.curr_display
        self.prev_display = root.ids.prev_display
        
        # Bind teclado (desktop)
        Window.bind(on_key_down=self.on_key_down)
        
        return root

    def on_key_down(self, window, key, scancode, codepoint, modifiers):
        """Suporte a teclado físico no desktop"""
        if key == 27:  # Escape
            self.clear_all()
        elif key == 8:  # Backspace
            self.backspace()
        elif key == 13:  # Enter
            self.calculate()
        elif codepoint in '0123456789':
            self.add_digit(codepoint)
        elif codepoint == '.':
            self.add_decimal()
        elif codepoint in '+-*/':
            op_map = {'+': '+', '-': '−', '*': '×', '/': '÷'}
            self.set_operator(op_map[codepoint])
        return True

    # --- Display Helpers ---
    def update_display(self):
        self.curr_display.text = self.current if self.current else "0"

    def update_prev_display(self):
        if self.previous and self.operator:
            self.prev_display.text = f"{self.previous} {self.operator}"
        else:
            self.prev_display.text = ""

    def format_number(self, num_str):
        """Formata número para exibição (remove .0 desnecessário)"""
        try:
            num = float(num_str)
            if num == int(num):
                return str(int(num))
            return str(num).rstrip('0').rstrip('.')
        except:
            return num_str

    # --- Button Actions ---
    def add_digit(self, digit):
        if self.new_number or self.just_calculated:
            self.current = digit
            self.new_number = False
            self.just_calculated = False
        else:
            if self.current == "0":
                self.current = digit
            else:
                # Limitar tamanho
                if len(self.current) < 15:
                    self.current += digit
        self.update_display()

    def add_decimal(self):
        if self.new_number or self.just_calculated:
            self.current = "0."
            self.new_number = False
            self.just_calculated = False
        elif "." not in self.current:
            self.current += "."
        self.update_display()

    def set_operator(self, op):
        if self.current == "" and self.operator is not None:
            self.operator = op
            self.update_prev_display()
            return

        if self.operator is not None and not self.new_number:
            self.calculate()

        self.operator = op
        self.previous = self.current
        self.new_number = True
        self.just_calculated = False
        self.update_prev_display()

    def calculate(self):
        if self.operator is None or self.previous == "":
            return

        try:
            a = float(self.previous)
            b = float(self.current)

            if self.operator == "+":
                result = a + b
            elif self.operator == "−":
                result = a - b
            elif self.operator == "×":
                result = a * b
            elif self.operator == "÷":
                if b == 0:
                    self.show_error("Não é possível dividir por zero")
                    return
                result = a / b
            else:
                return

            self.current = self.format_number(str(result))
            self.previous = ""
            self.operator = None
            self.new_number = True
            self.just_calculated = True
            self.update_display()
            self.update_prev_display()

        except Exception as e:
            self.show_error("Erro no cálculo")

    def clear_all(self):
        self.current = "0"
        self.previous = ""
        self.operator = None
        self.new_number = True
        self.just_calculated = False
        self.update_display()
        self.update_prev_display()

    def backspace(self):
        if not self.new_number and not self.just_calculated and self.current:
            self.current = self.current[:-1]
            if not self.current:
                self.current = "0"
                self.new_number = True
            self.update_display()

    def toggle_sign(self):
        if self.current and self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
            self.update_display()

    def percent(self):
        if self.current:
            try:
                val = float(self.current) / 100
                self.current = self.format_number(str(val))
                self.update_display()
            except:
                pass

    def show_error(self, msg):
        self.curr_display.text = msg
        self.curr_display.color = (1, 0.3, 0.3, 1)
        Clock.schedule_once(lambda dt: self.reset_after_error(), 1.5)

    def reset_after_error(self):
        self.clear_all()
        self.curr_display.color = (1, 1, 1, 1)


if __name__ == '__main__':
    CalculadoraApp().run()