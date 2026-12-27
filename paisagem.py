import numpy as np
from config import (
    GRID_SIZE,
    SEED,
    HABITAT_NATIVO,
    BORDA_CAMPO,
    PASTAGEM,
    MOSAICO_AGRO,
    RODOVIA,
    URBANO,
)


def criar_paisagem(cenario="isolado", largura_corredor=6, rng=None):
    """Gera a grade 100x100 com duas UCs separadas por uma matriz central."""
    if rng is None:
        rng = np.random.default_rng(SEED)

    grid = np.full((GRID_SIZE, GRID_SIZE), URBANO, dtype=int)

    # Reservas (UCs) A (Oeste) e B (Leste)
    grid[15:85, 5:32] = HABITAT_NATIVO
    grid[15:85, 68:95] = HABITAT_NATIVO

    # Bordas naturais ao redor das reservas
    grid[13:15, 5:32] = BORDA_CAMPO
    grid[85:87, 5:32] = BORDA_CAMPO
    grid[13:15, 68:95] = BORDA_CAMPO
    grid[85:87, 68:95] = BORDA_CAMPO

    if cenario == "isolado":
        grid[:, 49:51] = RODOVIA

    elif cenario == "corredor":
        meio = GRID_SIZE // 2
        y_ini = meio - largura_corredor // 2
        y_fim = meio + largura_corredor // 2
        grid[y_ini:y_fim, 32:68] = HABITAT_NATIVO
        grid[y_ini - 2:y_ini, 32:68] = BORDA_CAMPO
        grid[y_fim:y_fim + 2, 32:68] = BORDA_CAMPO
        grid[:, 49:51] = RODOVIA

    elif cenario == "mosaico_agro":
        matriz_central = grid[:, 32:68]
        sorteio = rng.random(matriz_central.shape)
        matriz_central[sorteio < 0.18] = HABITAT_NATIVO
        matriz_central[(sorteio >= 0.18) & (sorteio < 0.30)] = BORDA_CAMPO
        matriz_central[(sorteio >= 0.30) & (sorteio < 0.65)] = PASTAGEM
        matriz_central[sorteio >= 0.65] = MOSAICO_AGRO
        grid[:, 32:68] = matriz_central
        grid[:, 49:51] = RODOVIA

    else:
        raise ValueError(f"Cenário desconhecido: {cenario}")

    return grid