from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle
from kivy.metrics import dp, sp
from colors import *

class TabBtn(Button):
    def __init__(self, active=False, **kw):
        super().__init__(**kw)
        self.background_normal=''; self.background_color=(0,0,0,0)
        self._act=active; self.font_size=sp(15); self.bold=True
        self.halign='center'; self.valign='middle'
        self.text_size=(self.width, None)
        self.bind(size=lambda w,_: setattr(w,'text_size',(w.width,None)))
        self._refresh()
        self.bind(pos=self._refresh, size=self._refresh)

    def set_active(self, v):
        self._act=v; self._refresh()

    def _refresh(self, *_):
        self.color = RED if self._act else GRAY_M
        self.canvas.after.clear()
        if self._act:
            with self.canvas.after:
                Color(*RED)
                Rectangle(pos=(self.x, self.y), size=(self.width, dp(2)))

