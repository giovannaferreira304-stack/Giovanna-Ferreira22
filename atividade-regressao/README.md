# Regressão linear, uso de IA e visualizações

## Expectativa de vida no Power BI

O painel apresenta três visualizações sobre a expectativa de vida ao nascer.

1. **Evolução de 1950 a 2023.** O gráfico de linhas compara Brasil, Japão e mundo.
2. **Expectativa de vida em 2023.** O gráfico de barras compara Brasil, Estados Unidos, Índia, Japão, Portugal e o agregado mundial.
3. **Ganho de 1950 a 2023.** O gráfico de colunas mostra, para os mesmos locais, o valor de 2023 menos o de 1950, em anos.

O Brasil passou de **48,5 para 75,8 anos**, um ganho de **27,3 anos**. No mesmo intervalo, o agregado mundial passou de **46,4 para 73,2 anos**, um ganho de **26,8 anos**. Em 2023, o Japão teve a maior expectativa de vida entre os países selecionados (**84,7 anos**).

Abra [expectativa-de-vida.pbip](power-bi/expectativa-de-vida.pbip) no Power BI Desktop atualizado, com as pastas do projeto preservadas. Use **Página Inicial → Atualizar** para carregar o modelo, que contém uma cópia do CSV. A [imagem do painel](painel-expectativa-de-vida.png) é uma prévia gerada com os mesmos dados e recortes.

![Prévia das três visualizações de expectativa de vida](painel-expectativa-de-vida.png)

## Horas de estudo e nota da prova

A amostra tem 200 registros válidos. A variável explicativa é o número de horas de estudo (`hours_studied`) e a variável resposta é a nota da prova (`exam_score`). O gráfico de dispersão coloca as horas no eixo X e a nota no eixo Y. Cada ponto representa um estudante.

Na [planilha Excel](regressao-excel.xlsx), as funções `SLOPE`, `INTERCEPT` e `RSQ` calculam a inclinação, o intercepto e o R². No [notebook](regressao-colab.ipynb), o modelo `LinearRegression` do scikit-learn usa os mesmos 200 registros. Para repetir o cálculo no Google Colab, envie o arquivo `.ipynb` e execute todas as células. O notebook inclui os dados e as saídas.

| Resultado | Excel | Python (Colab) |
| --- | ---: | ---: |
| Observações | 200 | 200 |
| Inclinação (pontos por hora) | 1,6341098961 | 1,6341098961 |
| Intercepto (pontos) | 23,6184378520 | 23,6184378520 |
| R² na amostra | 0,6033427917 | 0,6033427917 |

**Mais horas de estudo estão associadas a notas maiores?** Sim. Cada hora adicional de estudo está associada a cerca de **1,63 ponto** a mais na nota estimada. A equação é **nota estimada = 23,6184 + 1,6341 × horas de estudo**. O ajuste explica **60,33%** da variação observada nas notas. Essa associação, por si só, não estabelece causalidade.

**Os modelos são iguais?** Sim. Ambos ajustam uma regressão linear simples com intercepto por mínimos quadrados aos mesmos pares de horas e notas. Os três resultados coincidem dentro da tolerância numérica de 10⁻¹⁰. O R² foi calculado sobre a própria amostra usada no ajuste.

## Fontes e uso de IA

- Expectativa de vida ao nascer. [Our World in Data](https://ourworldindata.org/grapher/life-expectancy) e [CSV utilizado](dados/life-expectancy.csv).
- Notas de estudantes. [Student-Result-Analysis](https://github.com/Sainathmudigonda/Student-Result-Analysis/blob/main/student_exam_scores.csv) e [CSV utilizado](dados/student_exam_scores.csv).
- O ChatGPT foi usado para preparar os arquivos, apoiar a análise e conferir a concordância dos cálculos entre a planilha e o Python.
