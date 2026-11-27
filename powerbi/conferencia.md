# Conferência do painel

Números calculados por `powerbi/conferencia.py`, lendo o CSV direto, sem o Power BI.
IDEB: média simples dos municípios com valor; campos vazios ficam de fora (não contam como zero).
O Power BI mostra uma casa decimal; pequenas diferenças de arredondamento na última casa são esperadas.

## Página 'Ranking das UFs', sem filtro (Brasil)

- Municípios: 5.570 (contagem de linhas)
- IDEB anos iniciais (média): 5,8 (valor exato 5.8229)
- IDEB anos finais (média): 4,8 (valor exato 4.7658)
- Queda iniciais para finais: 1,1 (diferença entre as duas médias)
- Municípios sem IDEB (iniciais): 140 (campos vazios)

- Maior IDEB anos iniciais: CE (6,8); menor: AP (4,2)
- Maior IDEB anos finais: CE (5,6); menor: RR (3,8)

## Página 'Detalhe por UF': tabela 'Indicadores por UF'

| UF | Municípios | População | IDEB iniciais | IDEB finais | Queda | Sem IDEB iniciais | Sem IDEB finais |
|---|---:|---:|---:|---:|---:|---:|---:|
| AC | 22 | 830.018 | 5,1 | 4,3 | 0,8 | 0 | 0 |
| AL | 102 | 3.127.683 | 5,9 | 4,9 | 1,0 | 2 | 2 |
| AM | 62 | 3.941.613 | 4,7 | 4,2 | 0,5 | 0 | 0 |
| AP | 16 | 733.759 | 4,2 | 3,9 | 0,3 | 1 | 3 |
| BA | 417 | 14.141.626 | 4,9 | 4,0 | 1,0 | 5 | 16 |
| CE | 184 | 8.794.957 | 6,8 | 5,6 | 1,2 | 0 | 0 |
| DF | 1 | 2.817.381 | 5,9 | 4,6 | 1,3 | 0 | 0 |
| ES | 78 | 3.833.712 | 6,3 | 5,3 | 1,1 | 0 | 0 |
| GO | 246 | 7.056.495 | 6,3 | 5,5 | 0,8 | 3 | 4 |
| MA | 217 | 6.776.699 | 5,0 | 4,2 | 0,8 | 0 | 1 |
| MG | 853 | 20.539.989 | 6,1 | 4,7 | 1,4 | 20 | 26 |
| MS | 79 | 2.757.013 | 5,3 | 4,6 | 0,7 | 0 | 5 |
| MT | 141 | 3.658.649 | 5,7 | 4,7 | 1,0 | 3 | 5 |
| PA | 144 | 8.120.131 | 4,6 | 4,1 | 0,6 | 1 | 2 |
| PB | 223 | 3.974.687 | 5,3 | 4,3 | 1,0 | 6 | 6 |
| PE | 185 | 9.058.931 | 5,3 | 4,7 | 0,6 | 0 | 0 |
| PI | 224 | 3.271.199 | 5,4 | 4,7 | 0,8 | 2 | 4 |
| PR | 399 | 11.444.380 | 6,6 | 5,4 | 1,1 | 10 | 10 |
| RJ | 92 | 16.055.174 | 5,5 | 4,5 | 1,0 | 0 | 1 |
| RN | 167 | 3.302.729 | 4,8 | 3,8 | 1,0 | 6 | 7 |
| RO | 52 | 1.581.196 | 5,4 | 4,7 | 0,7 | 1 | 0 |
| RR | 15 | 636.707 | 4,6 | 3,8 | 0,8 | 2 | 4 |
| RS | 497 | 10.882.965 | 6,3 | 5,0 | 1,2 | 57 | 34 |
| SC | 295 | 7.610.361 | 6,3 | 4,9 | 1,4 | 14 | 36 |
| SE | 75 | 2.210.004 | 4,7 | 3,9 | 0,8 | 2 | 0 |
| SP | 645 | 44.411.238 | 6,5 | 5,3 | 1,2 | 2 | 19 |
| TO | 139 | 1.511.460 | 4,9 | 4,5 | 0,5 | 3 | 3 |

## Gráfico '15 municípios com menor IDEB', sem filtro: os cinco primeiros

- Manaquiri - AM: IDEB 2,9, distância até 6,0 = 3,1
- Chaves - PA: IDEB 3,0, distância até 6,0 = 3,0
- Melgaço - PA: IDEB 3,1, distância até 6,0 = 2,9
- Itaubal - AP: IDEB 3,2, distância até 6,0 = 2,8
- Santa Rosa do Purus - AC: IDEB 3,3, distância até 6,0 = 2,7
