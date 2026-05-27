from kivy.uix.boxlayout import BoxLayout
from kivy.graphics import Color, Rectangle
from kivy.uix.label import Label
from kivy.metrics import dp, sp
from kivy.uix.screenmanager import Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.widget import Widget
from components.CalcButton import CalcBtn
from colors import *

class CalcScreen(Screen):
    def __init__(self,**kw):
        super().__init__(**kw); self._expr=''; self._val='0'; self._done=False
        self._build()

    def _build(self):
        root=BoxLayout(orientation='vertical')
        disp=BoxLayout(orientation='vertical',size_hint_y=None,height=dp(120),
                       padding=[dp(18),dp(10),dp(18),dp(6)])
        with disp.canvas.before:
            Color(*BG2); self._db=Rectangle()
        disp.bind(pos=lambda w,_:setattr(self._db,'pos',w.pos),
                  size=lambda w,_:setattr(self._db,'size',w.size))
        self.lbl_expr=Label(text='',font_size=sp(12),color=GRAY_D,
                            halign='right',valign='top',size_hint_y=0.3)
        self.lbl_expr.bind(size=lambda w,_:setattr(w,'text_size',w.size))
        self.lbl_val=Label(text='0',font_size=sp(34),color=WHITE,bold=True,
                           halign='right',valign='bottom',size_hint_y=0.7)
        self.lbl_val.bind(size=lambda w,_:setattr(w,'text_size',w.size))
        disp.add_widget(self.lbl_expr); disp.add_widget(self.lbl_val)
        root.add_widget(disp)
        
        sep=Widget(size_hint_y=None,height=dp(1))
        with sep.canvas: Color(*BG3); self._sep=Rectangle()
        sep.bind(pos=lambda w,_:setattr(self._sep,'pos',w.pos),
                 size=lambda w,_:setattr(self._sep,'size',w.size))
        root.add_widget(sep)

        grid=GridLayout(cols=4,spacing=dp(15), padding=[dp(18), dp(20)])
        with grid.canvas.before:
            Color(*BG); self._gb=Rectangle()
        grid.bind(pos=lambda w,_:setattr(self._gb,'pos',w.pos),
                  size=lambda w,_:setattr(self._gb,'size',w.size))
        buttons=[
            ('C','fn'),('%','op'),('del','del'),('÷','op'),
            ('7','num'),('8','num'),('9','num'),('×','op'),
            ('4','num'),('5','num'),('6','num'),('−','op'),
            ('1','num'),('2','num'),('3','num'),('+','op'),
            ('00','num'),('0','num'),('.','num'),('=','eq'),
        ]
        for txt,kind in buttons:
            b=CalcBtn(text=txt,kind=kind)
            b.bind(on_release=lambda btn,t=txt:self._press(t))
            grid.add_widget(b)
        root.add_widget(grid); self.add_widget(root)

    def _press(self,t):
        OPS = ('+','−','×','÷','%')
        if t == 'C':
            self._expr = ''
            self._val = '0'
            self._done = False
        elif t == 'del':
            if self._done or self._val == 'Error':
                self._val = '0'
                self._done = False
            else:
                self._val = self._val[:-1] or '0'
        elif t == '=':
            if not self._done:
                self._eval()
            else:
                self._upd()
            return
        elif t in OPS:
            if self._val == 'Error':
                self._expr = ''
                self._val = '0'
            if self._done:
                self._expr = self._val
                self._done = False
            if self._expr.endswith((' + ', ' − ', ' × ', ' ÷ ', ' % ')):
                self._expr = self._expr[:-3] + ' ' + t + ' '
            else:
                self._expr += self._val + ' ' + t + ' '
            self._val = '0'
        elif t == '.':
            if self._done or self._val == 'Error':
                self._val = '0'
                self._done = False
            if '.' not in self._val:
                self._val += '.'
        else:
            if self._done or self._val == 'Error':
                self._expr = ''
                self._val = t
                self._done = False
            else:
                self._val = t if self._val == '0' else self._val + t
        self._upd()

    def _eval(self):
        if self._val == 'Error':
            self._expr = ''
            self._done = False
            self._upd()
            return

        try:
            expr = (self._expr + self._val).replace('×', '*').replace('÷', '/').replace('−', '-')
            res = round(eval(expr), 10)
            self._expr = (self._expr + self._val).strip() + ' ='
            self._val = str(int(res)) if res == int(res) else str(res)
            self._done = True
        except Exception:
            self._val = 'Error'
            self._expr = ''
            self._done = True
        self._upd()

    def _upd(self):
        self.lbl_expr.text=self._expr; self.lbl_val.text=self._val

