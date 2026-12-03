# Power BI com figuras — Multas vencidas e não pagas

## Objetivo
Analisar multas de trânsito vencidas e não pagas, utilizando figuras e relacionamento entre tabelas no Power BI.

## Resultados da análise anterior
| Indicador | Quantidade |
|---|---:|
| Registros | 7.259 |
| Multas | 26.520 |
| SP | 25.657 |
| Outras UFs | 863 |
| Automóveis | 12.766 |
| Motociclos | 8.446 |

## Modelo e instruções
1. Importar a base original `multas_vencidas_nao_pagas.csv` e `dim_uf.csv` como FatoMultas e DimUF.
2. Relacionar DimUF[UF_PLACA_VEICULO] (1) com FatoMultas[UF_PLACA_VEICULO] (*), com filtro unidirecional.
3. Categorizar DimUF[Imagem] como URL da imagem e verificar os links.
4. Criar a medida `Total Multas = SUM(FatoMultas[QTDE])`.
5. Criar cartões, tabela com imagens, gráficos por município e tipo de veículo e segmentação por região.
6. Salvar o painel em PBIX e incluir uma captura.

A bandeira brasileira representa o grupo agregado Outras UFs, não estados individuais.

## Pendências
Adicionar a base original, guia Word, arquivo PBIX e captura do painel. Confirmar a fonte governamental original e a disponibilidade das imagens. Os resultados acima foram registrados na análise anterior; o painel ainda não foi validado no Power BI Desktop.
