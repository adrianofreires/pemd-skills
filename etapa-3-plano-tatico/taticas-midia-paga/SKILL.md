---
name: taticas-midia-paga
description: Etapa 3 do PEMD, táticas de mídia paga (Ads). Use quando o usuário quiser planejar, montar, lançar, otimizar ou ampliar campanhas no Google Ads, Meta Ads, TikTok Ads, LinkedIn Ads ou outra plataforma, definir verba, públicos, palavras-chave, criativos e lances, controlar o gasto, trocar anúncios cansados, trabalhar campanhas automatizadas (Performance Max, Advantage+) ou decidir se vale investir mais.
---

# Táticas de mídia paga (Etapa 3)

Leia antes: `../../references/regras-das-skills.md`, `../../references/modelo-de-entrega.md` e [antes de lançar](../../references/antes-de-lancar.md).

*Complemento de fora do PEMD:* o roteiro não vem do livro. Segue o ciclo de anúncios do [aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) (pesquisar, orquestrar, ativar e escalar), reescrito aqui, sem depender daquele plugin.

**Esta skill planeja e orienta.** Publicar anúncio, mudar verba ou lance e enviar lista de clientes só com autorização expressa de quem decide, para cada ação. Não peça senhas.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Entrega de `plano-tatico`: objetivos, indicadores e públicos | Saber a que o anúncio serve | Sim |
| Preço, margem de contribuição e, se houver dado, quanto o cliente compra ao longo do tempo | Limite de custo | Sim |
| Quantos leads viram venda | Limite por lead | Sim, se vender por lead |
| Verba por mês, impostos e custo de gestão e criação | O que cabe | Sim |
| `auditoria-midia-paga`, se já anunciou | Partir do que aconteceu e do vazamento por degrau | Se houver |
| Páginas de destino, quem atende os leads e em quanto tempo | Não pagar por visita perdida | Sim |
| Feed de produtos, sinais de conversão/CRM e regras de marca/exclusão | Governar campanhas automatizadas quando usadas | Se houver |
| Quem é dono das contas, do pixel e do pagamento; quem aprova e quem pode pausar | Operação | Sim |

## 2. Antes de tudo: vale anunciar agora?

Calcule os limites e escreva as contas:

- **Retorno mínimo:** ROAS de empate = 1 ÷ margem de contribuição.
- **Máximo por cliente:** a margem que o cliente deixa, no prazo que a empresa aceita esperar.
- **Máximo por lead:** máximo por cliente × parte dos leads que vira venda.

Número sem dado entra como `Estimado`, e o primeiro ciclo serve para medi-lo.

Resolva antes de gastar: medição testada, página que responde ao anúncio, quem atenda o lead rápido (veja `../taticas-site/scripts/tempo_resposta.py`) e capacidade de entregar o que for vendido. Se o maior vazamento na `auditoria-midia-paga` estiver depois do clique (na página, na conversa ou no atendimento e comercial), trate esse degrau antes de subir verba de mídia. Em serviço com agenda, confira a agenda e use anúncios para preencher horários vazios, não para lotar o que já está cheio ([serviços](../../references/servicos.md), seção 7).

## 3. Pesquisar

- **Procura:** há gente buscando? Use termos de pesquisa já registrados e o planejador de palavras da plataforma.
- **Concorrentes:** ofertas, mensagens e destinos, nas bibliotecas de anúncios citadas em `auditoria-midia-paga`.
- **Públicos:** separe quem não conhece a marca, quem já demonstrou interesse e quem já é cliente. Defina quem **não** deve ver o anúncio. *Ajuste de fora do PEMD:* não estreite demais: quem compra pouco ou ainda não compra da categoria é onde está boa parte do crescimento.
- **Listas e remarketing:** só com base legal, aviso e respeito a quem recusou (LGPD). Sem direcionar publicidade a crianças e adolescentes por perfil ([Lei 15.211/2025, art. 22](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2025/Lei/L15211.htm)).
- **Categorias restritas:** confira a política atual da plataforma para o setor do cliente.

## 4. Orquestrar

**Onde anunciar**, pela situação do público:

| Situação | Ponto de partida |
| --- | --- |
| Já procura a solução | Anúncios na busca |
| Tem o problema, mas não procura | Redes sociais e vídeo |
| Decide por cargo ou empresa | Segmentação profissional, como a do LinkedIn |
| Já visitou ou comprou | Remarketing e listas, com os cuidados da seção 3 |

- **Poucas campanhas.** Verba dividida demais não ensina nada. Um tema por grupo, sem campanhas disputando o mesmo termo ou público.
- **Campanhas automatizadas ("caixa-preta": Performance Max, Advantage+ e similares)** (*complemento de fora do PEMD*): só use quando houver sinais de conversão confiáveis (e volume mínimo que a plataforma exija para aprender) e defina antes:
  - **Sinal de conversão:** otimize para eventos ligados a venda ou lead qualificado (e margem/valor real quando fizer sentido), evitando microeventos vazios.
  - **Exclusões:** defina regra explícita para tráfego de marca e para clientes atuais, conforme o objetivo da campanha.
  - **Feed (quando houver catálogo):** mantenha dados limpos, sem produtos sem estoque ou reprovados, e segmente ou exclua itens com margem baixa/negativa que drenem verba.
  - **Sinais de público e ativos:** alimente sinais baseados nos segmentos do Setup, forneça variação de criativos e revise expansões automáticas para não ferir promessas ou regras legais.
