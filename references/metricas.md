# Dicionário de métricas

*Complemento de fora do PEMD (Farris, Bendle, Pfeifer e Reibstein, *Marketing Metrics*, 4ª ed., com ajustes D65 e D75).* Use ao preencher a ficha de cada indicador em `kpis`, ao fazer contas em `viabilidade` e ao ler resultados em `acompanhamento` e nas auditorias. As contas mais comuns estão em `etapa-3-plano-tatico/viabilidade/scripts/metricas.py`.

## Como usar

- **Defina antes de medir:** unidade, período, fonte e, principalmente, o denominador ("taxa de cliques sobre impressões", não só "taxa de cliques").
- **Compare só o que foi medido do mesmo jeito.** Mudou a definição, a ferramenta ou o denominador, comece outra série.
- **Não existe lista fixa das dez métricas certas.** A escolha depende do negócio, do custo de obter o dado e da fase do produto. Métricas costumam vir em grupos: quem usa valor do cliente também precisa de retenção e custo de aquisição.

## 1. Mercado e marca (`competidores`, `analise-sentimento`, `kpis`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Participação de mercado | Vendas da marca ÷ vendas da categoria | Diga se é em unidades ou em valor; as duas contam histórias diferentes quando o preço difere do mercado |
| Participação relativa | Participação da marca ÷ participação do maior concorrente | Acima de 1, a marca lidera |
| Penetração | Quem comprou a categoria (ou a marca) no período ÷ público-alvo | Defina o período: um mês e um ano dão números muito diferentes |
| Participação nas compras do cliente | Compras da marca pelos seus clientes ÷ compras da categoria por esses mesmos clientes | Mostra quanto ainda dá para vender a quem já compra |
| Conhecimento | Quem lembra da marca sem ajuda (espontâneo) ou ao ver o nome (estimulado) ÷ entrevistados | Use sempre a mesma pergunta e o mesmo público |
| Satisfação | Clientes com nota acima de uma meta definida ÷ respondentes | Leia junto com a recompra real (D72) |
| NPS | % que dá 9 ou 10 − % que dá de 0 a 6, na pergunta de recomendação | Veja os cuidados abaixo e a D27 |
| Participação de voz | Investimento (ou menções) da marca ÷ total da categoria | Diga se é verba ou conversa; a de conversa está em `analise-sentimento` |

**NPS, cuidados de cálculo:**

- O mesmo número esconde situações opostas: NPS 0 pode ser metade de promotores e metade de detratores, ou todos neutros. Olhe as três faixas, não só o saldo.
- Quando detratores vão embora para um concorrente, o NPS de quem fica sobe. Antes de comemorar, confira se a base de clientes encolheu.
- Não compare NPS entre categorias diferentes.

## 2. Margens e preço (`viabilidade`, `competidores`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Margem | (Preço − custo) ÷ preço | É sobre o preço de venda |
| Markup | (Preço − custo) ÷ custo | É sobre o custo. Markup de 50% dá margem de 33%; margem = markup ÷ (1 + markup) |
| Margem ao longo do canal | Cada nível (fabricante, distribuidor, loja) calcula a margem sobre o próprio preço de venda | Para achar o preço ao cliente, aplique os níveis em sequência |
| Margem de contribuição | Preço − custos variáveis (produto, impostos sobre a venda, comissões, taxas de pagamento, frete) | Base para empate, ROAS de empate e valor do cliente |
| Ponto de equilíbrio | Custos fixos ÷ margem de contribuição por unidade | Para meta de lucro: (fixos + lucro desejado) ÷ margem por unidade |
| Prêmio de preço | (Preço da marca − preço de referência) ÷ preço de referência | Diga a referência: um concorrente, a média simples ou a média ponderada pelo volume vendido |
| Elasticidade-preço | Variação % da quantidade ÷ variação % do preço, entre dois preços testados | Só vale se nada mais mudou entre os dois períodos ou regiões |
| Preço ótimo | Com elasticidade constante, a margem que maximiza o lucro é −1 ÷ elasticidade; com curva linear, preço = (preço máximo que alguém paga + custo variável) ÷ 2 | Os dois formatos discordam longe dos preços testados: teste passo a passo |

A elasticidade de uma marca considera também a reação dos concorrentes. Se eles acompanham a mudança de preço, o efeito sobre as vendas é menor do que a conta isolada sugere.

**Conta:** `python3 scripts/metricas.py margem`, `empate` e `elasticidade` (pasta da skill `viabilidade`).

## 3. Clientes (`viabilidade`, `taticas-cliente`, `taticas-prospects`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Recência | Tempo desde a última compra | Em compra não contratual, é o melhor sinal de que o cliente ainda está ativo |
| Retenção | Clientes do começo do período que continuam no fim ÷ clientes do começo | Diga o período: retenção mensal e anual não se comparam |
| Lucro por cliente | Receita − custos atribuíveis ao cliente, no período | Ordenado do mais ao menos lucrativo, costuma mostrar que poucos dão quase todo o lucro e alguns dão prejuízo |
| Valor do cliente | Margem por período × retenção ÷ (1 + desconto − retenção) | Supõe margem e retenção constantes. É o teto do que faz sentido gastar para conquistar um cliente |
| Valor do prospect | % de prospects que viram clientes × (margem da primeira compra + valor do cliente) − gasto por prospect | Positivo: a abordagem se paga. O número por prospect costuma ser pequeno; o que importa é o sinal |
| Custo médio de aquisição | Gasto para conquistar ÷ clientes novos | Conte só o gasto e os clientes do mesmo período |
| Custo médio de retenção | Gasto para reter ÷ clientes retidos | Não serve para decidir verba: parte dos clientes ficaria de qualquer jeito. Veja D33 |

