---
name: viabilidade
description: Etapa 3 do PEMD, viabilidade econômica e financeira do plano. Use quando o usuário quiser saber se o plano de marketing se paga, montar a verba ou o orçamento de marketing, prever o retorno, calcular ponto de equilíbrio, prazo de retorno (payback) ou taxa de retorno, montar o cronograma de desembolso, saber quanto caixa o plano exige ou preparar os números para a aprovação da diretoria ou do financeiro.
---

# Viabilidade do plano (Etapa 3)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

*Complemento de fora do PEMD:* parte de Yanaze, *Gestão de marketing e comunicação* (3ª ed., 2020), caps. 21 e 22, reescrito e com as correções registradas em D51 a D55 das [divergências](../../references/divergencias.md).

Antes de aprovar o plano, responda três perguntas: **dá lucro? tem caixa para esperar o retorno? mexe no patrimônio?** Nenhuma ação passa sem pelo menos a conta de receita, gasto e resultado, por menor que seja.

**Esta skill faz contas de planejamento, não contabilidade nem assessoria tributária.** Alíquotas e enquadramento vêm do contador do cliente.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Ações do `plano-tatico` e das táticas, com custo e mês | Cronograma de desembolso | Sim |
| Preço ou ticket médio e custo variável (produto ou serviço, comissões, fretes, taxas de pagamento) | Margem de contribuição | Sim |
| Impostos sobre vendas e regime tributário, informados pelo contador | Receita líquida | Sim |
| Vendas ou leads por mês hoje e taxa de conversão de lead em venda | Base sem o plano e venda extra | Sim |
| Em quantos dias o cliente paga | Caixa | Sim |
| Caixa disponível para o plano e custo do capital (ou rendimento de uma aplicação segura) | Tem caixa? Vale mais que aplicar? | Sim |
| Quanto tempo um cliente fica e quanto volta a comprar | Retorno depois do período | Recomendado |
| Patrimônio líquido, do último balanço | Saber se a terceira pergunta importa | Se o gasto for grande |

Sem custo variável ou impostos, pare e peça: sem margem, a conta não serve.

## 2. Monte a verba pelas ações

*Ajuste de fora do PEMD (D53):* some o custo do que precisa ser feito para cumprir os objetivos, ação por ação, no mês em que o dinheiro sai: mídia, agência, produção, ferramentas, brindes e horas extras de equipe. Só depois compare com o percentual da receita que o setor costuma gastar, como conferência. Verba herdada do ano anterior ou percentual fixo não dizem se o plano cabe.

## 3. Estime a venda extra de dois jeitos

Conte só o que **não aconteceria sem o plano**.

- **De cima:** tamanho do mercado × participação esperada × preço. Para o tamanho, afunile (Yanaze, cap. 9): mercado total → quem tem a necessidade → quem pode comprar agora (renda, região, acesso) → quem o produto, o preço, a distribuição e a comunicação de fato alcançam.
- **De baixo:** leads extras × conversão em venda × ticket médio.
- **Por cliente:** quando a venda se repete, use o valor do cliente e do prospect do [dicionário de métricas](../../references/metricas.md), seção 3 (`python3 scripts/metricas.py cliente`).

Se os dois resultados ficarem muito distantes, revise as premissas antes de seguir. Registre de onde veio cada número e marque como `Estimado`.

*Ajuste de fora do PEMD (D52):* compare com uma projeção do mesmo período **sem o plano** (a tendência atual, a sazonalidade, o que o mercado está fazendo), não com o ano anterior. Mudança do mercado entre um ano e outro não é efeito do plano.

*Ajuste de fora do PEMD (D61):* em **promoção de preço**, conte só as semanas em que o efeito dura e desconte a venda que foi apenas antecipada (quem compraria depois, ou fez estoque). Por padrão, não projete as vendas num patamar mais alto depois do fim. A exceção é ter evidência própria, como a recompra de quem experimentou o produto na promoção, comum em produto novo; nesse caso, marque a projeção como `Estimado`, com a premissa.

Ações que não vendem diretamente (marca, patrocínio, imprensa, relacionamento) são medidas por indicadores ligados ao objetivo de comunicação definido em `kpis`. Não invente valor em reais para elas. Se houver dado que ligue o indicador à venda, use-o e diga de onde veio.

## 4. Confira o preço

*Complemento de fora do PEMD (Yanaze, cap. 15).* O preço é decisão do cliente com o financeiro; a skill mostra a conta.

- **Preço mínimo:** (custo fixo por unidade + custo variável por unidade) ÷ (1 − impostos sobre a venda − margem desejada). Exemplo ilustrativo: R$ 8 de custo fixo e R$ 12 de variável por unidade, impostos de 15% e margem de 20% dão R$ 20 ÷ 0,65 ≈ R$ 30,77.
- **Margem de contribuição por unidade:** preço − custos variáveis − impostos. Custo fixo ÷ margem por unidade = unidades para empatar.
- **Formas de pagamento:** taxas de cartão, parcelamento e antecipação entram no custo variável. Preço diferente por forma ou prazo de pagamento é permitido, com o desconto informado em lugar visível (D59).
- **Sensibilidade a preço:** teste mudando o preço numa região, canal ou período e comparando com onde não mudou, como no `acompanhamento`. Perguntar "quanto você pagaria" costuma errar para os dois lados. Se as vendas variam mais, em porcentagem, que o preço, o cliente é sensível a preço.
- O concorrente dá a faixa de referência; valor de marca, atendimento e garantia explicam cobrar acima dela.
- **Contas:** margem × markup, empate e elasticidade entre dois preços testados com `python3 scripts/metricas.py` (`margem`, `empate`, `elasticidade`). Definições e cuidados no [dicionário de métricas](../../references/metricas.md), seção 2. *Complemento de fora do PEMD (Farris e outros).*
- **Serviço:** custos do cliente além do preço, preço por horário com regras claras, preço total desde o primeiro contato e valor do cliente ao longo do tempo ([serviços](../../references/servicos.md), seção 8).

