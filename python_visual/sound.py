import numpy as np
import sounddevice as sd
import threading


class LifeSoundtrack:
    def __init__(self):
        self.running = True
        self.base_freq = 120
        self.thread = threading.Thread(target=self.loop)

    def start(self):
        self.thread.start()

    def modulate(self, active):
        self.base_freq = 60 + (active % 200)

    def loop(self):
        while self.running:
            t = np.linspace(0, 0.1, 4410)
            wave = 0.3 * np.sin(2*np.pi*self.base_freq * t)
            sd.play(wave, 44100)
            sd.wait()
