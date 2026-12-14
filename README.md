# 🚍 Análise de Dados: Transporte Público

> Projeto de estudo com **dados fictícios**, simulando a análise de uma empresa de transporte público.

## 📌 Contexto e pergunta de negócio

A empresa opera 5 linhas e precisa saber:

1. Quais linhas têm pior desempenho em pontualidade?
2. Os atrasos estão concentrados em poucas linhas?
3. Onde investir primeiro para melhorar o serviço?

## 📊 Dados

> 👉 Informe a unidade e o período: [ex.: passageiros por dia / por mês; atrasos no mesmo período].

| Linha | Passageiros | Atrasos |
|---|---|---|
| A | 1.200 | 5 |
| B | 900 | 15 |
| C | 1.500 | 3 |
| D | 800 | 20 |
| E | 1.700 | 2 |
| **Total** | **6.100** | **45** |

## 🧹 Verificação dos dados

- ✅ Sem valores faltantes
- ✅ Sem registros duplicados
- ✅ Valores consistentes (nenhum negativo)

## 📈 Resultados

### Ranking por passageiros

E (1.700) > C (1.500) > A (1.200) > B (900) > D (800)

### Ranking por atrasos (do pior ao melhor)

D (20) > B (15) > A (5) > C (3) > E (2)

### Taxa de atrasos por 1.000 passageiros

Comparar atrasos brutos engana, porque linhas maiores têm mais viagens. Por isso calculei a taxa:

`taxa = atrasos ÷ passageiros × 1.000`

| Linha | Atrasos | Passageiros | Taxa por 1.000 pass. |
|---|---|---|---|
| D | 20 | 800 | **25,0** |
| B | 15 | 900 | **16,7** |
| A | 5 | 1.200 | 4,2 |
| C | 3 | 1.500 | 2,0 |
| E | 2 | 1.700 | **1,2** |
| **Média geral** | 45 | 6.100 | 7,4 |

### Concentração dos atrasos

- A Linha D responde por **44% dos atrasos** (20 de 45) com apenas **13% dos passageiros**.
- Linhas B e D juntas: **78% dos atrasos** com **28% dos passageiros**.

O problema está concentrado em duas linhas, o que facilita agir.

## 🏆 Avaliação de desempenho

| Posição | Linha | Taxa por 1.000 pass. |
|---|---|---|
| 🥇 Melhor | E | 1,2 |
| 🥈 | C | 2,0 |
| 🥉 | A | 4,2 |
| ⚠️ | B | 16,7 |
| 🔴 Pior | D | 25,0 |

> ⚠️ **Cuidado com a interpretação:** a Linha D tem poucos passageiros e muitos atrasos, mas os dados **não provam** que um causa o outro. Pode haver relação, o que merece investigação.

## 🔍 Hipóteses para os atrasos (a investigar)

Os dados disponíveis **não permitem confirmar** nenhuma causa. As hipóteses abaixo exigiriam novos dados:

| Hipótese | Dado necessário para testar |
|---|---|
| Problemas mecânicos | Registro de manutenção dos veículos |
| Falta de veículos | Frota disponível por linha |
| Trânsito intenso | Horário e trecho dos atrasos |
| Escalas inadequadas | Escala de motoristas e horários |

## 🔧 Recomendações

| Prioridade | Ação |
|---|---|
| 🔴 Alta | Investigar a Linha D (taxa 25,0, quase 3,4× a média) |
| 🟠 Média | Investigar a Linha B (taxa 16,7) |
| 🟡 Rotina | Monitorar as taxas semanalmente |
| 🟢 Boas práticas | Estudar o que a Linha E faz de diferente e replicar |

## ⚠️ Limitações

- Apenas 5 linhas e um único período.
- Sem horário, trajeto ou duração dos atrasos.
- Não há dados que expliquem as causas.

## 🤖 Prompts utilizados

> 👉 **Preencha com os seus prompts reais.** Esta seção mostra a sua habilidade em engenharia de prompt.

**Prompt v1:**
```
[cole aqui o primeiro prompt que você escreveu]
```
**O que a IA respondeu / problema encontrado:** [descreva]

**Prompt v2 (refinado):**
```
[cole aqui a versão melhorada]
```
**Resultado e aprendizado:** [o que melhorou e por quê]

## 🛠️ Ferramentas

- Planilha: [Google Sheets / Excel]
- IA: [Claude / ChatGPT / outra]

## 🚀 Próximos passos

- Adicionar gráfico de barras com a taxa de atrasos por linha.
- Incluir dados por horário do dia para achar picos de atraso.
- Cruzar com dados de manutenção e frota.

## 🧠 Habilidades demonstradas

Verificação de dados · Taxas e proporções · Análise de concentração · Pensamento crítico · Recomendações priorizadas · Engenharia de prompt