**Conta:** `python3 scripts/metricas.py cliente` (com `--conversao`, `--margem-inicial` e `--gasto-prospect` para o valor do prospect).

## 4. Promoções e canais (`viabilidade`, `acompanhamento`, `taticas-revendedores`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Linha de base | O que se venderia sem a ação, estimado por período ou região comparável | Sem ela, não há como dizer o que a ação trouxe |
| Venda incremental | Venda com a ação − linha de base | Desconte a venda só antecipada (D61) |
| Aumento da promoção | Venda incremental ÷ linha de base | |
| Repasse | Queda do preço ao cliente ÷ desconto dado à revenda | Calculado por `taticas-revendedores/scripts/rede.py --repasse` |
| Cascata de preço | Do preço de tabela ao que entra no caixa: descontos, bonificações, verba cooperada, prazos e fretes | Mostra onde a margem some |
| Distribuição numérica | Lojas que têm o produto ÷ lojas da área | Conta todas as lojas igualmente |
| Distribuição ponderada | Vendas da categoria (ou totais) das lojas que têm o produto ÷ vendas das lojas da área | Mostra presença onde as vendas acontecem |

## 5. Mídia (`auditoria-midia-paga`, `taticas-midia-paga`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Impressões | Vezes que o anúncio foi exibido | Exibição não é visualização |
| Alcance | Pessoas diferentes expostas ao menos uma vez | Plataformas estimam alcance; não some entre plataformas |
| Frequência média | Impressões ÷ alcance | Média esconde quem viu demais e quem viu pouco (D65) |
| GRP | Alcance em % do público × frequência média | Usado em mídia tradicional |
| CPM | Custo ÷ impressões × 1.000 | |
| Alcance efetivo | Pessoas expostas pelo menos o número de vezes considerado necessário | Não fixe esse número (D65) |
| ROAS | Receita ÷ gasto em anúncios | Separe o **atribuído** (número da plataforma) do **incremental** (medido com grupo de comparação). ROAS usa receita; retorno usa lucro. Empate: 1 ÷ margem de contribuição |
| Elasticidade de propaganda | Variação % das vendas ÷ variação % do gasto em propaganda | Veja as faixas de referência |
| Valor de mídia equivalente | Exposição × preço que se pagaria por ela em anúncio | **Não use como resultado** (D75) |

## 6. Digital (`site-trafego`, `auditoria-social`, `references/email-marketing.md`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Taxa de cliques | Cliques ÷ impressões | Diga o denominador |
| Custo por clique | Custo ÷ cliques | |
| Custo por aquisição | Custo ÷ conversões | Defina a conversão (lead, venda, cadastro) |
| Abandono | Carrinhos (ou formulários) iniciados e não concluídos ÷ iniciados | |
| Visitas e visitantes | Sessões e pessoas diferentes | O mesmo visitante em dois aparelhos conta como dois |
| Rejeição | No GA4, sessões sem engajamento ÷ sessões | A definição antiga (uma página só) não se compara com a do GA4; veja `site-trafego` |
| Seguidores | Contas que seguem o perfil | Mede tamanho, não alcance nem ação; leia junto com alcance e cliques |
| E-mail | Taxas sobre e-mails **entregues**, não enviados | Não use abertura como meta; veja `email-marketing` |

## 7. Finanças (`viabilidade`, `acompanhamento`)

| Métrica | Conta | Cuidado |
| --- | --- | --- |
| Retorno sobre vendas | Lucro líquido ÷ receita | |
| Retorno sobre o investimento em marketing | (Margem de contribuição incremental − gasto de marketing) ÷ gasto de marketing | Usa lucro incremental, não receita. Não há definição oficial: escreva a usada |
| VPL, taxa de retorno, mês de retorno | Fluxo mês a mês descontado | Calculados por `viabilidade.py` |

## 8. Faixas de referência

Para conferir se uma conta faz sentido, nunca como meta:

- **Elasticidade-preço:** média de −2,62 em 1.851 estimativas de 81 estudos, a maioria de bens de consumo; a sensibilidade das vendas a preço cresceu ao longo das décadas ([Bijmolt, van Heerde e Pieters, 2005](https://doi.org/10.1509/jmkr.42.2.141.62296), não lido na íntegra).
- **Elasticidade de propaganda:** cerca de 0,12 no curto prazo e 0,24 no longo, maior em bens duráveis e no começo do ciclo de vida do produto, e caindo ao longo do tempo ([Sethuraman, Tellis e Briesch, 2011](https://doi.org/10.1509/jmkr.48.3.457), não lido na íntegra).

Resultado do cliente muito fora dessas faixas pede conferir os dados antes de concluir.
