# Modelo de entrega

Toda skill entrega neste formato. Escreva em linguagem simples, curta e visual, para quem não é de Marketing.

## Cabeçalho

Cliente, objeto do PEMD, etapa, data, versão e quem preparou.

## Resumo

Comece pelos principais achados, antes dos detalhes. Muitos leitores param aqui.

## 1. O que foi feito

Uma ou duas frases.

## 2. Método

Fontes consultadas, ferramentas e período coberto.

## 3. Dados

Tabelas, listas, gráficos e capturas de tela, ainda sem interpretar. Toda figura ou tabela leva fonte e data.

Cada informação leva uma marca:

- `Informado`: veio do usuário ou do cliente.
- `Pesquisado`: com fonte e data, seguindo as regras de [fontes.md](fontes.md).
- `Estimado`: com a premissa usada.

O que não foi obtido aparece como `Lacuna`. Nunca preencha uma lacuna com suposição sem marca.

Nas tabelas comparativas, a ordem das colunas é: a marca, os concorrentes e, por último e destacado, o benchmark. No Google Docs ou Word, use verde para positivo, vermelho para negativo e laranja ou cinza para neutro. A cor nunca vai sozinha: cada nível tem também um símbolo ou palavra própria (por exemplo, `✓ bom`, `~ médio`, `✕ ruim`, `– não se aplica`), com legenda. Em arquivos `.md`, use apenas os símbolos e palavras, sem HTML de cor.

## 4. Análise

Problemas, pontos fortes, comparação com concorrentes ou benchmarks e caminhos possíveis. Ideias de ação podem aparecer como sementes; o plano tático vem na Etapa 3. Explicação de causa sem dado que a sustente é hipótese (`Estimado`).

## Conclusão da etapa

Inclua esta seção apenas na entrega que fecha cada etapa (`04-portfolio-canais`, `10-swot`, `15-kpis` e `17-acompanhamento`), consolidando os principais achados e os rumos possíveis num resumo único.

## Fechamento

- **Lacunas:** o que falta e quem pode fornecer.
- **Complementos de fora do PEMD:** quais foram usados nesta entrega.
- **Validação:** nome e data de quem aprovou.

## Onde guardar

Quem usa pode nunca ter ligado uma pasta ou um serviço de nuvem ao Claude. Explique em linguagem simples, só o que vale para o caso.

**Pergunte uma vez, no começo do projeto:** guardar no computador ou no Google Drive? Anote a resposta na ficha e não pergunte de novo. Para achar um projeto que já existe, procure na pasta conectada, nos anexos e no Google Drive (se estiver ligado); se não achar, pergunte onde ficou.

### Estrutura e nomes

Use sempre estes nomes. O número é fixo, mesmo que uma entrega seja pulada ou feita fora de ordem: a entrega pulada fica com o número dela, sem arquivo, as seguintes não mudam de número, e a ficha marca a skill como `não se aplica`, com o motivo. O Setup tem numeração própria (01 a 04); do Diagnóstico em diante a numeração continua de uma etapa para a outra (01 a 17), para que o número de cada entrega não se repita (decisão do dono do projeto). Projeto que já usa outra numeração mantém os nomes que tem: a ficha aponta para o arquivo que vale. A pasta do cliente usa minúsculas, sem acentos, com hífens.

**Pasta do cliente primeiro.** Antes de criar qualquer documento, confirme o nome do cliente e encontre ou crie `PEMD/nome-do-cliente`. A ficha, as pastas das etapas e `dados/` ficam sempre dentro dela, nunca direto em `PEMD`. Anote o caminho na ficha. Se a pessoa já guarda tudo do cliente numa pasta própria e quer o PEMD dentro dela (`nome-do-cliente/PEMD`), use essa: ali, a pasta `PEMD` faz o papel da pasta do cliente. Se encontrar entregas soltas numa pasta `PEMD` que serve a vários clientes, avise e pergunte se pode movê-las para a pasta do cliente.

