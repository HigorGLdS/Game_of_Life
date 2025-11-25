import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from particles import ParticleSystem
from sound import LifeSoundtrack

plt.style.use("dark_background")

W = H = 300
trail = 0.92

fig = plt.figure(figsize=(7, 7))
ax = plt.axes()
ax.set_axis_off()

neon = np.zeros((H, W))
img = ax.imshow(neon, cmap="plasma", vmin=0, vmax=1)

particles = ParticleSystem()
soundtrack = LifeSoundtrack()
soundtrack.start()


def load_state(i):
    fname = f"../c_engine/data/state_{i:04d}.bin"
    raw = np.fromfile(fname, dtype=np.uint8)
    return raw.reshape((H, W))


def update(i):
    global neon
    grid = load_state(i)

    neon = trail * neon + grid * 1.0
    img.set_data(neon)

    births = grid == 1
    deaths = grid == 0

    particles.spawn_from_mask(births, color="cyan")
    particles.spawn_from_mask(deaths, color="magenta")

    particles.update(ax)

    soundtrack.modulate(grid.sum())

    return [img] + particles.artists


ani = FuncAnimation(fig, update, frames=1000, interval=30, blit=True)
plt.show()