- **Verba de teste:** custo esperado por resultado × quantidade de resultados necessária para julgar. Se não couber, teste menos coisas ou meça um passo anterior à venda, dizendo que é um substituto.
- **Lances:** estratégias automáticas dependem de volume de conversões. Confira o que a plataforma pede hoje. A meta parte do custo já alcançado, não do desejado.
- **Verba para criar e testar:** reserve uma parte da verba para produzir e testar versões, e não só para veicular a primeira peça. *Complemento de fora do PEMD (Farris e outros, cap. 13):* uma aplicação do modelo de Gross com dados de anúncios de produto concluiu que tirar uma parcela considerável da mídia para criar alternativas pode compensar, porque poucas peças rendem muito mais que as outras ([O'Connor, Willemain e MacLachlan, 1996](https://doi.org/10.1080/00913367.1996.10673495), não lido na íntegra); o livro cita de 20% a 30% como regra de bolso. Use como ponto de partida e ajuste pelo tamanho da verba.
- **Criativos:** ao menos dois ângulos diferentes (benefício, problema, prova, condição). Cada anúncio repete a promessa da página de destino e usa só o que está no registro de promessas.
- **Frequência pela situação.** *Ajuste de fora do PEMD:* não fixe número mínimo de exposições. Marca conhecida, mensagem simples e compra frequente: priorize alcance no público certo e presença contínua. Marca ou produto novo, mensagem complexa ou decisão longa: planeje mais exposições, espaçadas. Use o limite de frequência da plataforma, leia os sinais de cansaço e, quando a verba permitir, teste duas frequências entre regiões ou públicos.

**Mensagem.** *Complemento de fora do PEMD (Yanaze, cap. 18, com estudos):*

- **Marca reconhecível:** a marca aparece cedo e com seus ativos distintivos (veja `orientacoes-estrategicas`); evite sumir do ar por longos períodos, mesmo com verba menor (*complemento de fora do PEMD*, Sharp).
- **Serviço:** mostre o atendimento acontecendo, números documentados, credenciais e o passo a passo, e reduza o risco percebido ([serviços](../../references/servicos.md), seção 9).
- **Admitir um limite verdadeiro** (preço maior, prazo, para quem não serve) tende a aumentar a credibilidade. O efeito sobre a atitude em relação à marca sobe com um pouco de informação negativa e cai com muita ([Eisend, 2006](https://doi.org/10.1016/j.ijresmar.2005.11.001), não lido na íntegra); a dose certa não está definida, então teste.
- **Medo só com saída.** Apelos ao medo mudaram atitudes, intenções e comportamentos, com mais efeito quando a mensagem dizia o que fazer e mostrava que a pessoa consegue fazer ([Tannenbaum e outros, 2015](https://doi.org/10.1037/a0039729), não lido na íntegra). O risco citado precisa ser real e provado.
- **Rosto conhecido só com encaixe.** O efeito de celebridades dependeu do encaixe com o produto e ficou abaixo de selos de qualidade e prêmios ([Knoll e Matthes, 2017](https://doi.org/10.1007/s11747-016-0503-8), não lido na íntegra). Contrato de uso de imagem e identificação da publicidade, como em `taticas-imprensa-influenciadores`.
- Na dúvida entre versões, teste as duas.

Registre antes de lançar a regra de cada teste, como em `acompanhamento`.

## 5. Ativar

- [ ] Conversão de teste conferida e links com UTM.
- [ ] Promessas aprovadas e avisos obrigatórios.
- [ ] Palavras negativas, locais, idioma e horários.
- [ ] Redes parceiras e lugares onde o anúncio **não** pode aparecer.
- [ ] Em campanha automatizada: sinal de conversão, exclusões, feed (se houver), sinais e expansão automática conferidos.
- [ ] Verba diária ou total, data de fim e alerta de gasto.
- [ ] Conta, pixel e pagamento em nome do cliente.
- [ ] Quem pode pausar, inclusive fora do expediente.
- [ ] Aprovação registrada.

## 6. Acompanhar e escalar

| Quando | Olhar | Fazer |
| --- | --- | --- |
| Primeiros dias | Anúncio reprovado, gasto fora do previsto, conversão sem registro | Corrigir erro, não otimizar |
| Semanal | Vazamento por degrau, termos de pesquisa, lugares, sinais/ativos automatizados, ritmo do gasto, cansaço | Tratar o degrau com falha, negativar, trocar peça, ajustar |
| Mensal | Vendas da fonte única × plataforma, custo real | Manter, mudar ou parar |

- **Aprendizado:** enquanto a plataforma indicar que a campanha está aprendendo, evite mudanças grandes e não julgue o resultado.
- **Vazamento por degrau:** no funil do destino do anúncio (site ou conversa), confira se o problema está no clique, na página, na conversa ou no atendimento e comercial antes de mexer no lance ou cortar verba sem motivo.
- **Termos de pesquisa:** gasto relevante sem conversão vira candidato a negativa; termo que converte vira palavra-chave. Não decida só por cliques.
- **Ritmo:** gasto até hoje ÷ gasto previsto até hoje.
- **Cansaço:** compare com o começo da própria campanha. Frequência subindo com cliques e conversões caindo pede peça nova; alcance parado pede público maior. Antes, confirme que a medição não quebrou.
- **Custo real e retorno:** use `../../etapa-1-diagnostico/auditoria-midia-paga/scripts/cac_roas.py`, como descrito em `auditoria-midia-paga`. Separe o ROAS atribuído pela plataforma do incremental, medido com grupo de comparação ([dicionário de métricas](../../references/metricas.md), seção 5).
- **Aumentar verba:** aos poucos, só se a última leitura ficou dentro do limite. Julgue quanto custou o resultado **a mais**, não apenas a média.
- **O anúncio causou a venda?** O painel não prova. Quando a verba justificar, compare com um grupo ou região sem anúncio.

## 7. Resuma por prazo e entregue

| Público | Curto prazo (3 meses) | Médio prazo (6 meses) | Longo prazo (12 meses) |
| --- | --- | --- | --- |

Siga o modelo de entrega, com as contas de limite, a estrutura das campanhas (incluindo governança de campanhas automatizadas, quando usadas), os públicos e exclusões, os criativos, a verba, a lista de ativação e a rotina. Entregue como seção do `16-plano-tatico`, sem arquivo separado, com as ações no formato da tabela de ações do plano (`plano-tatico`, seção 6), com os passos de cada uma na coluna Como.

## 8. Pronto para avançar quando

- Os limites de custo estão escritos, com a origem de cada número.
- A medição foi testada, ou está registrado quem aceitou lançar sem ela.
- Cada campanha tem objetivo, verba, regra de parada e responsável.
- Quem decide aprovou.

**Próximo passo:** `viabilidade`.