```
PEMD/
└── nome-do-cliente/
    ├── ficha-do-projeto
    ├── 0-setup/
    │   ├── 01-marca-alvo
    │   ├── 02-stakeholders
    │   ├── 03-competidores
    │   └── 04-portfolio-canais
    ├── 1-diagnostico/
    │   ├── 01-macro-peste
    │   ├── 02-capacidades-internas
    │   ├── 03-atendimento-relacionamento
    │   ├── 04-site-trafego
    │   ├── 05-site-experiencia
    │   ├── 06-site-seo
    │   ├── 07-auditoria-midia-paga
    │   ├── 08-auditoria-social
    │   ├── 09-analise-sentimento
    │   └── 10-swot
    ├── 2-direcionamento/
    │   ├── 11-dna-organizacional
    │   ├── 12-objetivos
    │   ├── 13-orientacoes-estrategicas
    │   ├── 14-fatores-criticos
    │   └── 15-kpis
    ├── 3-plano-tatico/
    │   ├── 16-plano-tatico   (com as táticas e a viabilidade, cada uma numa seção)
    │   └── 17-acompanhamento
    └── dados/          (exportações e planilhas recebidas)
```

Na Etapa 3, as skills `taticas-*` e `viabilidade` não criam arquivo próprio: cada uma escreve sua seção no `16-plano-tatico` (decisão do dono do projeto). Na ficha, a linha de cada skill aponta para a seção.

No computador, as entregas e a ficha são arquivos `.md`. No Google Drive, são Documentos Google.

### Versões

- Rascunho em andamento e a ficha são atualizados no mesmo arquivo. Não crie `-v2` só para corrigir ou completar um rascunho.
- **No Google Drive, com o conector Google Docs:** os nomes não levam número de versão. Para refazer uma entrega concluída ou validada, edite o mesmo documento: o histórico de versões do Google guarda o estado anterior. Registre no fim do documento, em uma linha, a data e o que mudou.
- **Comentários antes de reescrever:** antes de reescrever boa parte de um documento que tem comentários abertos, leia os comentários, responda cada um no próprio comentário e incorpore o que eles trazem. O texto reescrito solta os comentários do trecho em que estavam, e a pessoa perde a ligação entre o que perguntou e onde a resposta foi parar. Na entrega, diga onde cada comentário foi atendido.
- **No computador, ou no Drive sem o conector Google Docs:** para refazer uma entrega concluída ou validada, crie outra com `-v2`, `-v3` e assim por diante. Não apague nem escreva por cima da anterior.
- **Conteúdo novo em entrega validada** (uma seção, uma planilha nova, uma análise a mais) volta a situação da entrega para `rascunho` na ficha, com a nota do que entrou, até a pessoa validar de novo. Corrigir erro de digitação não conta.
- A ficha aponta sempre para o arquivo que vale, com o nome que ele tem na pasta.

### No computador

A pasta pode estar dentro do Google Drive, OneDrive ou Dropbox sincronizado: funciona do mesmo jeito.

- **Há uma pasta conectada:** crie você mesmo o que faltar e grave os arquivos. Diga onde ficaram.
- **Não há:** com plano pago e o aplicativo Claude para computador, peça que a pessoa crie uma pasta `PEMD` (uma só serve para todos os clientes), clique em **+** na conversa, escolha **Add folder** (adicionar pasta) e selecione-a. Para não expor um cliente na conversa de outro, ela pode conectar só a pasta do cliente. Se numa conversa nova a pasta não aparecer para você, peça para conectar de novo.

### No Google Drive, pelo conector

Se você não tiver as ferramentas do Drive, peça que a pessoa clique em **+**, depois em **Connectors**, ative o Google Drive (e o Google Docs, se aparecer) e entre com a conta Google. Em conta de empresa, o responsável pode precisar liberar antes.

