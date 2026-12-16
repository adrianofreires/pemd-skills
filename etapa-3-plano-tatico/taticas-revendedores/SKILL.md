---
name: taticas-revendedores
description: Etapa 3 do PEMD, táticas para revendedores e distribuidores. Use quando o cliente vende por meio de terceiros (distribuidores, atacadistas, lojistas, representantes comerciais, franqueados, integradores ou parceiros) e quiser planejar a comunicação com a rede, um programa de parceiros, treinamento e materiais, ações no ponto de venda, campanhas de incentivo, verba cooperada, repasse de leads ou o conflito entre a venda direta e a rede.
---

# Táticas para revendedores e distribuidores (Etapa 3)

Leia antes: `../../references/regras-das-skills.md`, `../../references/modelo-de-entrega.md`, [antes de lançar](../../references/antes-de-lancar.md) e, se houver repasse de contatos, [contato direto](../../references/contato-direto.md).

*Complemento de fora do PEMD.* O livro do PEMD cita distribuidores entre os públicos do ambiente, mas não traz táticas para eles. Este roteiro vem de Yanaze (cap. 18, comunicação dirigida à rede), de estudos sobre canais de venda e da lei brasileira. Use quando uma parte relevante da venda passa por terceiros.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Entrega de `plano-tatico` e de `stakeholders`, com a rede como público | Ponto de partida | Sim |
| Caminho até o cliente final: quem compra de quem e quanto da receita passa por cada tipo de parceiro (12 meses) | Saber onde agir | Sim |
| Lista de parceiros: compras no período, região, tipo, nível, tempo de relação e, se houver, vendas ao cliente final e estoque | Medir a rede | Sim; sem dados pessoais, só a empresa |
| Contratos e políticas: tabela, descontos, prazos, território, exclusividade, metas, verba de marketing, regra de leads | Conferir regras e riscos legais | Sim |
| O que os parceiros dizem: por que vendem ou deixaram de vender, reclamações | Entender a relação | Recomendado |
| Venda direta da marca (site, marketplace, vendedores próprios) e onde ela encontra a rede | Conflito entre canais | Se houver |
| Verba, equipe que cuida da rede, sistemas (portal, CRM) | Viabilidade | Sim |

O que faltar vira lacuna com data. Visitas e conversas com parceiros seguem [pesquisa](../../references/pesquisa.md).

## 2. Entenda a rede

**Tipos de parceiro.** Cada um tem regra própria; confira o contrato antes de planejar.

