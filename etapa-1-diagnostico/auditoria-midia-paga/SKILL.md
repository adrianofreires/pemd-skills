---
name: auditoria-midia-paga
description: Etapa 1 do PEMD, auditoria de mídia paga (Ads). Use quando o usuário pedir auditoria ou diagnóstico de Ads, anúncios, tráfego pago, Google Ads, Meta Ads (Facebook e Instagram), TikTok Ads ou LinkedIn Ads, conferir ROAS, CAC ou CPA, rastreamento de conversões, verba desperdiçada, campanhas automatizadas (Performance Max, Advantage+), vazamento de funil ou o que os concorrentes estão anunciando.
---

# Auditoria de mídia paga (Etapa 1)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

O PEMD permite incluir uma auditoria além das previstas quando ela é vital para o negócio, como a de mídia paga. *Complemento de fora do PEMD:* o roteiro desta auditoria não vem do livro. Parte da estrutura de avaliação de anúncios (retorno, oferta, público e verba) do [aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills), reescrita aqui, sem depender daquele plugin.

**Quando fazer:**

- O cliente anuncia hoje ou anunciou nos últimos 12 meses: auditoria completa.
- Nunca anunciou, mas pretende: só a medição (seção 2) e os concorrentes (seção 4).
- Não anuncia nem pretende: registre o motivo e siga para a próxima.

**Esta auditoria só lê.** Não altere campanhas, verbas, lances nem públicos. Não peça senhas: peça exportações ou que o usuário conceda acesso de leitura pela própria plataforma. É diagnóstico: montar e otimizar campanhas fica para o Plano Tático, em `taticas-midia-paga`.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Plataformas usadas e para que serve a mídia paga (venda, lead, mensagem, visita à loja, alcance) | Julgar pelo objetivo certo | Sim |
| Valor e margem do que se vende, e quanto vale a pena pagar por cliente ou lead | Julgar o retorno | Sim |
| Exportações por campanha, conjunto ou grupo e anúncio: gasto, impressões, alcance, frequência, cliques, conversões e valor | Base da análise | Sim |
| Etapas depois do clique, no mesmo período: sessões e conversões no site ou no analytics (anúncio que leva ao site) ou conversas iniciadas e respondidas (anúncio que leva ao WhatsApp, Direct ou Messenger); e contatos, propostas e vendas no CRM ou na planilha | Ler o vazamento por degrau e conferir a plataforma | Sim |
| Vendas ou leads do CRM, loja virtual ou sistema, com data, origem e identificador | Conferir o que a plataforma diz | Sim |
| Lista dos eventos de conversão, janela de atribuição de cada plataforma e uma conversão de teste | Conferir a medição | Sim |
| Anúncios veiculados e páginas de destino | Mensagem e conformidade | Sim |
| Notas fiscais da mídia e valor pago por gestão e criação | Custo real | Recomendado |
| Relatórios de termos de pesquisa e de posicionamentos (onde o anúncio apareceu), e configuração de campanhas automatizadas (Performance Max, Advantage+, feeds, sinais de público e exclusões) | Desperdício, caixa-preta e segurança da marca | Recomendado |
| Histórico de alterações e de quem é a conta, o pixel e o pagamento | Operação e posse | Recomendado |
| Entregas de públicos, concorrentes, tráfego e experiência no site | Cruzar | Recomendado |

Use dois recortes, como nas outras auditorias: **últimos 3 meses** e **12 meses**. Peça dados sem nome, telefone ou e-mail de clientes: o identificador da venda ou do lead basta. Sem a base de vendas ou leads, o retorno fica como `Lacuna`.

## 2. Confira a medição antes de olhar o retorno

