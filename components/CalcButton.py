from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle
from colors import *
from kivy.metrics import sp, dp


class CalcBtn(ButtonBehavior, Label):
    def __init__(self, kind='num', **kw):
        super().__init__(**kw)
        self.halign = 'center'
        self.valign = 'middle'
        self.bind(size=lambda w, _: setattr(w, 'text_size', w.size))

        if kind == 'num':
            bc, fc, fs = BLACK, GRAY_L, sp(32)
        elif kind == 'op':
            bc, fc, fs = BLACK, RED, sp(32)
            self.bold = True
        elif kind == 'eq':
            bc, fc, fs = BLACK, RED, sp(32)
            self.bold = True
        elif kind == 'fn':
            bc, fc, fs = BLACK, RED, sp(32)
            self.bold = True
        elif kind == 'del':
            bc, fc, fs = BLACK, RED, sp(25)
            self.bold = True
        else:
            bc, fc, fs = BLACK, GRAY_L, sp(13)

        self.color = fc
        self.font_size = fs
        self._orig_col = bc
        self._pressed_col = BG3

        with self.canvas.before:
            self._color = Color(*bc)
            self._rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(999)])

        self.bind(pos=lambda w, _: setattr(self._rect, 'pos', w.pos),
                  size=lambda w, _: setattr(self._rect, 'size', w.size))

    def on_press(self):
        try:
            self._color.rgba = self._pressed_col
        except Exception:
            pass

    def on_release(self):
        try:
            self._color.rgba = self._orig_col
        except Exception:
            pass