- Antes de criar a pasta `PEMD` ou a do cliente, procure se já existe, para não duplicar.
- **Trabalhe só dentro da pasta `PEMD`.** O conector enxerga mais que isso: não busque nem abra outros arquivos sem a pessoa pedir.
- Crie documentos com títulos e tabelas formatados e confira, depois de criar, se ficaram legíveis.
- **Para editar documentos, use o conector Google Docs.** O conector do Google Drive cria e lê documentos, mas não altera o conteúdo. **Antes de criar o primeiro documento,** confira se você tem as ferramentas do Google Docs. Se não tiver, peça que a pessoa ative o conector **Google Docs** em **+** > **Connectors** e espere a resposta: sem ele, cada correção vira uma cópia. Com ele, atualize a ficha e os rascunhos no mesmo documento.
- A pessoa pode renomear ou apagar arquivos no Drive. Antes de atualizar a ficha, liste a pasta do cliente e use os nomes que estão lá.
- Só sem o conector Google Docs: crie uma nova versão (inclusive da ficha, valendo a de número maior), diga que a anterior pode ser apagada pela própria pessoa e lembre que o conector evitaria as cópias. Nunca mande a versão anterior para a lixeira.
- Não compartilhe arquivos, não mude permissões e não mova nada para a lixeira sem a pessoa pedir.
- Para calcular CAC e ROAS, baixe o arquivo inteiro de `dados/` para executar o script. Se só conseguir ler um trecho, peça que a pessoa anexe o arquivo.

### Sem pasta e sem Drive

Entregue a ficha e cada entrega como arquivos para baixar. Se não puder criar arquivos, entregue o texto para copiar. Peça que a pessoa guarde os arquivos numa pasta por cliente e, na próxima conversa, anexe a ficha mais nova e as entregas que a skill pedir.

### Conferência da entrega

Ao fim de cada skill, antes de dizer que acabou, releia o que ela escreveu e confira (*complemento de fora do PEMD*). Vale também quando a skill só acrescentou uma seção a um documento que continua aberto, como as táticas no `16-plano-tatico`: a conferência não espera o documento fechar.

- **Afirmações legais:** procure toda frase com "vedado", "proibido", "permitido", "obrigatório", "exige", ou com nome de lei, resolução, conselho ou artigo. Cada uma precisa bater com a seção Regras conferidas da ficha: mesma norma, mesmo artigo, mesma situação. O que está como "pergunta ao órgão" se escreve assim, nunca como proibição certa. O que não está na tabela, confira no texto oficial e registre (regra 20 de [regras das skills](regras-das-skills.md)) ou marque como não conferido.
- **Números de outras entregas:** use o valor que vale hoje. Se a `10-swot` tiver a tabela Divergências entre entregas, vale o número adotado ali; senão, o da entrega mais recente que corrigiu a anterior. Leve junto o período, a fonte e a ressalva. Se dois valores do mesmo dado aparecerem na entrega, explique a diferença ou fique com um.
- **Mesma unidade:** contagem que entra em meta ou indicador (clientes, contratos, pagadores, contatos) usa a mesma unidade em todas as entregas. Se mudar, por exemplo duas empresas do mesmo dono contadas como dois clientes num lugar e como um pagador em outro, diga qual unidade vale em cada uma.
- **Decisão ou dado novo que muda um número:** procure o valor antigo no documento inteiro (texto, tabelas, cenários e saídas de script) e na ficha. Troque cada ocorrência, refaça as contas que dependiam dele e diga no texto qual cenário vale. Entregas anteriores que ficaram desatualizadas entram na ficha como correção pendente, com o valor novo e a fonte.
- **Citação de outras entregas:** cite pelo nome completo do arquivo (`07-auditoria-midia-paga`). As do Setup levam o prefixo `setup/` (`setup/01-marca-alvo`, diferente de `01-macro-peste`), porque 01 a 04 existem no Setup e no Diagnóstico. O prefixo é um rótulo, não um caminho: o arquivo continua em `0-setup/`, e a pasta não muda de nome. Em tabelas, o número sozinho basta de 05 em diante.

### Conferência das regras

Confira no texto oficial as regras que o projeto usa (*complemento de fora do PEMD*, a serviço da regra 20 de [regras-das-skills.md](regras-das-skills.md)):

