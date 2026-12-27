
# Conectividade de Onças-Pintadas (*Panthera onca*) em um Autômato Celular Bidimensional

Simulação computacional baseada em **Autômatos Celulares (AC) estocásticos 2D** para avaliar o impacto de diferentes configurações de paisagem sobre a dispersão, conectividade funcional e viabilidade populacional de onças-pintadas (*Panthera onca*) em 50 anos.

Projeto final desenvolvido para a disciplina **Fundamentos de Autômatos Celulares (2026.2)** — Bacharelado em Sistemas de Informação, Universidade Federal Rural de Pernambuco (UFRPE).

---

## 📌 Sobre o Projeto

O modelo representa uma região de aproximadamente **100 km × 100 km** (grade `100 × 100`, onde cada célula equivale a ~1 km²) com duas Unidades de Conservação (Reserva A e Reserva B) separadas por uma matriz central cortada por uma rodovia vertical.

Os custos relativos de deslocamento (resistência da paisagem) foram parametrizados com base na literatura de telemetria GPS de *Panthera onca* no Corredor de Biodiversidade do Araguaia (Silveira et al., 2026).

### Cenários Avaliados
1. **Fragmentos Isolados:** Matriz hostil/urbana entre as reservas, bloqueando a passagem.
2. **Corredor Ecológico Contínuo:** Faixa estreita de vegetação nativa ligando as duas reservas através de um único ponto sobre a rodovia (*gargalo*).
3. **Mosaico Agropecuário Permeável:** Matriz heterogênea composta por pastagens, lavouras e fragmentos de vegetação nativa/APPs (*stepping stones*), oferecendo múltiplas rotas de dispersão.

---

## 📊 Principais Resultados

| Cenário | Conectividade (%) | Mortalidade rodovia (%) | Extinção em 50 anos (%) | Pop. final média |
| :--- | :---: | :---: | :---: | :---: |
| **Isolado** | 0,0 | 0,0 | 35,3 | 2,9 |
| **Corredor Contínuo** | 1,2 | 2,4 | 18,3 | 5,0 |
| **Mosaico Agropecuário** | 4,4 | 11,2 | 2,3 | 8,8 |

* **Efeito do gargalo:** No corredor estreito, todo o fluxo é concentrado em um único ponto da rodovia, limitando a conectividade a `1,2%`.
* **Mosaico distribuído:** Apesar de aumentar a exposição absoluta à rodovia (`11,2%`), as múltiplas rotas de dispersão elevam a conectividade para `4,4%` e reduzem o risco de extinção de `35,3%` (isolado) para `2,3%`.
* **Transição de fase:** Entre os fatores de permeabilidade `f = 2` e `f = 6`, a conectividade cresce rapidamente e o risco de extinção cai de `~37%` para próximo de zero.

---

## 🗂️ Estrutura do Repositório

```text
.
├── config.py                              # Constantes, estados, resistências e cores
├── paisagem.py                            # Geração dos 3 cenários na grade 100x100
├── simulacao.py                           # Autômato celular (dispersão) e modelo demográfico (50 anos)
├── visualizacao.py                        # Geração das 3 figuras PNG em 300 DPI
├── main.py                                # Execução dos experimentos e resumo no terminal
├── fig1_cenarios_paisagem.png             # Mapas 2D e trajetórias representativas
├── fig2_curva_sobrevivencia.png           # Evolução populacional média em 50 anos
├── fig3_transicao_permeabilidade.png      # Análise de sensibilidade (transição de fase)
├── artigo_oncas.pdf                       # Artigo completo em formato científico
└── PROMPTS_IA.md                          # Registro dos prompts utilizados no desenvolvimento
```

---

## 🚀 Como Executar

### 1. Clone o repositório
```bash
git clone [https://github.com/allanjfarias/automatos-celulares-oncas.git](https://github.com/allanjfarias/automatos-celulares-oncas.git)
cd automatos-celulares-oncas
```

### 2. Crie e ative um ambiente virtual (opcional, mas recomendado)
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install numpy matplotlib
```

### 4. Execute a simulação
```bash
python3 main.py
```

O script exibirá a tabela resumo no terminal e salvará as três figuras em alta resolução (`300 DPI`) na pasta raiz.

---

## 📚 Referências Principais

* **Schiff, J. L. (2008).** *Cellular Automata: A Discrete View of the World*. John Wiley & Sons.
* **Silveira, L. et al. (2026).** Functional connectivity of jaguars across the Araguaia Biodiversity Corridor reveals spatial heterogeneity and restoration priorities. *Research Square* (preprint).
* **Finnegan, S. P. et al. (2021).** Reserve size, dispersal and population viability in wide ranging carnivores: the case of jaguars in Emas National Park, Brazil. *Animal Conservation*, 24, 3–14.
* **Palmeira, F. B. L. et al. (2024).** Jaguar habitat use and behavior in agricultural land. *SSRN* 4841901.
* **da Silva, L. G. et al. (2026).** Collaborative monitoring networks refine jaguar habitat suitability and reveal conservation gaps in the Brazilian Cerrado. *Biological Conservation*, 322, 112051.
* **Fischer, W. A. et al. (2003).** Human transportation network as ecological barrier for wildlife on Brazilian Pantanal-Cerrado corridors. *ICOET Proceedings*, 182–194.

---

## 👤 Autor

**Állan José Farias Ferreira**  
GitHub: [@allanjfarias](https://github.com/allanjfarias)