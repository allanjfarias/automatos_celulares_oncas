import numpy as np
from config import SEED
from paisagem import criar_paisagem
from simulacao import simular_dispersao, simular_viabilidade
from visualizacao import (
    plotar_fig1_cenarios,
    plotar_fig2_sobrevivencia,
    plotar_fig3_transicao,
)


def executar_experimentos(rng):
    """Roda os três cenários principais e a varredura de permeabilidade."""
    cenarios = [
        ("isolado", "1. Fragmentos Isolados\n(Matriz hostil + rodovia)"),
        ("corredor", "2. Corredor Ecológico\n(Faixa contínua + rodovia)"),
        ("mosaico_agro", "3. Mosaico Agropecuário\n(Pastagem + lavoura + APPs)"),
    ]

    dados_cenarios = {}
    for chave, _ in cenarios:
        grid = criar_paisagem(chave, largura_corredor=6, rng=rng)
        taxa_con, taxa_mort, trajs = simular_dispersao(
            grid, n_oncas=250, fator_perm_agro=5.0, rng=rng
        )
        risco_ext, media_pop = simular_viabilidade(taxa_con, rng=rng)
        dados_cenarios[chave] = {
            "grid": grid,
            "taxa_con": taxa_con,
            "taxa_mort": taxa_mort,
            "risco_ext": risco_ext,
            "media_pop": media_pop,
            "trajs": trajs,
        }

    # Análise de sensibilidade (transição de fase)
    fatores = np.linspace(0.5, 15.0, 12)
    taxas_conect = []
    riscos_ext = []
    grid_mosaico = criar_paisagem("mosaico_agro", rng=rng)

    for f in fatores:
        tc, _, _ = simular_dispersao(grid_mosaico, n_oncas=200, fator_perm_agro=f, rng=rng)
        re, _ = simular_viabilidade(tc, rng=rng)
        taxas_conect.append(tc * 100)
        riscos_ext.append(re * 100)

    return cenarios, dados_cenarios, fatores, taxas_conect, riscos_ext


def imprimir_resumo(cenarios, dados_cenarios):
    """Exibe a tabela resumo no terminal."""
    print("\n=== RESUMO DOS RESULTADOS ===")
    for chave, _ in cenarios:
        res = dados_cenarios[chave]
        print(
            f"{chave:15s} | Conectividade: {res['taxa_con']*100:5.1f}% | "
            f"Mortalidade rodovia: {res['taxa_mort']*100:5.1f}% | "
            f"Extinção (50a): {res['risco_ext']*100:5.1f}% | "
            f"Pop. final média: {res['media_pop'][-1]:.1f}"
        )
    print(
        "\nFiguras salvas: fig1_cenarios_paisagem.png, "
        "fig2_curva_sobrevivencia.png, fig3_transicao_permeabilidade.png"
    )


def main():
    rng = np.random.default_rng(SEED)
    cenarios, dados_cenarios, fatores, taxas_conect, riscos_ext = executar_experimentos(rng)

    plotar_fig1_cenarios(cenarios, dados_cenarios)
    plotar_fig2_sobrevivencia(dados_cenarios)
    plotar_fig3_transicao(fatores, taxas_conect, riscos_ext)
    imprimir_resumo(cenarios, dados_cenarios)


if __name__ == "__main__":
    main()