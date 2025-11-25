import numpy as np
import matplotlib.pyplot as plt


class ParticleSystem:
    def __init__(self, maxp=2000):
        self.maxp = maxp

        # atributos das partículas
        self.x = np.zeros(maxp)
        self.y = np.zeros(maxp)
        self.vx = np.zeros(maxp)
        self.vy = np.zeros(maxp)
        self.life = np.zeros(maxp)
        self.color = ["white"] * maxp

        # criar artistas apenas 1 vez
        self.artists = []
        for _ in range(maxp):
            art = plt.Line2D([], [], marker='o', markersize=2, linestyle='None')
            self.artists.append(art)

        self._added_to_axes = False  # para evitar add_line repetido (MUITO importante)

    def spawn_from_mask(self, mask, color):
        ys, xs = np.where(mask)
        if len(xs) == 0:
            return

        # spawn distribuído
        for x0, y0 in zip(xs, ys):
            i = np.random.randint(self.maxp)
            self.x[i] = x0
            self.y[i] = y0
            self.vx[i] = np.random.uniform(-0.3, 0.3)
            self.vy[i] = np.random.uniform(-0.3, 0.3)
            self.life[i] = 1.0
            self.color[i] = color

    def update(self, ax):
        # mover partículas vivas
        alive = self.life > 0
        self.x[alive] += self.vx[alive]
        self.y[alive] += self.vy[alive]

        # dissipação da vida
        self.life[alive] *= 0.94

        # adicionar artistas ao eixo *apenas uma vez*
        if not self._added_to_axes:
            for art in self.artists:
                ax.add_line(art)
            self._added_to_axes = True

        # atualizar artistas
        for i, art in enumerate(self.artists):
            if self.life[i] > 0:
                # proteção contra valores inválidos
                if not np.isfinite(self.x[i]) or not np.isfinite(self.y[i]):
                    continue

                art.set_data([self.x[i]], [self.y[i]])
                art.set_color(self.color[i])
            else:
                art.set_data([], [])