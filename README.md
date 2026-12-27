# Conectividade de Onças-Pintadas (*Panthera onca*) em um Autômato Celular Bidimensional

Simulação computacional baseada em **Autômatos Celulares (AC) estocásticos 2D** para avaliar o impacto de diferentes configurações de paisagem sobre a dispersão, conectividade funcional e viabilidade populacional de onças-pintadas (*Panthera onca*) em 50 anos.

Projeto final desenvolvido para a disciplina **Fundamentos de Autômatos Celulares (2026.2)** — Bacharelado em Sistemas de Informação, Universidade Federal Rural de Pernambuco (UFRPE).

---

## 📌 Sobre o Projeto

O modelo representa uma paisagem abstrata de aproximadamente **100 km × 100 km** (grade `100 × 100`, onde cada célula equivale a ~1 km²) com duas Unidades de Conservação (Reserva A e Reserva B) separadas por uma matriz central cortada por uma rodovia vertical.

Os custos relativos de deslocamento (resistência da paisagem) foram parametrizados com base na literatura de telemetria GPS de *Panthera onca* no Corredor de Biodiversidade do Araguaia (Silveira et al., 2026).

### Cenários Avaliados
1. **Fragmentos Isolados:** Matriz hostil/urbana entre as reservas, bloqueando a passagem.
2. **Corredor Ecológico Contínuo:** Faixa estreita de vegetação nativa ligando as duas reservas através de um único ponto sobre a rodovia (*gargalo*).
3. **Mosaico Agropecuário Permeável:** Matriz heterogênea composta por pastagens, lavouras e fragmentos de vegetação nativa/APPs (*stepping stones*), oferecendo múltiplas rotas de dispersão.

---

## 📊 Principais Resultados

Protocolo de **simulação aninhada** (`30` sementes espaciais × `10` repetições populacionais = `300` trajetórias em 50 anos por cenário; valores como média ± desvio padrão):

| Cenário | Conectividade (%) | Mortalidade rodovia (%) | Extinção terminal 50 anos (%) | Pop. final média |
| :--- | :---: | :---: | :---: | :---: |
| **Isolado** | 0,0 ± 0,0 | 0,0 ± 0,0 | 32,3 | 3,1 ± 3,5 |
| **Corredor Contínuo** | 1,7 ± 0,9 | 3,3 ± 1,0 | 14,7 | 5,2 ± 4,6 |
| **Mosaico Agropecuário** | 6,0 ± 2,2 | 12,8 ± 3,1 | 2,7 | 10,9 ± 7,5 |

- **Efeito do gargalo:** No corredor estreito, todo o fluxo é concentrado em um único ponto de interseção com a rodovia, limitando a conectividade a `1,7 ± 0,9%` e reduzindo o risco de extinção para `14,7%`.
- **Mosaico distribuído:** Apesar de aumentar a exposição absoluta à rodovia (`12,8 ± 3,1%`), as múltiplas rotas de dispersão elevam a conectividade para `6,0 ± 2,2%` e reduzem o risco de extinção terminal de `32,3%` (isolado) para `2,7%`.
- **Limiar operacional de permeabilidade:** Entre os fatores `f = 2` e `f = 6`, a conectividade cresce rapidamente e o risco de extinção cai abruptamente de `24%–29%` para próximo de zero.

---

## 🗂️ Estrutura do Repositório

```text
.
├── config.py                  # Constantes, estados, resistências e cores
├── paisagem.py                # Geração dos 3 cenários na grade 100x100
├── simulacao.py               # Autômato celular (dispersão) e modelo populacional (50 anos)
├── visualizacao.py            # Geração das figuras PNG em alta resolução (300 DPI)
├── main.py                    # Execução dos experimentos aninhados e resumo no terminal
├── imagens/                   # Figuras geradas pela simulação (cenários, curvas e sensibilidade)
├── Artigo_AC_Oncas.pdf        # Artigo completo em formato científico
├── prompts.pdf                # Registro integral dos prompts de IA utilizados no projeto
└── README.md                  # Documentação do repositório
