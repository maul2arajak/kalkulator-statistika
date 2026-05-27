"""
SplashScreen.py
Animasi splash screen menggunakan logo PNG.

Urutan animasi:
  0.00s  background muncul
  0.10s  dua ring merah pulse expand+fade ke luar
  0.38s  logo PNG scale-in dari kecil (out_back bounce)
  0.95s  judul slide naik dari bawah (out_cubic)
  1.18s  subtitle fade-in
  1.40s  loading bar merah kiri→kanan (1.3 detik)
  2.85s  seluruh layar fade-out → masuk app
"""

from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout   import FloatLayout
from kivy.uix.label         import Label
from kivy.uix.widget        import Widget
from kivy.uix.image         import Image as KivyImage
from kivy.graphics           import Color, Rectangle, Ellipse, Line
from kivy.core.window        import Window
from kivy.metrics            import dp, sp
from kivy.clock              import Clock
from kivy.animation          import Animation
from kivy.app                import App
from colors import *


class SplashScreen(Screen):

    def __init__(self, **kw):
        super().__init__(**kw)
        self._build()

    def _build(self):
        W  = Window.width
        H  = Window.height
        cx = W / 2
        cy = H * 0.56          # pusat logo

        self._cx = cx
        self._cy = cy
        self._W  = W
        self._H  = H

        fl = FloatLayout()

        # ── background solid ──────────────────────────────────────────────
        with fl.canvas.before:
            Color(*BG)
            Rectangle(pos=(0, 0), size=(W, H))

        # ── ring luar merah (pulse) ───────────────────────────────────────
        s0 = dp(8)
        self.w_ring = Widget(
            size_hint=(None, None), size=(s0, s0),
            pos=(cx - s0/2, cy - s0/2), opacity=0)
        with self.w_ring.canvas:
            self._c1 = Color(0.875, 0.188, 0.188, 0.25)
            self._e1 = Ellipse(pos=self.w_ring.pos, size=self.w_ring.size)
        self.w_ring.bind(
            pos=lambda w, _: setattr(self._e1, 'pos', w.pos),
            size=lambda w, _: setattr(self._e1, 'size', w.size))
        fl.add_widget(self.w_ring)

        # ── ring tengah merah ─────────────────────────────────────────────
        self.w_ring2 = Widget(
            size_hint=(None, None), size=(s0, s0),
            pos=(cx - s0/2, cy - s0/2), opacity=0)
        with self.w_ring2.canvas:
            self._c2 = Color(0.875, 0.188, 0.188, 0.45)
            self._e2 = Ellipse(pos=self.w_ring2.pos, size=self.w_ring2.size)
        self.w_ring2.bind(
            pos=lambda w, _: setattr(self._e2, 'pos', w.pos),
            size=lambda w, _: setattr(self._e2, 'size', w.size))
        fl.add_widget(self.w_ring2)

        # ── logo PNG ──────────────────────────────────────────────────────
        logo_size = dp(148)
        self._logo_target = logo_size
        start_sz = dp(12)                       # mulai sangat kecil
        self.logo = KivyImage(
            source='logo_kalkulator_statistika.png',
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, None),
            size=(start_sz, start_sz),
            pos=(cx - start_sz / 2, cy - start_sz / 2),
            opacity=0)
        fl.add_widget(self.logo)

        # ── judul app ─────────────────────────────────────────────────────
        ty = cy - logo_size / 2 - dp(56)
        self.lbl_title = Label(
            text='Kalkulator Statistik',
            font_size=sp(22), color=WHITE, bold=True,
            size_hint=(None, None), size=(W, dp(36)),
            pos=(0, ty - dp(24)),              # mulai lebih bawah
            opacity=0, halign='center')
        self.lbl_title.bind(size=lambda w, _: setattr(w, 'text_size', w.size))
        fl.add_widget(self.lbl_title)
        self._ty = ty

        # ── subtitle ──────────────────────────────────────────────────────
        self.lbl_sub = Label(
            text='Calculator  ·  Statistics Calculator',
            font_size=sp(11), color=GRAY_M,
            size_hint=(None, None), size=(W, dp(22)),
            pos=(0, ty - dp(30)),
            opacity=0, halign='center')
        self.lbl_sub.bind(size=lambda w, _: setattr(w, 'text_size', w.size))
        fl.add_widget(self.lbl_sub)

        # ── loading bar track ─────────────────────────────────────────────
        bw  = W * 0.60
        bx  = (W - bw) / 2
        by  = H * 0.16

        self.w_track = Widget(
            size_hint=(None, None), size=(bw, dp(3)),
            pos=(bx, by), opacity=0)
        with self.w_track.canvas:
            Color(*GRAY_DD)
            self._tr = Rectangle(pos=(bx, by), size=(bw, dp(3)))
        fl.add_widget(self.w_track)

        # ── loading bar fill (merah) ──────────────────────────────────────
        self.w_bar = Widget(
            size_hint=(None, None), size=(0, dp(3)),
            pos=(bx, by), opacity=0)
        with self.w_bar.canvas:
            Color(*RED)
            self._br = Rectangle(pos=(bx, by), size=(0, dp(3)))
        self.w_bar.bind(
            pos=lambda w, _: setattr(self._br, 'pos', w.pos),
            size=lambda w, _: setattr(self._br, 'size', w.size))
        fl.add_widget(self.w_bar)
        self._bw = bw

        # ── label versi ───────────────────────────────────────────────────
        self.lbl_ver = Label(
            text='v1.0  —  Statistika App',
            font_size=sp(9), color=GRAY_DD,
            size_hint=(None, None), size=(W, dp(18)),
            pos=(0, by - dp(22)),
            opacity=0, halign='center')
        self.lbl_ver.bind(size=lambda w, _: setattr(w, 'text_size', w.size))
        fl.add_widget(self.lbl_ver)

        self.add_widget(fl)
        self._fl = fl

    # ── urutan animasi ────────────────────────────────────────────────────

    def on_enter(self):
        Clock.schedule_once(self._a_rings,  0.10)

    def _a_rings(self, dt):
        """Ring pulse mengembang dan fade."""
        cx, cy = self._cx, self._cy

        sz1 = dp(240)
        self.w_ring.opacity = 1
        (Animation(size=(sz1, sz1), pos=(cx-sz1/2, cy-sz1/2), d=0.70, t='out_expo')
         & Animation(opacity=0, d=0.70)).start(self.w_ring)

        sz2 = dp(170)
        self.w_ring2.opacity = 1
        (Animation(size=(sz2, sz2), pos=(cx-sz2/2, cy-sz2/2), d=0.58, t='out_expo')
         & Animation(opacity=0, d=0.58)).start(self.w_ring2)

        Clock.schedule_once(self._a_logo, 0.28)

    def _a_logo(self, dt):
        """Logo PNG scale-in dengan bounce out_back."""
        cx, cy  = self._cx, self._cy
        ts      = self._logo_target           # target size

        self.logo.opacity = 1
        anim = (
            Animation(size=(ts, ts), pos=(cx - ts/2, cy - ts/2),
                      d=0.65, t='out_back')
            & Animation(opacity=1, d=0.30, t='out_cubic')
        )
        anim.start(self.logo)
        Clock.schedule_once(self._a_title, 0.57)

    def _a_title(self, dt):
        """Judul slide naik dari bawah."""
        ty = self._ty
        (Animation(opacity=1, y=ty, d=0.45, t='out_cubic')).start(self.lbl_title)
        Clock.schedule_once(self._a_sub, 0.22)

    def _a_sub(self, dt):
        """Subtitle + versi fade-in."""
        Animation(opacity=1,   d=0.38).start(self.lbl_sub)
        Animation(opacity=0.5, d=0.50).start(self.lbl_ver)
        Clock.schedule_once(self._a_bar, 0.25)

    def _a_bar(self, dt):
        """Loading bar merah mengisi kiri→kanan."""
        Animation(opacity=1, d=0.20).start(self.w_track)
        Animation(opacity=1, d=0.20).start(self.w_bar)
        anim = Animation(size=(self._bw, dp(3)), d=1.30, t='out_cubic')
        anim.bind(on_complete=lambda *_: Clock.schedule_once(self._a_out, 0.18))
        anim.start(self.w_bar)

    def _a_out(self, dt):
        """Fade-out seluruh layar lalu masuk main app."""
        anim = Animation(opacity=0, d=0.45, t='in_cubic')
        anim.bind(on_complete=lambda *_: App.get_running_app()._launch_main())
        anim.start(self._fl)
