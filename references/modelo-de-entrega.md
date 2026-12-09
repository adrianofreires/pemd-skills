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
- `Pesquisado`: com fonte e data.
- `Estimado`: com a premissa usada.

O que não foi obtido aparece como `Lacuna`. Nunca preencha uma lacuna com suposição sem marca.

Nas tabelas comparativas, a ordem das colunas é: a marca, os concorrentes e, por último e destacado, o benchmark. Use verde para positivo, vermelho para negativo e laranja ou cinza para neutro. A cor nunca vai sozinha: cada nível tem também um símbolo ou palavra própria (por exemplo, `✓ bom`, `~ médio`, `✕ ruim`, `– não se aplica`), com legenda.

## 4. Análise

Problemas, pontos fortes, comparação com concorrentes ou benchmarks e caminhos possíveis. Ideias de ação podem aparecer como sementes; o plano tático vem na Etapa 3. Explicação de causa sem dado que a sustente é hipótese (`Estimado`).

## Conclusão da etapa

Ao terminar o conjunto de análises, consolide os principais achados e os rumos possíveis num resumo único.

## Fechamento

- **Lacunas:** o que falta e quem pode fornecer.
- **Complementos de fora do PEMD:** quais foram usados nesta entrega.
- **Validação:** nome e data de quem aprovou.

## Onde guardar

Quem usa pode nunca ter ligado uma pasta ou um serviço de nuvem ao Claude. Explique em linguagem simples, só o que vale para o caso.

**Pergunte uma vez, no começo do projeto:** guardar no computador ou no Google Drive? Anote a resposta na ficha e não pergunte de novo. Para achar um projeto que já existe, procure na pasta conectada, nos anexos e no Google Drive (se estiver ligado); se não achar, pergunte onde ficou.

### Estrutura e nomes

Use sempre estes nomes. O número é fixo, mesmo que uma entrega seja pulada ou feita fora de ordem. A pasta do cliente usa minúsculas, sem acentos, com hífens.

**Pasta do cliente primeiro.** Antes de criar qualquer documento, confirme o nome do cliente e encontre ou crie `PEMD/nome-do-cliente`. A ficha, as pastas das etapas e `dados/` ficam sempre dentro dela, nunca direto em `PEMD`. Anote o caminho na ficha. Se encontrar entregas soltas em `PEMD` (sem a pasta do cliente), avise e pergunte se pode movê-las para a pasta do cliente.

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
    │   ├── 01-dna-organizacional
    │   ├── 02-objetivos
    │   ├── 03-orientacoes-estrategicas
    │   ├── 04-fatores-criticos
    │   └── 05-kpis
    ├── 3-plano-tatico/
    │   ├── 01-plano-tatico
    │   ├── 02-taticas-cliente
    │   ├── 03-taticas-prospects
    │   ├── 04-taticas-revendedores
    │   ├── 05-taticas-imprensa-influenciadores
    │   ├── 06-taticas-colaboradores
    │   ├── 07-taticas-talentos
    │   ├── 08-taticas-site
    │   ├── 09-taticas-redes-sociais
    │   ├── 10-taticas-midia-paga
    │   ├── 11-viabilidade
    │   └── 12-acompanhamento
    └── dados/          (exportações e planilhas recebidas)
```

No computador, as entregas e a ficha são arquivos `.md`. No Google Drive, são Documentos Google.

### Versões

- Rascunho em andamento e a ficha são atualizados no mesmo arquivo. Não crie `-v2` só para corrigir ou completar um rascunho.
- Para refazer uma entrega concluída ou validada, crie outra com `-v2`, `-v3` e assim por diante. Não apague nem escreva por cima da anterior.
- A ficha aponta sempre para a versão mais nova.

### No computador

A pasta pode estar dentro do Google Drive, OneDrive ou Dropbox sincronizado: funciona do mesmo jeito.

- **Há uma pasta conectada:** crie você mesmo o que faltar e grave os arquivos. Diga onde ficaram.
- **Não há:** com plano pago e o aplicativo Claude para computador, peça que a pessoa crie uma pasta `PEMD` (uma só serve para todos os clientes), clique em **+** na conversa, escolha **Add folder** (adicionar pasta) e selecione-a. Para não expor um cliente na conversa de outro, ela pode conectar só a pasta do cliente. Se numa conversa nova a pasta não aparecer para você, peça para conectar de novo.

### No Google Drive, pelo conector

Se você não tiver as ferramentas do Drive, peça que a pessoa clique em **+**, depois em **Connectors**, ative o Google Drive (e o Google Docs, se aparecer) e entre com a conta Google. Em conta de empresa, o responsável pode precisar liberar antes.

- Antes de criar a pasta `PEMD` ou a do cliente, procure se já existe, para não duplicar.
- **Trabalhe só dentro da pasta `PEMD`.** O conector enxerga mais que isso: não busque nem abra outros arquivos sem a pessoa pedir.
- Crie documentos com títulos e tabelas formatados e confira, depois de criar, se ficaram legíveis.
- **Para editar documentos, use o conector Google Docs.** O conector do Google Drive cria e lê documentos, mas não altera o conteúdo. Se você não tiver as ferramentas do Google Docs, peça uma vez, no começo, que a pessoa ative o conector **Google Docs** em **+** > **Connectors**. Com ele, atualize a ficha e os rascunhos no mesmo documento.
- Só sem o conector Google Docs: crie uma nova versão (inclusive da ficha, valendo a de número maior), diga que a anterior pode ser apagada pela própria pessoa e lembre que o conector evitaria as cópias. Nunca mande a versão anterior para a lixeira.
- Não compartilhe arquivos, não mude permissões e não mova nada para a lixeira sem a pessoa pedir.
- Para calcular CAC e ROAS, baixe o arquivo inteiro de `dados/` para executar o script. Se só conseguir ler um trecho, peça que a pessoa anexe o arquivo.

### Sem pasta e sem Drive

Entregue a ficha e cada entrega como arquivos para baixar. Se não puder criar arquivos, entregue o texto para copiar. Peça que a pessoa guarde os arquivos numa pasta por cliente e, na próxima conversa, anexe a ficha mais nova e as entregas que a skill pedir.

### Sempre

- Só diga que salvou o que de fato gravou.
- Para enviar ao cliente, ofereça a entrega em Word ou PDF.
- Dados de clientes nunca vão para o repositório do plugin.
