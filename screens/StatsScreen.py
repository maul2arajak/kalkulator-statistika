from kivy.uix.boxlayout import BoxLayout
from kivy.graphics import Color, Rectangle
from kivy.uix.label import Label
from kivy.metrics import dp, sp
from kivy.uix.screenmanager import Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from components.CalcButton import CalcBtn
from kivy.clock import Clock
from colors import *
from functions import parse_data


class StatsScreen(Screen):
    def __init__(self,**kw):
        super().__init__(**kw); self._build()
    def _build(self):
        root=BoxLayout(orientation='vertical')
        inp_box=BoxLayout(orientation='vertical',size_hint_y=None,height=dp(120),
                          padding=[dp(0),dp(0),dp(0),dp(0)],spacing=dp(6))
        with inp_box.canvas.before:
            Color(*BG2); self._ib=Rectangle()
        inp_box.bind(pos=lambda w,_:setattr(self._ib,'pos',w.pos),
                     size=lambda w,_:setattr(self._ib,'size',w.size))
        
        # hdr=BoxLayout(size_hint_y=None,height=dp(18))
        # ll=Label(text='INPUT DATA',font_size=sp(9),color=RED,bold=True,halign='left',valign='middle')
        # ll.bind(size=lambda w,_:setattr(w,'text_size',w.size))
        # lr=Label(text='pisahkan dengan koma atau spasi',font_size=sp(9),color=GRAY_D,halign='right',valign='middle')
        # lr.bind(size=lambda w,_:setattr(w,'text_size',w.size))
        # hdr.add_widget(ll); hdr.add_widget(lr)
        self.txt=TextInput(hint_text='contoh: 11, 33, 5, 6, 7, 8, 9, 1',
                           multiline=True,size_hint_y=sp(25),height=dp(90),
                           background_color=BG2,foreground_color=WHITE,
                           hint_text_color=GRAY_D,cursor_color=(*RED[:3],1),
                           font_size=sp(25),padding=[dp(12),dp(8)])
        # inp_box.add_widget(hdr); 
        inp_box.add_widget(self.txt)
        root.add_widget(inp_box)
         
        grid=GridLayout(cols=4,spacing=dp(20), padding=[dp(18), dp(20)])
        with grid.canvas.before:
            Color(*BG); self._gb=Rectangle()
        grid.bind(pos=lambda w,_:setattr(self._gb,'pos',w.pos),
                  size=lambda w,_:setattr(self._gb,'size',w.size))
        buttons=[
            ('7','num',lambda btn,t='7':self._pad_char(t)),
            ('8','num',lambda btn,t='8':self._pad_char(t)),
            ('9','num',lambda btn,t='9':self._pad_char(t)),
            ('del','del',lambda *_:self._pad_del()),
            ('4','num',lambda btn,t='4':self._pad_char(t)),
            ('5','num',lambda btn,t='5':self._pad_char(t)),
            ('6','num',lambda btn,t='6':self._pad_char(t)),
            ('C','fn',lambda *_:self._reset()),
            ('1','num',lambda btn,t='1':self._pad_char(t)),
            ('2','num',lambda btn,t='2':self._pad_char(t)),
            ('3','num',lambda btn,t='3':self._pad_char(t)),
            ('=','eq',lambda *_:self._hitung()),
            ('00','num',lambda btn,t='00':self._pad_char(t)),
            ('0','num',lambda btn,t='0':self._pad_char(t)),
            ('.','num',lambda btn,t='.':self._pad_char(t)),
            (',','fn',lambda *_:self._pad_char(', ')),
        ]
        for txt,kind,cb in buttons:
            b=CalcBtn(text=txt,kind=kind,font_size=sp(16))
            b.bind(on_release=cb)
            grid.add_widget(b)
        root.add_widget(grid)
        self.add_widget(root)

    def _pad_char(self,c): self.txt.text+=c
    def _pad_del(self):
        if self.txt.text: self.txt.text=self.txt.text[:-1]

    def _hitung(self):
        data=parse_data(self.txt.text)
        if len(data)<2:
            err_label=Label(text='⚠  Masukkan minimal 2 angka valid',font_size=sp(12),color=RED)
            return
        # Navigate to results screen
        results_screen=self.manager.get_screen('results')
        results_screen.show_results(data)
        self.manager.current='results'

    def _reset(self):
        self.txt.text=''