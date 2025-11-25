# Cyber-Fractal Conway Life – Dia 7

Simulação artística do Game of Life com:

- Engine C ultrarrápida
- Animação em Python estilo neon fractal
- Sistema de partículas energéticas
- Trilha sonora procedural
- Estética cyberpunk/galáctica

## Como rodar

### 1. Compile e gere os estados
gcc gol.c -o gol
./gol


### 2. Execute a visualização
cd python_visual
python neon_life.py

## Estrutura
gol.c → engine C
python_visual/*.py → animação e som
data/state_xxxx.bin → quadros gerados