import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.patches as mpatches
from config import CORES_MAPA
path = "imagens/"

def plotar_fig1_cenarios(cenarios, dados_cenarios, caminho=path + "fig1_cenarios_paisagem.png"):
    """Plota os três mapas 2D lado a lado com trajetórias representativas."""
    cmap = ListedColormap(CORES_MAPA)
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.2), dpi=300)

    for ax, (chave, titulo) in zip(axes, cenarios):
        res = dados_cenarios[chave]
        ax.imshow(res["grid"], cmap=cmap, vmin=0, vmax=5, origin="upper")
        for traj in res["trajs"]:
            ys, xs = zip(*traj)
            ax.plot(xs, ys, color="white", alpha=0.65, linewidth=0.9)

        ax.set_title(
            f"{titulo}\nConectividade: {res['taxa_con']*100:.1f}% | "
            f"Extinção (50a): {res['risco_ext']*100:.1f}%",
            fontsize=10.5,
            fontweight="bold",
        )
        ax.set_xticks([])
        ax.set_yticks([])

    legendas = [
        mpatches.Patch(color=CORES_MAPA[0], label="Habitat nativo / UC (R=1)"),
        mpatches.Patch(color=CORES_MAPA[1], label="Borda / campo (R=50)"),
        mpatches.Patch(color=CORES_MAPA[2], label="Pastagem (R=100)"),
        mpatches.Patch(color=CORES_MAPA[3], label="Mosaico agro (R=500)"),
        mpatches.Patch(color=CORES_MAPA[4], label="Rodovia (risco)"),
        mpatches.Patch(color=CORES_MAPA[5], label="Urbano / barreira"),
    ]
    fig.legend(
        handles=legendas,
        loc="lower center",
        ncol=6,
        fontsize=8.5,
        frameon=False,
        bbox_to_anchor=(0.5, -0.02),
    )
    fig.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.close(fig)



def plotar_fig2_sobrevivencia(dados_cenarios, caminho=path + "fig2_curva_sobrevivencia.png"):
    """Plota a evolução populacional média em 50 anos com cores distintas."""
    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=300)
    anos = np.arange(51)

    estilos = {
        "isolado": ("Fragmentos Isolados", "#b71c1c", "--"),                 # Vermelho
        "corredor": ("Corredor Ecológico Contínuo", "#1b5e20", "-"),          # Verde escuro
        "mosaico_agro": ("Mosaico Agropecuário Permeável", "#1565c0", "-."),  # Azul forte
    }

    for chave, (rotulo, cor, estilo) in estilos.items():
        res = dados_cenarios[chave]
        ax.plot(
            anos,
            res["media_pop"],
            label=f"{rotulo} (extinção: {res['risco_ext']*100:.1f}%)",
            color=cor,
            linestyle=estilo,
            linewidth=2.4,
        )

    ax.set_title("Dinâmica Populacional Média de Onças-Pintadas (50 anos)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Tempo (anos)", fontsize=11)
    ax.set_ylabel("Tamanho médio da população (indivíduos)", fontsize=11)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(fontsize=9.5, frameon=True)
    fig.tight_layout()
    fig.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.close(fig)



def plotar_fig3_transicao(fatores, taxas_conect, riscos_ext, caminho=path + "fig3_transicao_permeabilidade.png"):
    """Plota a transição de fase em dois painéis empilhados (mais fácil de ler)."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.5, 6.2), sharex=True, dpi=300)

    cor_c = "#1b5e20"
    cor_e = "#b71c1c"

    # Painel superior: Conectividade
    ax1.plot(fatores, taxas_conect, marker="o", color=cor_c, linewidth=2.3)
    ax1.set_ylabel("Taxa de conectividade (%)", color=cor_c, fontsize=11)
    ax1.tick_params(axis="y", labelcolor=cor_c)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.set_title("A) Conectividade entre as UCs", fontsize=11, fontweight="bold", loc="left")

    # Painel inferior: Risco de extinção
    ax2.plot(fatores, riscos_ext, marker="s", color=cor_e, linestyle="--", linewidth=2.3)
    ax2.set_xlabel("Fator de permeabilidade do mosaico agropecuário ($f$)", fontsize=11)
    ax2.set_ylabel("Risco de extinção\nem 50 anos (%)", color=cor_e, fontsize=11)
    ax2.tick_params(axis="y", labelcolor=cor_e)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.set_title("B) Risco de extinção em 50 anos", fontsize=11, fontweight="bold", loc="left")

    # Destaque da faixa de transição crítica (f = 2 a f = 6) nos dois painéis
    for ax in (ax1, ax2):
        ax.axvspan(2.0, 6.0, color="gray", alpha=0.15)

    fig.suptitle(
        "Efeito da Permeabilidade do Mosaico Agropecuário na Conectividade e Extinção",
        fontsize=12.5,
        fontweight="bold",
    )
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.close(fig)