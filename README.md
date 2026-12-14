# Transport Data Analysis

Análise de desempenho das linhas de transporte público com dados fictícios para fins educacionais.

## Resumo executivo

As linhas **D** e **B** apresentam os maiores índices de atraso ajustados pelo volume de passageiros:

| Indicador | Resultado |
|---|---:|
| Passageiros no período | 6.100 |
| Atrasos no período | 45 |
| Taxa geral | 7,4 por 1.000 passageiros |
| Linha com melhor taxa | E — 1,2 |
| Linha com pior taxa | D — 25,0 |
| Concentração em B e D | 78% dos atrasos |

> **Decisão recomendada:** investigar primeiro as linhas D e B, começando pela Linha D, que concentra 44% dos atrasos e apresenta a maior taxa normalizada.

## Base de dados

Os dados estão em [`data/linhas.csv`](data/linhas.csv). O arquivo contém passageiros e atrasos referentes ao mesmo período, mas o período e a unidade não foram informados — por isso, ele representa um conjunto fictício.

```mermaid
xychart-beta
    title "Atrasos por 1.000 passageiros"
    x-axis ["D", "B", "A", "C", "E"]
    y-axis "Taxa" 0 --> 26
    bar [25, 16.7, 4.2, 2, 1.2]
```

## Metodologia

Os atrasos brutos não são comparáveis diretamente entre linhas com volumes diferentes. A análise usa:

$$
\text{taxa} = \frac{\text{atrasos}}{\text{passageiros}} \times 1.000
$$

O número representa atrasos por 1.000 passageiros no período observado. Todas as linhas são ordenadas pela taxa, não pelo número absoluto de atrasos.

## Análise dos resultados

| Linha | Passageiros | Atrasos | Taxa por 1.000 |
|---|---:|---:|---:|
| D | 800 | 20 | **25,0** |
| B | 900 | 15 | **16,7** |
| A | 1.200 | 5 | 4,2 |
| C | 1.500 | 3 | 2,0 |
| E | 1.700 | 2 | **1,2** |
| **Total** | **6.100** | **45** | **7,4** |

### Concentração

- A Linha D responde por **44% dos atrasos** e transporta aproximadamente **13% dos passageiros**.
- As Linhas B e D juntas respondem por **78% dos atrasos** e transportam aproximadamente **28% dos passageiros**.
- A concentração sugere que intervenções nessas duas linhas podem ter maior retorno potencial, mas não prova a causa dos atrasos.

### Ranking de prioridade

| Prioridade | Linha | Evidência | Próximo passo |
|---|---|---|---|
| Alta | D | Taxa de 25,0 | Cruzar atrasos com horário, trajeto e manutenção |
| Média | B | Taxa de 16,7 | Revisar itinerários e disponibilidade da frota |
| Monitorar | A | Taxa de 4,2 | Acompanhar variação ao longo do tempo |
| Rotina | C | Taxa de 2,0 | Confirmar consistência em períodos maiores |
| Referência | E | Taxa de 1,2 | Identificar práticas operacionais replicáveis |

## Recomendações

1. **Investigar a Linha D imediatamente:** validar os registros e segmentar atrasos por horário, trajeto e duração.
2. **Avaliar a Linha B em seguida:** comparar frota disponível, tempo de viagem e incidência de congestionamento.
3. **Criar uma linha de base semanal:** monitorar a taxa normalizada com o mesmo período de referência.
4. **Identificar práticas da Linha E:** separar fatores operacionais replicáveis de diferenças de demanda.
5. **Medir o efeito das ações:** acompanhar a taxa antes e depois de cada intervenção.

## Limitações

- Os dados são fictícios e representam apenas um período agregado.
- Não há horário, trajeto, duração, tipo de atraso ou dados climáticos.
- Não é possível estabelecer causalidade ou comparar sazonalidade.
- A taxa pode ser afetada pela qualidade e cobertura dos registros.

## Reproduzir a análise

Não há dependências externas.

```bash
python3 analyze.py
python3 -m unittest discover -s tests -v
```

Para analisar um arquivo próprio:

```bash
python3 analyze.py --input caminho/para/linhas.csv
```

O CSV de entrada deve conter exatamente estas colunas:

```csv
linha,passageiros,atrasos
```

O script rejeita linhas duplicadas, campos vazios, valores negativos, valores não inteiros e linhas com zero passageiros.

## Próximos dados necessários

| Pergunta | Dados recomendados |
|---|---|
| Quando o atraso ocorre? | Data, hora e turno |
| Onde o atraso ocorre? | Sentido, trecho e ponto |
| Qual é a severidade? | Minutos ou classes de atraso |
| Por que ocorre? | Manutenção, frota, trânsito e escala |
| A ação funcionou? | Métrica anterior e posterior à intervenção |

## Estrutura do projeto

```text
.
├── analyze.py
├── data/
│   └── linhas.csv
├── tests/
│   └── test_analyze.py
└── README.md
```

## Habilidades demonstradas

Limpeza e validação de dados · Métricas normalizadas · Análise de concentração · Pensamento crítico · Priorização por risco · Documentação reproduzível