## 5. Rode a conta

Monte uma planilha com uma linha por mês, de preferência 12 meses, e as colunas **receita extra** (com impostos) e **gasto do plano**. Exporte em CSV e rode:

```
python3 scripts/viabilidade.py plano.csv --listar
python3 scripts/viabilidade.py plano.csv --mes "Mês" --receita "Receita extra" --gasto "Gasto do plano" \
    --impostos 15 --custo-variavel 35 --prazo 1 --taxa 1
```

`--prazo` é em quantos meses a venda vira dinheiro; `--taxa`, o custo do capital em % ao mês. O script mostra, mês a mês, o resultado e o caixa e responde:

1. **Dá lucro?** O resultado extra acumulado no período.
2. **Tem caixa?** O pior saldo de caixa acumulado e em que mês. É quanto a empresa precisa ter sem recorrer a empréstimo caro, desconto de duplicata ou venda de estoque com prejuízo. Uma empresa lucrativa pode quebrar se pagar o plano antes de receber as vendas.
3. **Mexe no patrimônio?** Só vale calcular se o gasto for grande perto do patrimônio líquido; nesse caso, leve ao contador.

Também mostra o ponto de equilíbrio, o mês em que o dinheiro volta (simples e descontado pela taxa), o valor presente e a taxa de retorno, além de cenários com a receita 30% menor e maior.

## 6. Leia o retorno com cuidado

- **Prazo de retorno** é quando o resultado acumulado volta a zero. Com a taxa do capital, ele demora mais.
- **Taxa de retorno** depende de quanto tempo o efeito dura. No exemplo do livro (R$ 1 milhão que gera R$ 50 mil por mês, a 1% ao mês), o dinheiro volta em 23 meses, descontado. A taxa ao mês fica em cerca de 1,5% se o ganho durar 24 meses e de 4,7% se durar 60. Não use 1 dividido pelo prazo de volta como taxa (D54).
- Compare a taxa com o custo do capital da empresa ou com uma aplicação segura, nunca com juros de cheque especial.
- Retorno sobre o investimento em marketing usa a margem de contribuição incremental, não a receita: (margem incremental − gasto) ÷ gasto. ROAS é outra coisa (receita ÷ gasto).
- Se o cenário 30% pior der prejuízo ou faltar caixa, diga isso no resumo, aplique a régua de corte de `plano-tatico` (seção 6) e proponha um começo menor ou um teste antes, atualizando `16-plano-tatico` para a versão fechada.

## 7. Impostos e contabilidade

- Peça ao contador as alíquotas sobre vendas e o regime (Simples Nacional, Lucro Presumido ou Lucro Real). Não use percentuais genéricos.
- **Reforma tributária** (D55): 2026 é ano de teste; a CBS substitui PIS e Cofins a partir de 2027; ICMS e ISS diminuem de 2029 a 2032 e acabam em 2033, substituídos pelo IBS ([Emenda Constitucional nº 132/2023](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm), ADCT, arts. 125 a 129; [Lei Complementar nº 214/2025](https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html)). Em plano que atravesse essas datas, peça ao contador a alíquota de cada ano e refaça a conta quando ela mudar.
- *Ajuste de fora do PEMD (D51):* na contabilidade, gasto com marketing é despesa do mês em que acontece; propaganda e marca criada pela própria empresa não viram ativo ([CPC 04 (R1)](https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_04_R1_rev_14.pdf)). "Investimento" aqui é linguagem de gestão: mostra o retorno ao longo dos meses, não muda o balanço.
- Sugira ao cliente pedir ao contador uma conta separada para marketing, fora das despesas comerciais, para comparar previsto e realizado.

## 8. Apresente para aprovação

Números primeiro, em uma página: resultado extra, pior caixa, prazo de volta e cenários. Depois, as premissas: de onde veio a venda extra, as alíquotas e quem as informou. O detalhe acompanha o tamanho do gasto e o nível de quem decide.

## 9. Entrega

Siga o modelo de entrega, numa seção do `16-plano-tatico`, sem arquivo separado:

- **A meta financeira fecha?** Se o direcionamento tem objetivo financeiro, compare a meta, no prazo dela, com a conta da mesma natureza: meta de faturamento ou receita, com a base atual mais a venda extra estimada; meta de lucro, com o lucro atual mais o resultado extra do plano (venda extra menos impostos, custos variáveis e gasto do plano, como no script); meta de redução de custo, com o custo atual menos a economia estimada das ações, descontado o que elas custam. Se não fecha, diga no resumo, com quanto falta, e proponha um marco realista para o prazo, deixando a meta como horizonte mais longo, para quem decide escolher.
- O cronograma de desembolso por ação e por mês.
- As duas estimativas de venda extra e a base sem o plano.
- A saída do script e os cenários.
- As premissas, com fonte, e o que é `Estimado`.
- O que fica medido só por indicadores não financeiros.

## 10. Pronto para avançar quando

- As três perguntas têm resposta, ou a lacuna está escrita.
- Impostos e custo variável vieram do cliente ou do contador.
- O pior caixa cabe no caixa disponível, ou há decisão registrada sobre como cobri-lo.
- Quem aprova viu o cenário pessimista.
- A meta financeira do direcionamento foi comparada com a conta, ou a falta da meta está escrita.

**Próximo passo:** `acompanhamento`, comparando previsto e realizado a cada leitura para melhorar a próxima previsão.
