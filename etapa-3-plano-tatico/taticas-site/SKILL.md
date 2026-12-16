---
name: taticas-site
description: Etapa 3 do PEMD, táticas para o site, o blog e as landing pages. Use quando o usuário quiser planejar melhorias ou um novo site, desenhar estrutura ou wireframe, criar ou melhorar landing pages e formulários, decidir sobre blog e comentários, testar botões ou textos (teste A/B), medir o tempo de resposta a leads ou escrever o pedido para uma agência ou freelancer.
---

# Táticas para o site (Etapa 3)

Leia antes: `../../references/regras-das-skills.md`, `../../references/modelo-de-entrega.md` e [ferramentas de melhoria](../../references/ferramentas-de-melhoria.md). Antes de publicar página ou campanha, confira [medição e promessas](../../references/antes-de-lancar.md).

O site e o que deriva dele (blog, landing pages) são o canal que a organização mais controla. Arrume-o antes de investir em trazer mais gente.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Entrega de `plano-tatico`: objetivos, públicos e papel do site | Saber a que o site serve | Sim |
| Achados de `site-trafego`, `site-experiencia` e `site-seo` | Partir de problemas reais | Sim, ou diga qual falta |
| Conversões que importam e onde são registradas | Medir | Sim |
| Quem edita o site, em que sistema, e quem tem os acessos | Viabilidade | Sim |
| Quem recebe os contatos e em quanto tempo responde | Não perder leads | Sim, se houver formulário |
| Verba, horas e fornecedores | Priorizar | Sim |

## 2. Ordene o que fazer

1. **Consertar o que impede a conversão:** erro, botão que não funciona, formulário que não chega, exigência legal.
2. **Esclarecer:** quem visita pela primeira vez sabe responder o que é a organização, o que ela oferece a ele, por que escolhê-la e como comprar ou participar? Teste com pessoas do público.
3. **Convencer e converter.**
4. **Atrair mais gente.**

Revise por frente:

| Frente | Confira |
| --- | --- |
| Ser achado | Termos que o público usa, títulos, busca interna se o site for grande |
| Ser entendido | Linguagem direta, menu com nomes conhecidos, visual e tom iguais em todas as páginas |
| Passar confiança | Depoimentos reais e autorizados, credenciais, quem está por trás |
| Fazer agir | Uma chamada clara por página, contatos reunidos num lugar |
| Funcionar | Celular, velocidade e acessibilidade (`site-experiencia`) |
| Aprender | Conversões medidas e alguém que lê |

*Complemento de fora do PEMD:* depoimento inventado ou alterado é propaganda enganosa (Código de Defesa do Consumidor, art. 37).

## 3. Desenhe antes de construir

Rascunhe estrutura e páginas principais (papel ou slides bastam). Dê atenção à página inicial, ao menu e à busca. O rascunho alinha expectativas e não substitui designer nem arquiteto de informação.

Se houver fornecedor, o pedido diz: objetivos, públicos, conversões, páginas, quem escreve o conteúdo, prazo e critérios de aceite (celular, velocidade, acessibilidade, medição). *Complemento:* domínio, hospedagem, contas de medição e código ficam em nome da organização.

## 4. Blog

Só crie se houver quem escreva com regularidade. Diga para que serve (informar, relacionar-se ou guardar conhecimento) e para qual segmento. Especialistas e dirigentes podem assinar. O livro recomenda comentários abertos: combine antes quem modera e em quanto tempo.

## 5. Landing pages

