"""Emulador de DS sin pantalla (py-desmume) para probar la ROM de HeartGold y grabar vídeos.

    from emu import Emu
    e = Emu("build/heartgold.us/pokeheartgold.us.nds")
    e.pulsa("A"); e.espera(60); e.foto("x.png")
Cada cuadro se puede guardar (grabar=True) para montar un vídeo con ffmpeg.
"""
import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
from desmume.emulator import DeSmuME
from desmume.controls import Keys, keymask

TECLAS = {k: getattr(Keys, "KEY_" + k) for k in
          ("A", "B", "X", "Y", "L", "R", "START", "SELECT", "UP", "DOWN", "LEFT", "RIGHT")}


class Emu:
    def __init__(self, rom, grabar_en=None):
        self.e = DeSmuME()
        self.e.open(rom)
        self.e.volume_set(0)
        self.cuadro = 0
        self.grabar_en = grabar_en
        self.n_grab = 0
        if grabar_en:
            os.makedirs(grabar_en, exist_ok=True)

    def paso(self):
        self.e.cycle(with_joystick=False)
        self.cuadro += 1
        if self.grabar_en:
            self.e.screenshot().save(os.path.join(self.grabar_en, "%05d.png" % self.n_grab))
            self.n_grab += 1

    def espera(self, n):
        for _ in range(n):
            self.paso()

    def mantiene(self, tecla, n):
        k = keymask(TECLAS[tecla])
        self.e.input.keypad_add_key(k)
        self.espera(n)
        self.e.input.keypad_rm_key(k)

    def pulsa(self, tecla, n=6, despues=10):
        self.mantiene(tecla, n)
        self.espera(despues)

    def toca(self, x, y, n=6, despues=10):
        """Toca la pantalla de abajo (coordenadas 0-255, 0-191)."""
        self.e.input.touch_set_pos(x, y)
        self.espera(n)
        self.e.input.touch_release()
        self.espera(despues)

    def foto(self, ruta=None):
        im = self.e.screenshot()
        if ruta:
            im.save(ruta)
        return im

    def guarda_estado(self, ruta):
        self.e.savestate.save_file(ruta)

    def carga_estado(self, ruta):
        self.e.savestate.load_file(ruta)