| Tipo | Atenção |
| --- | --- |
| Distribuidor ou atacadista | Revende para lojas; decide o próprio preço |
| Lojista ou varejo (físico ou on-line) | Decide preço, exposição e o que oferece ao cliente |
| Representante comercial autônomo | Registro no conselho regional e contrato escrito com zona, exclusividade, comissão e prazo ([Lei nº 4.886/1965](https://www.planalto.gov.br/ccivil_03/leis/l4886.htm), arts. 2º e 27) |
| Franqueado | Regras de marketing e do fundo de propaganda estão na Circular de Oferta de Franquia e no contrato ([Lei nº 13.966/2019](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13966.htm)) |
| Concessionária de veículos | Lei própria, com área de atuação e cotas ([Lei nº 6.729/1979](https://www.planalto.gov.br/ccivil_03/leis/l6729.htm)) |
| Integrador, instalador ou indicador | Defina se compra e revende, se recebe comissão ou se só indica |

**Por que o parceiro vende a marca.** Margem, giro, pedido do cliente final, apoio recebido, facilidade de comprar. Separe o lado econômico (quanto ganha) do lado da relação (como é tratado): em canais de venda, são satisfações distintas, com causas e efeitos diferentes ([Geyskens, Steenkamp e Kumar, 1999](https://doi.org/10.1177/002224379903600207), não lido na íntegra).

**Onde está o dinheiro.** Rode o resumo da rede:

```
python3 scripts/rede.py parceiros.csv --listar
python3 scripts/rede.py parceiros.csv --parceiro "Revenda" --compras "Compras 12m" [--vendas "Vendas ao cliente 12m"] [--grupo "Região"]
```

Ele mostra quantos parceiros compraram, quantos fazem 80% das compras, os maiores, a divisão por grupo e quem comprou bem acima do que vendeu. Rede que depende de dois ou três parceiros é risco: registre no SWOT.

**Classifique os parceiros** por compras atuais e potencial da região ou do tipo de cliente que atendem:

| | Potencial baixo | Potencial alto |
| --- | --- | --- |
| **Compra muito** | Manter com eficiência | Gerir de perto, com contato nomeado |
| **Compra pouco** | Atender pelo padrão (portal, materiais) | Desenvolver: treinar, apoiar, acompanhar |

**Onde falta presença.** Liste regiões e tipos de loja onde o cliente final procura e não encontra. Sharp afirma que participação de mercado alta exige distribuição ampla, acima de 80% da distribuição ponderada, embora isso não baste (*complemento de fora do PEMD*; afirmação do livro, sem estudo conferido). *Complemento de fora do PEMD:* em bens de consumo maduros, a amplitude da distribuição teve efeito sobre as vendas cerca de cinco vezes maior que o da propaganda ([Ataman, van Heerde e Mela, 2010](https://doi.org/10.1509/jmkr.47.5.866), não lido na íntegra), e, entre marcas, cada ponto de distribuição a mais acompanhou mais participação nas maiores ([Reibstein e Farris, 1995](https://doi.org/10.1287/mksc.14.3.g190), não lido na íntegra; os autores lembram que a presença é causa e também efeito da venda). Os dois estudos são de bens de consumo; em venda técnica ou B2B, confira com os dados do cliente se a falta de presença é o gargalo antes de priorizar anúncios.

## 3. Defina objetivo e indicadores

Desdobre os objetivos aprovados (`objetivos`, `kpis`) para a rede. Escolha poucos:

| Objetivo com a rede | Indicador | De onde vem |
| --- | --- | --- |
| Estar em mais lugares | Pontos de venda que compraram no período, por região | Faturamento |
| Ativar quem já é parceiro | Parceiros com compra no trimestre ÷ cadastrados | Faturamento |
| Vender ao cliente final, não só encher estoque | Vendas do parceiro ao cliente final, estoque em dias | Dados do parceiro, amostra de lojas |
| Ser bem apresentado | Lojas com produto exposto, preço visível e material em uso | Visita, foto, site do parceiro |
| Atender bem quem chega | Leads repassados atendidos no prazo e convertidos | CRM, retorno do parceiro |
| Manter a rede | Parceiros que saíram e por quê; satisfação econômica e de relação, separadas | Cadastro, pesquisa |

Compra do parceiro (venda à rede) sozinha engana: pode ser estoque empurrado. Sempre que possível, acompanhe a venda ao cliente final.

## 4. Programa de parceiros

- **Níveis com critério escrito** (volume, treinamento concluído, serviço prestado), benefícios de cada nível e contrapartidas.
- **Regras justas e previsíveis.** Com revendas dependentes de fornecedores maiores, a percepção de justiça melhorou a qualidade da relação, e a justiça do processo (critério claro, aviso antes de mudar, chance de contestar, mesma regra para todos) pesou mais que a do ganho ([Kumar, Scheer e Steenkamp, 1995](https://doi.org/10.2307/3152110), não lido na íntegra).
- **Pessoa de contato.** Relacionamento rendeu mais em trocas entre empresas do canal e quando construído com uma pessoa, não só com a empresa ([Palmatier e outros, 2006](https://doi.org/10.1509/jmkg.70.4.136), não lido na íntegra). Parceiro importante tem um contato nomeado.
- **Preço e condição diferentes entre parceiros** precisam de critério objetivo (volume, função, serviço). Discriminar compradores com preço diferenciado pode ser infração à ordem econômica ([Lei nº 12.529/2011](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12529.htm), art. 36, § 3º, X).
- Tudo em contrato ou política escrita, com data de vigência.

## 5. Comunicação com a rede

*Complemento de fora do PEMD (Yanaze, cap. 18).*

- **A rede sabe antes do cliente.** Antes de cada campanha, lançamento ou mudança de preço sugerido, avise: o que vai ao ar, quando, onde, a oferta, o estoque necessário e os materiais. Cliente que chega pedindo algo que a loja não conhece é dinheiro perdido.
- **Canal próprio e combinado:** portal, e-mail, grupo de mensagens com quem aceitou participar, reunião periódica, encontro anual. Contato por mensagem segue [contato direto](../../references/contato-direto.md).
- **Treinamento curto e prático:** produto, para quem serve e para quem não serve, objeções e respostas. Meça quem fez e se a venda mudou.
- **Kit de materiais:** fotos, textos, vídeos e peças com regras de uso da marca. Só promessas do [registro de promessas](../../references/antes-de-lancar.md), com avisos obrigatórios. Peça ao parceiro que não crie promessas próprias sobre o produto.
- Brief para agências e fornecedores do parceiro: use o modelo de `plano-tatico`.

## 6. No ponto de venda, físico e on-line

- **O básico:** produto disponível, exposto, com preço visível e informação certa. Em loja on-line e marketplace: fotos, descrição e ficha técnica padronizadas, enviadas pela marca.
- **Material de ponto de venda** só onde for usado: pergunte ao parceiro e confira por foto ou visita.
- **Conferência:** visitas por amostra, fotos enviadas pelo parceiro ou cliente oculto (`atendimento-relacionamento`).

## 7. Incentivos e promoções para a rede

**Desconto e bonificação para a revenda.** O repasse ao cliente final não é automático. Num estudo com toda a cadeia de uma categoria nos EUA, cerca de 41% do valor das promoções chegou ao consumidor, com muita variação entre lojas ([Nijs e outros, 2010](https://doi.org/10.1287/mksc.1090.0509), não lido na íntegra); em outra rede, o varejista repassou o total da verba recebida, mas a maioria dos fabricantes, individualmente, recebeu repasse abaixo de 100% ([Ailawadi e Harlam, 2009](https://doi.org/10.1287/mksc.1080.0447), não lido na íntegra).

- Amarre a verba a uma execução que se confere: preço promocional na gôndola ou no site, exposição, encarte.
- Meça o repasse por loja e por produto:

```
python3 scripts/rede.py promocao.csv --repasse --preco-normal "Preço antes" --preco-promo "Preço na promoção" --desconto "Desconto à revenda por unidade"
```

- Concentre o desconto onde o repasse foi maior. Exigir que a revenda pratique certo preço é outro assunto (seção 9).

**Prêmios a vendedores do parceiro.** Valores pagos por terceiros a empregados de uma loja (as chamadas gueltas) vêm sendo tratados pelo Tribunal Superior do Trabalho como parte da remuneração, por analogia à Súmula 354. Combine por escrito com o empregador (a revenda), prefira premiar a empresa parceira e consulte um advogado trabalhista antes.

**Sorteio, vale-brinde ou concurso entre parceiros ou vendedores.** A distribuição de prêmios como propaganda segue a Lei nº 5.768/1971, e a Portaria SEAE nº 7.638/2022 tem regra específica para promoções dirigidas a revendedores (art. 11). Confira com a [Secretaria de Prêmios e Apostas](https://www.gov.br/fazenda/pt-br/composicao/orgaos/secretaria-de-premios-e-apostas/promocao-comercial/promocao-comercial) antes. Prêmio por meta atingida, sem sorte, costuma ficar fora desse regime; confirme assim mesmo.

**Viagens, presentes e convites a quem compra.** Siga a regra de `taticas-prospects` (D68): nada a agente público e, com empresa privada, nada disfarçado.

## 8. Verba cooperada

Propaganda feita pelo parceiro com dinheiro ou apoio da marca.

- Regra escrita: quanto (por exemplo, uma porcentagem das compras), para quê, quem aprova a peça antes, que comprovante vale (nota fiscal, relatório da plataforma, foto), prazo para usar.
- Peça do parceiro usa só promessas aprovadas e os avisos obrigatórios. Anúncio on-line com links marcados pelo padrão de UTM.
- Julgue pelo resultado da ação (contatos, vendas ao cliente final na região), não só pela nota apresentada.
- Em franquia, siga as regras do fundo de propaganda previstas na Circular de Oferta e no contrato.

## 9. Leads, preço e conflito entre canais

**Repasse de contatos.**

- Regra escrita: para quem vai cada contato (região, especialidade, nível), prazo para o parceiro atender, devolução do contato não atendido e retorno do resultado.
- Passar dados de um interessado ao parceiro é uso compartilhado de dados. Diga no formulário que o contato pode ser encaminhado a um revendedor e para quê ([LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), art. 9º, V), registre a base legal e defina em contrato o papel de cada um e que o parceiro não usa os dados para outro fim. A pessoa pode perguntar com quem os dados foram compartilhados (art. 18, VII).

**Preço de revenda.** A marca pode sugerir preço. *Lei:* impor a distribuidores, varejistas e representantes preço de revenda, desconto, margem ou outras condições de venda a terceiros é conduta listada como infração à ordem econômica ([Lei nº 12.529/2011](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12529.htm), art. 36, § 3º, IX), e o CADE já condenou fixação de preço mínimo de revenda. Não ameace, puna nem corte quem vende abaixo do sugerido sem orientação jurídica.

**Território e exclusividade.** Dividir mercado entre parceiros (art. 36, § 3º, I, c) e dar exclusividade pedem análise jurídica. Com representante comercial: se o contrato prevê zona exclusiva ou é omisso, ele tem direito à comissão dos negócios feitos na zona, inclusive os fechados pela própria marca; exclusividade de representação não se presume ([Lei nº 4.886/1965](https://www.planalto.gov.br/ccivil_03/leis/l4886.htm), art. 31). Encerrar o contrato sem justa causa gera aviso prévio e indenização (arts. 27, j, e 34).

**Venda direta da marca.** Se a marca também vende pelo site, marketplace ou equipe própria, escreva e comunique à rede: onde vende direto, a que preço, para quem, e como a rede participa (contato da região vai para o parceiro, comissão, retirada na loja). Mudanças sem aviso são o que mais fere a percepção de justiça (seção 4).

## 10. Medição

| Indicador | Fonte | Quando ler |
| --- | --- | --- |
| Parceiros com compra e distribuição por região | Faturamento | Mensal |
| Concentração (quantos fazem 80%) | `scripts/rede.py` | Trimestral |
| Compras × vendas ao cliente final, estoque | Dados do parceiro ou amostra | Mensal ou trimestral |
| Execução no ponto de venda | Visita, foto, site | A cada campanha |
| Repasse de promoções | `scripts/rede.py --repasse` | A cada promoção |
| Distribuição numérica e ponderada; cascata de preço | Faturamento, visitas, [dicionário de métricas](../../references/metricas.md), seção 4 | Trimestral |
| Leads atendidos no prazo e convertidos | CRM | Mensal |
| Satisfação econômica e de relação; saídas e motivos | Pesquisa curta, cadastro | Semestral |

Para saber se uma ação causou o resultado, faça em parte das regiões ou dos parceiros e compare com o restante, como em `acompanhamento`.

## 11. Resuma por prazo e entregue

| Frente | Curto prazo (3 meses) | Médio prazo (6 meses) | Longo prazo (12 meses) |
| --- | --- | --- | --- |
| Presença e cobertura | | | |
| Programa de parceiros | | | |
| Comunicação e treinamento | | | |
| Ponto de venda | | | |
| Incentivos e verba cooperada | | | |
| Leads e venda direta | | | |

Siga o modelo de entrega, com o mapa da rede, a classificação dos parceiros, os objetivos e indicadores, as ações por prazo e as pendências legais (contratos, promoções, dados pessoais, preço). Entregue como seção do `16-plano-tatico`, sem arquivo separado, com as ações no formato da tabela de ações do plano (`plano-tatico`, seção 6), com os passos de cada uma na coluna Como; o custo vai para `viabilidade`.

## 12. Pronto para avançar quando

- A rede está mapeada e os maiores riscos de dependência estão escritos.
- Cada ação tem objetivo, indicador, responsável e prazo.
- Preço sugerido, território, incentivos, verba cooperada e repasse de leads estão por escrito e passaram pela parte legal.
- Há como medir a venda ao cliente final, ou a lacuna está registrada.
- Quem decide aprovou.

**Próximo passo:** `taticas-imprensa-influenciadores`.
