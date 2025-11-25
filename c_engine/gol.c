#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

void step(uint8_t* grid, uint8_t* next, int W, int H) {
    for (int y = 0; y < H; y++) {
        for (int x = 0; x < W; x++) {

            int idx = y * W + x;
            int alive = 0;

            for (int dy = -1; dy <= 1; dy++) {
                for (int dx = -1; dx <= 1; dx++) {

                    if (dx == 0 && dy == 0)
                        continue;

                    int nx = (x + dx + W) % W;
                    int ny = (y + dy + H) % H;
                    alive += grid[ny * W + nx];
                }
            }

            if (grid[idx] == 1)
                next[idx] = (alive == 2 || alive == 3);
            else
                next[idx] = (alive == 3);
        }
    }
}

void save_state(const char* filename, uint8_t* grid, int size) {
    FILE* f = fopen(filename, "wb");
    fwrite(grid, 1, size, f);
    fclose(f);
}

int main() {

    const int W = 300;
    const int H = 300;
    const int N = W * H;
    const int STEPS = 1000;

    uint8_t* grid = malloc(N);
    uint8_t* next = malloc(N);

    // Random inicial
    for (int i = 0; i < N; i++)
        grid[i] = rand() % 2;

    // Criar estados
    for (int i = 0; i < STEPS; i++) {
        char filename[64];
        sprintf(filename, "data/state_%04d.bin", i);

        save_state(filename, grid, N);
        step(grid, next, W, H);

        uint8_t* tmp = grid;
        grid = next;
        next = tmp;
    }

    free(grid);
    free(next);
    return 0;
}