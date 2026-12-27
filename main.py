import numpy as np
from config import SEED, N_SEEDS_ESPACIAIS, N_REPS_DEMO_POR_SEED
from simulacao import rodar_cenario_aninhado
from visualizacao import (
    plotar_fig1_cenarios,
    plotar_fig2_sobrevivencia,
    plotar_fig3_transicao,
)


def executar_experimentos():
    """Executa os três cenários principais e a análise de sensibilidade aninhada."""
    cenarios = [
        ("isolado", "1. Fragmentos Isolados\n(Matriz hostil + rodovia)"),
        ("corredor", "2. Corredor Ecológico\n(Faixa contínua + rodovia)"),
        ("mosaico_agro", "3. Mosaico Agropecuário\n(Pastagem + lavoura + APPs)"),
    ]

    dados_cenarios = {}
    for chave, _ in cenarios:
        dados_cenarios[chave] = rodar_cenario_aninhado(
            chave,
            fator_perm_agro=5.0,
            n_oncas=250,
            largura_corredor=6,
            n_seeds=N_SEEDS_ESPACIAIS,
            reps_por_seed=N_REPS_DEMO_POR_SEED,
            seed_base=SEED,
        )

    # Análise de sensibilidade (10 sementes espaciais x 30 repetições = 300 por ponto)
    fatores = np.linspace(0.5, 15.0, 12)
    taxas_conect = []
    riscos_ext = []

    for f in fatores:
        res_f = rodar_cenario_aninhado(
            "mosaico_agro",
            fator_perm_agro=f,
            n_oncas=200,
            n_seeds=10,
            reps_por_seed=30,
            seed_base=SEED,
        )
        taxas_conect.append(res_f["taxa_con"] * 100)
        riscos_ext.append(res_f["risco_ext"] * 100)

    return cenarios, dados_cenarios, fatores, taxas_conect, riscos_ext


def imprimir_resumo(cenarios, dados_cenarios):
    """Exibe a tabela resumo (média ± desvio padrão) no terminal."""
    print("\n=== RESUMO DOS RESULTADOS (SIMULAÇÃO ANINHADA) ===")
    for chave, _ in cenarios:
        res = dados_cenarios[chave]
        print(
            f"{chave:15s} | "
            f"Conect.: {res['taxa_con']*100:4.1f} ± {res['taxa_con_dp']*100:3.1f}% | "
            f"Mortal. rodovia: {res['taxa_mort']*100:4.1f} ± {res['taxa_mort_dp']*100:3.1f}% | "
            f"Extinção (50a): {res['risco_ext']*100:4.1f}% | "
            f"Pop. final: {res['media_pop'][-1]:4.1f} ± {res['pop_final_dp']:3.1f}"
        )
    print(
        "\nFiguras guardadas em imagens/: fig1_cenarios_paisagem.png, "
        "fig2_curva_sobrevivencia.png, fig3_transicao_permeabilidade.png"
    )


def main():
    cenarios, dados_cenarios, fatores, taxas_conect, riscos_ext = executar_experimentos()

    plotar_fig1_cenarios(cenarios, dados_cenarios)
    plotar_fig2_sobrevivencia(dados_cenarios)
    plotar_fig3_transicao(fatores, taxas_conect, riscos_ext)
    imprimir_resumo(cenarios, dados_cenarios)


if __name__ == "__main__":
    main()