- Um objetivo, um público e uma chamada.
- A página diz o mesmo que o anúncio, e-mail ou publicação que levou até ela.
- O tamanho acompanha o risco da decisão: compra cara ou séria pede mais informação e provas.
- Formulário só com o necessário, com aviso de uso dos dados ([contato direto](../../references/contato-direto.md)).
- *Ajuste de fora do PEMD* (o livro sugere multiplicar páginas com pequenas variações): crie uma página quando a **oferta, o público ou a origem da visita** pedirem outra mensagem, meça cada uma e não prometa aumento por quantidade de páginas. Cópias quase iguais feitas para a busca contrariam as [políticas de spam do Google](https://developers.google.com/search/docs/essentials/spam-policies).
- **Antes de divulgar, faça a conversão inteira** no celular (Android e iPhone) e no computador, até o contato chegar a quem atende.

## 6. Responda rápido

Defina o prazo do primeiro contato, quem faz e o que acontece fora do expediente. Mensagem automática confirma o recebimento, não é atendimento. Antes de propor agendamento on-line ou robô, passe pelas três perguntas de [serviços](../../references/servicos.md), seção 6.

Para saber como está hoje, peça a exportação dos leads com data e hora de entrada e do primeiro contato e rode:

`python3 scripts/tempo_resposta.py ARQUIVO --listar` e depois com `--entrada`, `--contato` e, se houver, `--ganho` e `--valores-ganho`. Se uma coluna trouxer fuso (como `2026-12-08T14:30:00Z`) e a outra não, confirme o fuso do sistema e informe com `--fuso` (padrão `-03:00`, Brasília).

O livro relata ganho grande ao ligar em até uma hora, e um estudo observacional nos EUA aponta a mesma direção ([Oldroyd e outros, 2011](https://hbr.org/2011/03/the-short-life-of-online-sales-leads), não lido na íntegra). Não prometa percentual: meça o do cliente.

## 7. Teste com método

Texto e cor de botão, chamada principal e campos do formulário podem ser testados.

*Complemento de fora do PEMD:* antes, calcule se há visitas suficientes: `python3 scripts/teste_ab.py tamanho --taxa 3 --melhora 20 --visitas-dia 200`. Defina a duração antes e não pare quando o resultado agradar. Depois: `python3 scripts/teste_ab.py resultado --a VISITAS CONVERSOES --b VISITAS CONVERSOES`. O script confere antes se a divisão do tráfego saiu como planejado; se avisar que não saiu, o teste está quebrado. Com pouco tráfego, observe pessoas usando a página e teste mudanças maiores. Não use percentuais de ganho de outros casos como meta. Regras de indicador, duração e registro: seção 5 de `acompanhamento`.

## 8. Busca e anúncios

Trate o SEO como parte do site, com especialista se a busca pesar no negócio.

*Ajuste de fora do PEMD* (com verba muito curta, o livro prioriza o SEO sobre os anúncios): mantenha o básico de SEO sempre e escolha o restante **pelo prazo do objetivo**. O efeito do SEO [pode levar meses](https://developers.google.com/search/docs/fundamentals/seo-starter-guide). Se é preciso vender em poucos meses ou o site é novo, teste anúncios em pequena escala, com a conversão medida, enquanto o SEO amadurece.

*Complemento:* os anúncios tendem a pesar mais em quem ainda não conhece ou compra pouco. Anúncio no próprio nome da marca pode só pagar por quem já chegaria: teste antes de manter ([Blake e outros, 2015](https://doi.org/10.3982/ECTA12423), experimento numa empresa muito conhecida, não lido na íntegra).

## 9. Resuma por prazo e entregue

| Público no site | Curto prazo (3 meses) | Médio prazo (6 meses) | Longo prazo (12 meses) |
| --- | --- | --- | --- |

Siga o modelo de entrega, com correções urgentes, rascunho de estrutura, ações, medidas e responsáveis. Entregue como seção do `16-plano-tatico`, sem arquivo separado, com as ações no formato da tabela de ações do plano (`plano-tatico`, seção 6), com os passos de cada uma na coluna Como. Compare com concorrentes e benchmark e marque quando rever.

## 10. Pronto para avançar quando

- A conversão principal foi testada de ponta a ponta.
- Há prazo de resposta e responsável.
- Cada ação tem objetivo, medida e prazo.
- Quem decide aprovou.

**Próximo passo:** `taticas-redes-sociais`.
