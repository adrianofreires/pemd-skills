---
name: analise-sentimento
description: Etapa 1 do PEMD, análise das conversas e de sentimento. Use quando o usuário pedir análise de sentimento, de comentários ou menções, share of voice, o que falam da marca ou dos concorrentes, influenciadores e detratores, monitoramento de redes, ou escolher ferramenta de monitoramento.
---

# Conversas e sentimento (Etapa 1)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

Descubra o que se fala da marca e dos concorrentes, em que tom e onde. Ferramentas ajudam, mas quem faz a estratégia precisa participar dos canais da organização.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Nomes da marca e dos produtos, siglas, apelidos e grafias erradas | Encontrar as menções | Sim |
| Concorrentes e benchmark da Etapa 0 | Comparar | Sim |
| Comentários e menções do período, por canal, **sem nomes, perfis, telefones, e-mails ou números de pedido** | Classificar | Sim |
| Entrega da `auditoria-social` | Saber quais canais importam | Sim |
| Confirmação de que o contrato com o cliente permite usar assistente de IA nesses textos | LGPD e sigilo | Sim, se o assistente for classificar |
| Relatórios de monitoramento e pesquisas de satisfação | Comparar e confirmar | Opcional |

Nunca invente menções nem estime sentimento sem os textos.

## 2. Regras de leitura