1. A conversão de teste aparece com o nome, o valor e a origem certos?
2. As UTMs são padronizadas e batem com o que o Analytics registra?
3. Some as conversões que cada plataforma atribui a si e compare com o CRM ou a loja. Soma maior que o real indica a mesma venda contada mais de uma vez.
4. Compare no mesmo período, moeda e janela de atribuição, e só depois de passado o tempo que o cliente leva para comprar.
5. Anote mudanças de regra no período. Em março de 2026, a Meta passou a contar como [conversão por clique](https://searchengineland.com/meta-introduces-click-and-engage-through-attribution-updates-470629) em site e loja física apenas a que vem de clique em link: não compare antes e depois sem avisar. Confira as definições atuais de cada plataforma no dia da auditoria.

Se a medição falhar, diga que o retorno não pode ser julgado. Essa é a primeira correção.

## Calcular CAC e ROAS

Serve para qualquer CRM, sistema de vendas ou planilha. A pessoa não precisa rodar nada: quem roda é você, com o script `scripts/cac_roas.py` desta pasta da skill.

1. Peça duas exportações, em CSV ou Excel: o gasto das plataformas e a lista de leads ou vendas. Quem não tem CRM pode preencher as planilhas-modelo `modelos/midia.csv` e `modelos/vendas.csv`: entregue-as e explique cada coluna.
2. Veja as colunas de cada arquivo com `python3 scripts/cac_roas.py --listar ARQUIVO` (use `--linha-cabecalho N` se houver linhas de título).
3. Monte a configuração a partir de `modelos/config-exemplo.json` e **confirme com a pessoa**:
   - quais status contam como venda;
   - quais origens são de anúncio e de qual plataforma. "Google" sozinho pode ser busca orgânica: não presuma;
   - margem de contribuição, custos de gestão e criação do período e impostos cobrados por fora (confira na nota fiscal);
   - o período.
4. Rode `python3 scripts/cac_roas.py config.json`. Leia com a pessoa os avisos e as origens que ficaram fora, corrija o mapeamento e rode de novo.
5. Leve o quadro para a entrega, em linguagem simples. Sem coluna de cliente novo, fale em custo por venda, não em CAC.

A configuração e os dados ficam em `dados/`, na pasta do cliente, nunca na pasta do plugin. Se você não puder executar código, diga isso e não estime somas de planilhas: peça os totais já fechados ou que a pessoa ative a execução de código.

## 3. Auditoria em quatro blocos

Marque cada item: `✓ atende`, `~ parcial`, `✕ não atende` ou `? sem dado`. Falta de dado não é reprovação. Não crie nota única.

### 3.1 Retorno e vazamento por degrau

| Item | O que verificar |
| --- | --- |
| Custo real | Mídia, impostos, gestão e criação. Use o valor da nota fiscal, não só o do painel |
| Custo por resultado | Pelas vendas ou leads do CRM, ao lado do número da plataforma |
| Retorno mínimo | ROAS de empate = 1 ÷ margem de contribuição. Margem de 40% exige 2,5 só para empatar, já com todos os custos de mídia na conta |
| Qualidade do lead | Quantos viraram conversa, proposta e venda |
| Marca × não marca | Separe os anúncios em buscas pelo nome da marca dos demais |
| Novos × atuais | Separe quem ainda não era cliente |

**Leitura de vazamento por degrau** (*complemento de fora do PEMD*): antes de concluir que o anúncio é caro ou ruim, separe onde a oportunidade está vazando, comparando com a linha de base da própria conta ou do canal:

**Anúncio que leva ao site:**

1. **Clique no anúncio (CTR):** cliques ÷ impressões. Mostra se a promessa, o formato e o público geram interesse.
2. **Chegada na página:** sessões atribuídas à campanha ÷ cliques no anúncio. Queda grande aqui aponta lentidão no carregamento, redirecionamento quebrado, perda de UTM ou bloqueio por banner ou filtro antes de a página abrir.
3. **Conversão na página:** conversões no site ÷ sessões da campanha. Aponta atrito na página de destino, desalinhamento com a promessa do anúncio ou formulário ruim (cruze com `site-experiencia`).
4. **Conversão no atendimento ou comercial:** vendas ou oportunidades fechadas no CRM ÷ leads ou contatos recebidos. Aponta demora no primeiro contato, qualificação fraca ou falha na proposta ou no fechamento.

**Anúncio que leva a uma conversa (WhatsApp, Direct, Messenger):**

1. **Clique no anúncio (CTR):** como acima.
2. **Conversa iniciada:** conversas iniciadas ÷ cliques, pelo painel da plataforma. Queda aqui aponta link ou número errado, mensagem pronta ruim ou desistência antes de escrever.
3. **Conversa respondida e qualificada:** contatos com resposta e próximo passo combinado (avaliação, visita, proposta) ÷ conversas iniciadas, pelo registro de conversas ou pelo CRM. É aqui que aparecem a demora na primeira resposta e quem para de responder.
4. **Venda ou comparecimento:** vendas, comparecimentos ou propostas aceitas ÷ contatos qualificados. Aponta falta de confirmação, faltas e falha no fechamento.

Para o tempo de resposta, use `../../etapa-3-plano-tatico/taticas-site/scripts/tempo_resposta.py`. Se a conta tiver os dois tipos de anúncio, leia cada um no seu funil.

Marque cada degrau com `✓ atende`, `~ parcial`, `✕ não atende` ou `? sem dado` e aponte qual área (mídia, site, conversa ou comercial e atendimento) concentra o maior vazamento.

- Impostos na Meta: desde janeiro de 2026, o PIS/Cofins (9,25%) e o ISS (2,9%) são [repassados ao anunciante](https://www.reformatributaria.com/wp-content/uploads/2025/09/Comunicado-oficial-Meta.pdf) e o gasto mostrado no Gerenciador de Anúncios não os inclui. Alíquotas e regras podem mudar com a reforma tributária: confira.
- **O ROAS do painel não prova que o anúncio causou a venda.** *Complemento:* em experimentos no eBay, anúncios na busca pelo próprio nome não mostraram ganho de curto prazo, e o retorno do restante ficou muito abaixo do que as contas sem experimento indicavam ([Blake, Nosko e Tadelis, 2015](https://doi.org/10.3982/ECTA12423)). Os autores avisam que isso pode não valer para empresas pequenas ou pouco conhecidas. Não mande cortar a campanha de marca: proponha testar.
- Comparando com experimentos no Facebook, métodos estatísticos aplicados a dados sem sorteio de público não reproduziram com segurança o efeito das campanhas ([Gordon, Moakler e Zettelmeyer, 2023](https://doi.org/10.1287/mksc.2022.1413)). Sem teste com grupo de controle (por público ou região), o ganho que a mídia trouxe a mais é `Estimado` ou `Lacuna`.

### 3.2 Oferta e mensagem

- Promessas têm prova? Preço, prazo, condições e avisos obrigatórios estão claros?
- O anúncio e a página de destino dizem a mesma coisa? Cruze com a auditoria de experiência no site.
- Segue as regras da plataforma, do setor e do conselho profissional (saúde, direito, crédito e outros) e o código do CONAR? Confira as normas vigentes.
- Há variedade de criativos e formatos adequados a cada lugar? Há sinal de cansaço (frequência subindo e cliques ou conversões caindo)?

### 3.3 Público e estrutura

- A segmentação corresponde aos públicos definidos no Setup?
- Há termos de pesquisa sem relação com o negócio e palavras negativas em dia?
- Quem já é cliente é excluído quando o objetivo é conquistar novos?
- O anúncio aparece em lugares que prejudicam a marca?
- Campanhas disputam o mesmo público ou os mesmos termos entre si, ou com o resultado orgânico?
- Listas de clientes enviadas à plataforma têm origem, base legal (LGPD) e respeitam o descadastro?
- Há anúncio dirigido a menores de 18 anos por perfil? A [Lei nº 15.211/2025, art. 22](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2025/Lei/L15211.htm), proíbe usar perfilamento para direcionar publicidade comercial a crianças e adolescentes.

### 3.4 Verba e operação

- O gasto segue o planejado? Como se divide por objetivo, plataforma e campanha?
- Mudanças de lance, verba e público são registradas, com motivo? Há mexidas em excesso?
- Conta, pixel, públicos e pagamento estão em nome do cliente? Quem tem acesso?
- Quem opera, com que frequência revisa e o que reporta?

### 3.5 Campanhas automatizadas ("caixa-preta": Performance Max, Advantage+ e similares)

*Complemento de fora do PEMD.* Quando a campanha restringe a visibilidade de termos, públicos ou posicionamentos, audite os controles que o anunciante ainda governa:

| Controle | O que verificar |
| --- | --- |
| Qualidade do sinal de conversão | Os eventos otimizados refletem receita/qualificação real (não só clique ou visita)? Há valor de conversão coerente ou conversão offline/CRM devolvida à plataforma sem duplicar? |
| Exclusão de marca e clientes | Há exclusão de termos/marca (quando o objetivo é não inflar o retorno com quem já busca a marca) e exclusão de clientes atuais quando o objetivo é aquisição? |
| Feed de produtos (e-commerce) | Títulos, descrições, imagens, GTIN/SKU, preço, disponibilidade e margem/estoque estão íntegros, sem itens reprovados, sem estoque ou com margem negativa puxando gasto? |
| Sinais de público e controle de expansão | Os sinais de público refletem os segmentos do Setup? Expansões automáticas de público, URL ou texto estão ativas sem controle e alinhadas à mensagem e à conformidade? |
| Mix e cobertura de ativos/criativos | Há variação real de formatos e ângulos (imagem, vídeo, texto) com força de ativo avaliada, sem depender de uma única peça ou deixar espaço vago? |
| Transparência disponível | Onde a plataforma mostra relatórios parciais (termos, canais/posicionamentos, divisão por ativo), há desperdício óbvio ou conflito com outras campanhas? |

### Bloqueios: corrigir antes de gastar mais

- Medição comprovadamente quebrada.
- A mesma venda contada em dobro a ponto de enganar a decisão.
- Promessa falsa, sem prova, ou sem aviso obrigatório.
- Violação de lei, regra de conselho ou política da plataforma.
- Anúncio em lugar que prejudica a marca, comprovado no relatório.

Bloqueio só com evidência. Suspeita vai para as lacunas.

## 4. Concorrentes e benchmark

Veja os anúncios deles na [Biblioteca de Anúncios da Meta](https://www.facebook.com/ads/library/) e na [Central de Transparência de Anúncios do Google](https://adstransparency.google.com/): ofertas, mensagens, formatos, destinos e frequência de troca. Registre a data. Para anúncios comerciais, não presuma quanto gastam nem se dá resultado: anúncio no ar há muito tempo é só um indício (`Estimado`).

## 5. Análise

- Forças e fraquezas: o que está sob controle da marca (conta, medição, criativos, equipe, verba, feed, sinais e exclusões).
- Oportunidades e ameaças: o que vem de fora (concorrentes, custo, regras e automação das plataformas).
- Dependência: quanto das vendas ou leads para se a mídia parar?
- Onde está o maior vazamento por degrau (no anúncio, na página, na conversa ou no atendimento e comercial)?
- Correções urgentes separadas. Ideias de campanha vão para uma lista à parte, para o Plano Tático.

## 6. Entrega

Siga o modelo de entrega. Inclua:

- Quadro da medição, item por item.
- Comparação plataforma × CRM ou loja, com período e janela.
- Leitura de vazamento por degrau, no funil do destino do anúncio (site ou conversa), e custo real e custo por resultado, ou a lacuna que impede o cálculo.
- Quadro dos blocos (incluindo campanhas automatizadas, quando houver) e os bloqueios.
- Anúncios dos concorrentes, com data.
- Forças, fraquezas, oportunidades e ameaças com evidência para a SWOT.

## 7. Pronto para avançar quando

- A medição foi testada, ou está escrito que não foi.
- Cada número diz se veio da plataforma ou da base da empresa.
- Nenhum ganho é apresentado como causado pela mídia sem teste que sustente.
- Cada bloqueio tem evidência e responsável.

**Próximo passo:** `auditoria-social`.
