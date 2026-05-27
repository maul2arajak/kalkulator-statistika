from kivy.uix.boxlayout    import BoxLayout
from kivy.graphics          import Color, Rectangle
from kivy.uix.label         import Label
from kivy.metrics           import dp, sp
from kivy.uix.screenmanager import Screen
from kivy.uix.scrollview    import ScrollView
from kivy.uix.widget        import Widget
from components.CalcButton  import CalcBtn
from components.ResultRow   import ResultRow
from colors                 import *
from functions              import statistik


class ResultsScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._build()

    def _build(self):
        root = BoxLayout(orientation='vertical')

        # Header + tombol kembali
        hdr = BoxLayout(size_hint_y=None, height=dp(50),
                        spacing=dp(10), padding=[dp(10)])
        with hdr.canvas.before:
            Color(*BG2); self._hb = Rectangle()
        hdr.bind(pos=lambda w, _: setattr(self._hb, 'pos',  w.pos),
                 size=lambda w, _: setattr(self._hb, 'size', w.size))

        btn_back = CalcBtn(text='Kembali', kind='back',
                           size_hint_x=None, width=dp(120), font_size=sp(11))
        btn_back.bind(on_release=self._go_back)

        lbl_title = Label(text='HASIL STATISTIK', font_size=sp(14),
                          color=RED, bold=True, halign='left', valign='middle')
        lbl_title.bind(size=lambda w, _: setattr(w, 'text_size', w.size))

        hdr.add_widget(btn_back)
        hdr.add_widget(lbl_title)
        root.add_widget(hdr)

        # Scroll hasil
        self.scroll  = ScrollView()
        self.res_box = BoxLayout(orientation='vertical',
                                 size_hint_y=None, spacing=0)
        self.res_box.bind(minimum_height=self.res_box.setter('height'))
        self._show_empty()
        self.scroll.add_widget(self.res_box)
        root.add_widget(self.scroll)

        self.add_widget(root)

    def _go_back(self, *_):
        self.manager.current = 'stats'

    def _show_empty(self):
        self.res_box.clear_widgets()
        em  = BoxLayout(orientation='vertical',
                        size_hint_y=None, height=dp(240), padding=dp(40))
        em.add_widget(Label(text='Σ', font_size=sp(44), color=GRAY_DD))
        msg = Label(text='Belum ada data',
                    font_size=sp(12), color=GRAY_D,
                    halign='center', line_height=1.7)
        msg.bind(size=lambda w, _: setattr(w, 'text_size', w.size))
        em.add_widget(msg)
        self.res_box.add_widget(em)

    def show_results(self, data):
        self.res_box.clear_widgets()
        hasil = statistik(data)
        for nm, vl in hasil.items():
            self.res_box.add_widget(
                ResultRow(nm, vl, hi=(nm in {'Mean', 'Median'})))
        self.res_box.add_widget(Widget(size_hint_y=None, height=dp(24)))
