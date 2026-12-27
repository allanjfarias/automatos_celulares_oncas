import numpy as np

GRID_SIZE = 100          # Grade 100 x 100 (~100 km x 100 km, cada célula ~ 1 km²)
SEED = 42     
N_SEEDS_ESPACIAIS = 30   
N_REPS_DEMO_POR_SEED = 10  

# Estados de uso do solo (Silveira et al., 2026 )
HABITAT_NATIVO = 0       # Floresta/Savana/UC (Resistência = 1)
BORDA_CAMPO = 1          # Borda/Campo natural (Resistência = 50)
PASTAGEM = 2             # Pastagem (Resistência = 100)
MOSAICO_AGRO = 3         # Soja/Cana/Uso misto (Resistência = 500)
RODOVIA = 4              # Rodovia (Resistência = 100 + risco de atropelamento)
URBANO = 5               # Área urbana / barreira rígida (Não-habitat)

RESISTENCIA_BASE = {
    HABITAT_NATIVO: 1.0,
    BORDA_CAMPO: 50.0,
    PASTAGEM: 100.0,
    MOSAICO_AGRO: 500.0,
    RODOVIA: 100.0,
    URBANO: np.inf,
}

VIZINHOS_MOORE = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
]

CORES_MAPA = ["#1b5e20", "#81c784", "#fbc02d", "#e65100", "#424242", "#b71c1c"]