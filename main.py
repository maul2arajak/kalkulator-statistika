import os
os.environ['KIVY_NO_ENV_CONFIG'] = '1'
os.environ['KIVY_NO_CONSOLELOG'] = '1'

from kivy.config import Config
Config.set('graphics', 'width',  '400')
Config.set('graphics', 'height', '600')
Config.set('graphics', 'resizable', False)

from kivy.app               import App
from kivy.uix.screenmanager import ScreenManager, Screen, NoTransition
from kivy.uix.boxlayout     import BoxLayout
from kivy.graphics           import Color, Rectangle
from kivy.core.window        import Window
from kivy.metrics            import dp

from components.TabButton       import TabBtn
from screens.SplashScreen       import SplashScreen
from screens.CalcScreen         import CalcScreen
from screens.StatsScreen        import StatsScreen
from screens.ResultsScreen      import ResultsScreen
from colors import *

Window.clearcolor = BG


class StatApp(App):
    def build(self):
        self.title = 'Kalkulator Statistik Deskriptif'

        # Root ScreenManager: splash dulu → main
        self.root_sm = ScreenManager(transition=NoTransition())
        self.root_sm.add_widget(SplashScreen(name='splash'))
        return self.root_sm

    def _launch_main(self):
        """Dipanggil SplashScreen setelah animasi selesai."""
        main = Screen(name='main')
        main.add_widget(self._build_main_ui())
        self.root_sm.add_widget(main)
        self.root_sm.current = 'main'

    def _build_main_ui(self):
        root = BoxLayout(orientation='vertical')
        with root.canvas.before:
            Color(*BG); self._rb = Rectangle()
        root.bind(
            pos=lambda w, _: setattr(self._rb, 'pos', w.pos),
            size=lambda w, _: setattr(self._rb, 'size', w.size))

        # ── tab bar ───────────────────────────────────────────────────────
        tbar = BoxLayout(size_hint_y=None, height=dp(60), spacing=0)
        with tbar.canvas.before:
            Color(*BG); Rectangle(pos=tbar.pos, size=tbar.size)
        with tbar.canvas.after:
            Color(*BG3); self._tl = Rectangle(size=(Window.width, dp(1)))
        tbar.bind(pos=self._upd_tl, size=self._upd_tl)

        # Perubahan: "Exchange Rate" → "Statistics Calculator"
        self.t_calc  = TabBtn(text='Calculator',            active=True)
        self.t_stats = TabBtn(text='Statistics Calculator', active=False)

        self.t_calc .bind(on_release=lambda *_: self._sw('calc'))
        self.t_stats.bind(on_release=lambda *_: self._sw('stats'))

        tbar.add_widget(self.t_calc)
        tbar.add_widget(self.t_stats)
        root.add_widget(tbar)

        # ── screen manager ────────────────────────────────────────────────
        self.sm = ScreenManager(transition=NoTransition())
        self.sm.add_widget(CalcScreen(name='calc'))
        self.sm.add_widget(StatsScreen(name='stats'))
        self.sm.add_widget(ResultsScreen(name='results'))
        root.add_widget(self.sm)
        return root

    def _upd_tl(self, w, *_):
        self._tl.pos = (w.x, w.y)
        self._tl.size = (w.width, dp(1))

    def _sw(self, name):
        self.sm.current = name
        for t, n in [(self.t_calc, 'calc'), (self.t_stats, 'stats')]:
            t.set_active(n == name)


if __name__ == '__main__':
    StatApp().run()
