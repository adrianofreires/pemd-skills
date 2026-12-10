# Pesquisa com clientes e públicos

*Complemento de fora do PEMD (Yanaze, cap. 12, com ajustes D63 e D64).* Use quando uma skill pedir para confirmar algo com pesquisa, enquete ou entrevista. Siga também a regra 11 de [regras das skills](regras-das-skills.md): toda pesquisa fica rastreável.

## 1. Comece pela decisão

Escreva a decisão que a pesquisa vai apoiar e a pergunta, em uma ou duas frases ("Vale abrir uma linha para clínicas veterinárias?"). Depois procure, nesta ordem, o que já existe:

1. **Dados da própria organização:** CRM, vendas, atendimento, motivos de ganho e perda, avaliações.
2. **Dados de terceiros:** IBGE, associações do setor, estudos publicados. Confira data, método e se mediram a mesma coisa.
3. **Pesquisa nova**, só para o que os dois primeiros não respondem.

Se a decisão não mudaria com nenhuma resposta possível, não pesquise.

**Quanto vale pesquisar.** *Complemento de fora do PEMD (Farris e outros, cap. 13).* Antes de uma pesquisa cara, faça a conta:

1. Liste as opções de decisão e os cenários possíveis, com a chance de cada um (estimada, marcada como `Estimado`).
2. Estime o resultado de cada opção em cada cenário.
3. **Sem pesquisa:** escolha a opção de maior média ponderada pelas chances.
4. **Com a resposta certa:** em cada cenário, fique com a melhor opção daquele cenário e faça a média ponderada.
5. A diferença entre 4 e 3 é o máximo que faz sentido pagar por uma pesquisa perfeita. Pesquisa real erra, então vale menos que isso.

Exemplo ilustrativo: duas campanhas. A ousada rende R$ 100 mil se o público aceitar (60% de chance) e perde R$ 50 mil se rejeitar; a segura rende R$ 30 mil nos dois casos. Sem pesquisa, a ousada vale em média R$ 40 mil (0,6 × 100 − 0,4 × 50) e é a escolhida. Sabendo a resposta, escolhe-se a ousada quando aceitam e a segura quando rejeitam: 0,6 × 100 + 0,4 × 30 = R$ 72 mil. A informação perfeita vale até R$ 32 mil.

## 2. Escolha o tipo pela pergunta

| Pergunta | Tipo | Como |
| --- | --- | --- |
| Não sei como escolhem, compram e usam | Qualitativa | Entrevistas individuais; grupo só se o tema puder ser discutido entre estranhos |
| Quero saber quanto cada motivo pesa | Quantitativa | Questionário com ordenação ou distribuição de 100 pontos (veja `competidores`) |
| Quantos segmentos existem e de que tamanho | Quantitativa | Dados de comportamento do CRM primeiro; questionário só para o que falta |
| Como a marca é vista ao lado das outras | Qualitativa, depois quantitativa | Entrevistas para descobrir os atributos; questionário para medir, comparando usuários de cada marca entre si, porque quem usa avalia melhor |
| A marca melhora com o tempo? | Quantitativa repetida | Mesmas perguntas, mesmo tipo de amostra e mesma época do ano, ligadas a `kpis` |
| O atendimento segue o combinado? | Observação | Cliente oculto, como em `atendimento-relacionamento` |
| O que dizem em público | Análise de conversas | `analise-sentimento` |
| A campanha causou a venda? | Teste | Grupo ou região sem a ação, como em `acompanhamento` |
| Quanto cobrar | Teste | Preço real em região, canal ou período, como em `viabilidade`; "quanto você pagaria" erra |
| A ideia nova vai vender? | Teste com comportamento | Pré-venda, lista de espera ou página de teste; intenção declarada não é compra |

## 3. Qualitativa

- **Quantas:** *ajuste de fora do PEMD (D63):* planeje de 9 a 17 entrevistas, ou de 4 a 8 grupos, por segmento parecido. Pare quando as últimas não trouxerem temas novos e registre quantas foram feitas. Públicos muito diferentes entre si pedem mais.
- **Quem:** recrute por perguntas-filtro ligadas ao critério do segmento. Inclua quem não comprou ou deixou de comprar.
- **Roteiro:** uma lista de temas, não um questionário. Perguntas abertas, sobre fatos recentes ("conte a última vez que..."), sem sugerir resposta. Teste o roteiro em uma ou duas conversas antes.
- **Registro:** grave só com autorização. Transcreva, separe por tema e guarde as frases que sustentam cada achado.
- **Leitura:** relate o que apareceu e com que força, nunca porcentagem do público. O que a qualitativa descobre é hipótese para medir ou testar.

## 4. Quantitativa

- **Universo:** diga quem a pesquisa representa (clientes ativos, compradores da categoria na cidade, decisores de compra de um setor).
- **Amostra sorteada ou por adesão:** só a amostra sorteada de uma lista completa do universo tem margem de erro. Enquete aberta, lista de quem quis responder e painel on-line por adesão são indicação, sem margem de erro (D64).
- **Margem de erro, quando couber:** em pontos percentuais, cerca de 1,96 × √(p × (1 − p) ÷ n). É maior perto de 50%: com 400 respostas, cerca de 4,9 pontos; com 1.000, cerca de 3,1. Cada subgrupo que for comparado precisa ter respostas suficientes por si.
- **Taxa de resposta:** informe quantos foram convidados e quantos responderam. Quem responde pode ser diferente de quem não responde.
- **Questionário:** uma ideia por pergunta, palavras do público, opções que cobrem todos os casos (inclusive "não sei"), perguntas de interesse antes das de perfil. Teste com algumas pessoas do público, pedindo que expliquem como entenderam cada pergunta.

## 5. Limpe as respostas antes de ler

*Complemento de fora do PEMD (Yanaze, cap. 12):*

- Respostas repetidas da mesma pessoa.
- Tempo muito abaixo do normal para ler as perguntas.
- Mesma opção marcada em todas as perguntas de uma grade.
- Pergunta de atenção errada ("marque 'concordo totalmente' nesta linha").
- Contradições entre perguntas.

Registre quantas respostas saíram e por qual motivo.

## 6. Dados pessoais

- Diga no início quem pergunta, para quê, por quanto tempo os dados ficam guardados e como pedir exclusão ([LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)).
- Colete só o necessário. Separe a identificação das respostas assim que possível e analise sem nome. E-mail, telefone e endereço IP são dados pessoais.
- Saúde, religião, opinião política e outros dados sensíveis só nas hipóteses do art. 11 da LGPD; prefira não perguntar.
- Prêmio por sorteio entre quem responde pode cair nas regras de promoção comercial (veja `taticas-prospects`, seção 6). Brinde igual para todos evita a questão.

## 7. Registro

| Campo | Conteúdo |
| --- | --- |
| Decisão e pergunta | |
| Tipo e formato | Entrevista, grupo, questionário, teste |
| Universo e como foram escolhidos | |
| Quantos convidados, quantos responderam, quantos ficaram após a limpeza | |
| Perguntas ou roteiro | Anexo |
| Quem perguntou e quando | |
| Principais achados e força de cada um | |
| O que não dá para concluir | |

A conclusão diz o que a pesquisa encontrou e como pode ser usado. A decisão continua com quem decide.