- Leia todo comentário espontâneo e responda quando fizer sentido.
- *Ajuste de fora do PEMD:* relate **o que apareceu, canal por canal**. Quem comenta não representa o público: não escreva "X% do público pensa". Se uma decisão depender disso, confirme com pesquisa ([como fazer](../../references/pesquisa.md)). O tom [muda conforme o canal](https://doi.org/10.1509/jmr.12.0424).
- *Complemento:* dado público continua sendo dado pessoal. A [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) (art. 7º, § 3º) manda considerar a finalidade, a boa-fé e o interesse público que justificaram a publicação.
- Colete pelos recursos da própria rede ou de fornecedor autorizado.

## 3. O que observar

O livro parte de Jim Sterne:

- **Momento do relacionamento.** Situe o conteúdo na cadeia do engajamento: visto, gravado, classificado, repetido, comentado, clicado, interagido, comprado, recomendado. É um mapa do relacionamento, não um placar (a ordem difere da usada para as interações do Facebook).
- **Elogios.** Acompanhe a variação percentual ao longo do tempo, não o número de um dia. Se a tendência mudar muito, reveja as interações.
- **Críticas.** Mostram falhas de comunicação e de processo. Leve a sério.
- **Recomendações.** Cultive. O Net Promoter Score pergunta, de 0 a 10, a chance de recomendar a marca (nota = % de 9 e 10 menos % de 0 a 6).
  *Ajuste de fora do PEMD:* o NPS **não é indicador único**. Leia-o junto com retenção, recompra e reclamações; compartilhamento em rede social não é NPS; para antecipar vendas, acompanhe a variação no tempo e inclua quem ainda não é cliente ([Baehre et al., 2021](https://doi.org/10.1007/s11747-021-00790-2)).
- **Ações de comunicação.** Acompanhe a reação às campanhas, inclusive às feitas fora da internet.
- **Concorrentes.** Registre os movimentos deles.

## 4. O que a análise precisa responder

| Pergunta | Como responder |
| --- | --- |
| Quanto da conversa é sobre nós? | *Share of voice*: menções da marca ÷ menções de todas as marcas monitoradas. Diga se conta menções ou pessoas |
| Quem falou está satisfeito? | Positivo, neutro e negativo, com o teor, por canal |
| Que assuntos puxam cada tom? | Temas por sentimento |
| Onde há oportunidade ou ameaça? | Dores sem resposta, falhas de concorrentes, sinais de crise |
| Quem defende e quem critica? | Só perfis públicos e relevantes para a marca |
| Quais canais valem a pena? | Onde estar, onde reforçar e o que evitar, com base no que foi visto |

## 5. Classificar com o assistente

*Ajuste de fora do PEMD.* O livro indica ferramenta paga; para volumes pequenos, o assistente pode classificar, com conferência humana.

1. Confirme que os textos estão sem dados que identifiquem pessoas.
2. Combine as categorias (positivo, neutro, negativo, não dá para saber), os temas e as regras para ironia, emoji e pergunta.
3. Peça que uma pessoa classifique uma amostra sorteada **sem ver a sua classificação** (sugestão: 100 comentários, ou todos se forem menos).
4. Classifique, compare e informe a concordância geral e a dos negativos. Sugestão: abaixo de 80%, ajuste as regras e teste com outra amostra.
5. Para volume alto, monitoramento contínuo ou alertas de crise, indique ferramenta.

A [evidência](https://doi.org/10.1073/pnas.2308950121) de bom desempenho não incluiu português: a conferência é obrigatória.

## 6. Quem reclama do concorrente

O livro cita a chance de abordar quem se queixa de outra marca com uma oferta. *Ajuste de fora do PEMD (D29):*

- Registre a dor como oportunidade e use-a, agregada, em oferta e conteúdo.
- **Em público:** responda quando a pessoa pedir alternativas ou citar a sua marca, de forma útil, sem atacar o concorrente e sem empurrar venda.
- **Por mensagem:** permitido dentro de [contato direto](../../references/contato-direto.md): base legal registrada (dado tornado público pela própria pessoa se usa conforme a finalidade e a boa-fé da publicação, [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), art. 7º, §§ 3º e 4º), só o dado necessário, identificação e forma fácil de recusar.
- Resposta não solicitada de marca [tende a ser pior recebida](https://doi.org/10.1016/j.intmar.2011.07.001) (estudo sobre queixas contra a própria marca, não lido na íntegra): teste em poucos casos e veja a reação antes de virar rotina.

## 7. Escolher ferramenta de monitoramento

Confira antes de contratar, com preços e recursos pesquisados no momento:

- Cabe no orçamento? As faixas variam muito.
- Quais redes cobre e como coleta? "Todas as redes" precisa ser detalhado; conversas privadas e grupos fechados ficam fora.
- Você mesmo altera as palavras-chave ou paga por isso?
- Filtra spam e resultado fora do assunto, e melhora com o uso?
- Entrega a lista completa (link, rede, autor, texto, comentários), e não só gráficos?
- Exporta para planilha ou BI?
- Envia alertas configuráveis?
- Integra com CRM, atendimento, ERP e e-mail marketing?

*Complemento:* peça um teste com as palavras da marca antes de assinar.

## 8. Fazer em casa ou terceirizar

Monitorar pede ferramenta, analistas e alguém que cuide da validade dos números, por isso muitas organizações contratam agências. O livro desaconselha terceirizar, por ser informação sensível e estratégica; se hoje não houver alternativa, planeje internalizar em 6 a 12 meses.

*Complemento:* ao terceirizar, ponha em contrato que contas, configurações e histórico são do cliente, o sigilo, as obrigações de tratamento de dados e a devolução de tudo no fim.

## 9. Entrega

Siga o modelo de entrega. Inclua:

- Período, canais, ferramentas, palavras buscadas e quantidade de menções.
- Quem classificou e a concordância medida.
- *Share of voice*, tom e temas por canal.
- Forças e fraquezas (da marca), oportunidades e ameaças (do mercado) para a SWOT, cada uma com evidência.
- Reclamações que pedem ação imediata, separadas das ideias para o Plano Tático.

## 10. Pronto para avançar quando

- Marca e concorrentes foram buscados nos mesmos canais e período.
- A classificação foi conferida por uma pessoa, ou a entrega diz que não foi.
- Nenhum nome ou dado de quem comentou ficou na entrega sem necessidade.

**Próximo passo:** `swot`.