- **Quando:** antes de sair uma ação que dependa de uma regra (mensagem a cliente, publicação, campanha) e no fim do Diagnóstico, da Etapa 2 e do plano tático, para as regras da ficha que não estão como `vale` e as que as entregas afirmam sem estar na ficha.
- **Com subagente:** salve numa pasta de trabalho fora da pasta do cliente e de qualquer repositório, cópias em texto da ficha e das entregas que usam as regras, com um `LEIA-ME.md` curto dizendo o que conferir. Chame o agente `verificador` deste plugin e passe a ele só o caminho da pasta. Ele lê os arquivos e abre os textos oficiais na web, mas não escreve nada. O Claude pode pedir permissão para cada site; quem usa sempre o plugin pode liberar nas configurações os sites oficiais (Planalto, Senado, gov.br, centrais de ajuda das plataformas).
- **Sem subagente:** siga você mesmo [agents/verificador.md](../agents/verificador.md) e diga na entrega que a conferência foi feita na mesma conversa.
- **Links que falharam:** tente abri-los no navegador, se houver um nesta sessão; se não, passe a lista à pessoa.

Leve a tabela à pessoa. Corrija só o que ela aprovar, atualize a seção Regras conferidas da ficha com link, data e situação, e transforme em pergunta ao órgão, ao contador ou a um advogado o que depender de leitura jurídica. Isto não é parecer jurídico.

### Conferência entre entregas

No fim de cada etapa (`04-portfolio-canais`, que fecha o Setup, `10-swot`, `15-kpis`, `16-plano-tatico` fechado e `17-acompanhamento`) e antes de marcar o projeto ou uma entrega como validada, confira o projeto inteiro (*complemento de fora do PEMD*):

- **Com subagente:** salve numa pasta de trabalho fora da pasta do cliente e de qualquer repositório, uma cópia em texto de cada arquivo: as entregas, a ficha, os comentários abertos de cada documento e, se houver, os arquivos da versão resumida. Cada cópia com quebras de linha (de um Google Doc, o texto que o conector devolve, não o JSON numa linha só). Chame o agente `conferente` deste plugin e passe a ele só o caminho dessa pasta, nada da conversa. Ele tem só ferramentas de leitura de arquivos e devolve uma tabela de divergências.
- **Sem subagente** (por exemplo, no chat comum): siga você mesmo as instruções de [agents/conferente.md](../agents/conferente.md), relendo os arquivos agora, e diga na entrega que a conferência foi feita na mesma conversa.

Leve a tabela à pessoa. Corrija só o que ela aprovar; o que estiver como "decidir" vira pergunta. Registre na ficha a data da conferência e o que ficou aberto.

No fim da Etapa 2 e com o plano tático fechado, faça antes a [revisão independente](revisao-independente.md) e, em seguida, a conferência das regras: cada uma muda o texto que a próxima lê. A ordem é revisor, verificador e conferente.

### Conferência da ficha

Ao terminar cada skill, antes de dizer que acabou, confira a ficha (*complemento de fora do PEMD*):

- **Coerência:** "Onde estamos", Entregas, Decisões e Lacunas dizem a mesma coisa. Nada aparece aprovado num lugar e pendente em outro.
- **Arquivos:** cada arquivo citado em Entregas existe na pasta com esse nome.
- **Lacunas:** as lacunas abertas da entrega estão também na ficha; as resolvidas ficam marcadas como fechadas, com a data.
- **Regras conferidas:** toda afirmação legal da entrega bate com a seção Regras conferidas da ficha, e as regras novas foram registradas lá.
- **Tabela:** uma linha por skill, sem juntar várias numa célula.
- **Quem decidiu:** registre quem decidiu de fato. Proposta do Claude aceita pela pessoa fica como "[pessoa], por proposta do Claude".
- **Modelo:** se faltar alguma linha ou seção do [modelo da ficha](ficha-do-projeto.md) atual, acrescente sem apagar nada.

Corrija o que achar e diga em uma linha o que mudou.

### Sempre

- Só diga que salvou o que de fato gravou.
- Para enviar ao cliente, ofereça a entrega em Word ou PDF.
- Dados de clientes nunca vão para o repositório do plugin.
