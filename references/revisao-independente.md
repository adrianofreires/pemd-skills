# Revisão independente

Como pedir a revisão de quem não fez o trabalho. Todo este arquivo é *complemento de fora do PEMD*. O que o revisor julga e como responde está em [agents/revisor.md](../agents/revisor.md).

## Quando

- **Diagnóstico:** antes de entregar uma análise com variáveis priorizadas (macro-peste, auditorias e SWOT), como manda a seção 6 de [fontes.md](fontes.md).
- **Etapa 2:** no fim do Direcionamento, com o `15-kpis` pronto.
- **Plano tático:** com o `16-plano-tatico` fechado, viabilidade incluída.

Nas Etapas 2 e 3, faça a revisão antes da conferência entre entregas do [modelo de entrega](modelo-de-entrega.md): as correções que o revisor provocar mudam o texto que o conferente vai ler.

## O que mandar

Salve numa pasta de trabalho fora da pasta do cliente e de qualquer repositório, cópias em texto com quebras de linha.

**Diagnóstico:**
- A tabela das variáveis priorizadas: crença, implicações, evidência, evidência contrária e explicações alternativas.
- Os dados internos do cliente que a análise usou, só agregados, sem nomes nem contatos.
- As respostas de contexto local, com quem respondeu.
- A lista de fontes com o tipo de cada uma.

**Etapas 2 e 3:** a `10-swot`, as entregas da etapa (do `11` ao `15`; no plano tático, também o `16`) e a ficha do projeto.

Inclua um `LEIA-ME.md` curto: o que é o projeto, o que se pede revisar e quais arquivos não estão na pasta. Não mande a conversa, os rascunhos anteriores nem a sua opinião sobre o que está certo. O revisor precisa chegar sem a história que o autor montou.

## Como pedir

- **Com subagente:** chame o agente `revisor` deste plugin e passe a ele só o caminho da pasta. Ele lê os arquivos e pode abrir fontes na web, mas não escreve nada. O Claude pode pedir sua permissão para abrir páginas.
- **Sem subagente** (por exemplo, no chat comum): releia o material como revisor cético, seguindo [agents/revisor.md](../agents/revisor.md), e diga na entrega que a revisão foi do próprio autor.

## O que o autor faz com a revisão

- Leva a tabela à pessoa e corrige só o que ela aprovar. As perguntas de contexto local vão para quem pode respondê-las.
- Registra na entrega, numa tabela curta, cada ponto de gravidade alta ou média: aceito ou não, e por quê. Na ficha, registra a data da revisão e o que ficou aberto.
- Não descarta um ponto só porque discorda: precisa dizer qual evidência o contradiz.
