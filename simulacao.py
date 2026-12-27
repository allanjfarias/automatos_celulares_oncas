import numpy as np
from config import (
    GRID_SIZE,
    SEED,
    PASTAGEM,
    MOSAICO_AGRO,
    RODOVIA,
    URBANO,
    RESISTENCIA_BASE,
    VIZINHOS_MOORE,
)


def calcular_peso_celula(estado, dx, fator_perm_agro=1.0):
    """Calcula a atratividade de uma célula vizinha com base na condutividade."""
    if estado == URBANO:
        return 0.0
    resistencia = RESISTENCIA_BASE[estado]
    if estado in (PASTAGEM, MOSAICO_AGRO):
        resistencia = max(1.0, resistencia / fator_perm_agro)
    condutividade = 1.0 / resistencia
    vies_leste = 1.8 if dx > 0 else (1.0 if dx == 0 else 0.45)
    return condutividade * vies_leste


def simular_dispersao(
    grid,
    n_oncas=250,
    n_passos=250,
    fator_perm_agro=1.0,
    prob_morte_rodovia=0.06,
    rng=None,
):
    """Simula agentes saindo da Reserva A em direção à Reserva B."""
    if rng is None:
        rng = np.random.default_rng(SEED)

    chegaram = 0
    morreram_rodovia = 0
    trajetorias_exemplo = []

    for i in range(n_oncas):
        y = int(rng.integers(18, 82))
        x = int(rng.integers(10, 30))
        traj = [(y, x)]
        viva = True

        for _ in range(n_passos):
            if x >= 68 and 15 <= y < 85:
                chegaram += 1
                break

            opcoes = []
            pesos = []
            for dy, dx in VIZINHOS_MOORE:
                ny, nx = y + dy, x + dx
                if 0 <= ny < GRID_SIZE and 0 <= nx < GRID_SIZE:
                    p = calcular_peso_celula(grid[ny, nx], dx, fator_perm_agro)
                    if p > 0:
                        opcoes.append((ny, nx))
                        pesos.append(p)

            if not opcoes:
                break

            pesos = np.array(pesos, dtype=float)
            pesos /= pesos.sum()
            idx = rng.choice(len(opcoes), p=pesos)
            y, x = opcoes[idx]
            traj.append((y, x))

            if grid[y, x] == RODOVIA and rng.random() < prob_morte_rodovia:
                morreram_rodovia += 1
                viva = False
                break

        if i < 12 and viva:
            trajetorias_exemplo.append(traj)

    return chegaram / n_oncas, morreram_rodovia / n_oncas, trajetorias_exemplo


def simular_viabilidade(
    taxa_conectividade,
    n_pop_inicial=25,
    anos=50,
    repeticoes=300,
    imigracao_max=6.0,
    taxa_crescimento_media=-0.04,
    desvio_crescimento=0.14,
    capacidade_suporte=60,
    rng=None,
):
    """Projeta a população média e o risco de extinção em 50 anos."""
    if rng is None:
        rng = np.random.default_rng(SEED)

    extincoes = 0
    trajetorias_pop = np.zeros((repeticoes, anos + 1))

    for r in range(repeticoes):
        pop = n_pop_inicial
        trajetorias_pop[r, 0] = pop
        for t in range(1, anos + 1):
            if pop <= 1:
                pop = 0
                trajetorias_pop[r, t:] = 0
                break
            variacao = rng.normal(loc=taxa_crescimento_media, scale=desvio_crescimento)
            imigrantes = rng.poisson(imigracao_max * taxa_conectividade)
            pop = int(max(0, round(pop * (1 + variacao) + imigrantes)))
            pop = min(pop, capacidade_suporte)
            trajetorias_pop[r, t] = pop

        if pop < 2:
            extincoes += 1

    return extincoes / repeticoes, trajetorias_pop.mean(axis=0)