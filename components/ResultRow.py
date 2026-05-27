from kivy.graphics import Color, Rectangle, Line
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from colors import *

class ResultRow(BoxLayout):
    def __init__(self, name, val, hi=False, **kw):
        super().__init__(orientation='horizontal',size_hint_y=None,
                         height=dp(46),padding=[dp(20),0],**kw)
        with self.canvas.before:
            Color(*BG2); self._bg=Rectangle()
        with self.canvas.after:
            Color(*GRAY_DD); self._ln=Line(width=0.6)
        self.bind(pos=self._upd,size=self._upd)
        nl=Label(text=name,font_size=sp(14),color=GRAY_M,halign='left',valign='middle')
        nl.bind(size=lambda w,_:setattr(w,'text_size',w.size))
        vl=Label(text=val,font_size=sp(20 if hi else 15),
                 color=WHITE if hi else GRAY_L,bold=hi,halign='right',valign='middle')
        vl.bind(size=lambda w,_:setattr(w,'text_size',w.size))
        self.add_widget(nl); self.add_widget(vl)
    def _upd(self,*_):
        self._bg.pos=self.pos; self._bg.size=self.size
        self._ln.points=[self.x,self.y,self.x+self.width,self.y]
