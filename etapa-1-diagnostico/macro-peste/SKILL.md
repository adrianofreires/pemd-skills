---
name: macro-peste
description: Etapa 1 do PEMD, análise do macroambiente com os fatores PESTE. Use quando o usuário quiser fazer uma análise PEST, PESTE ou PESTEL, levantar fatores políticos, legais, econômicos, socioculturais, tecnológicos e naturais, montar cenários ou identificar oportunidades e ameaças externas de um cliente.
---

# Macroambiente: PESTE (Etapa 1)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

O macroambiente reúne o que a organização não controla e que afeta todo o setor. É a primeira análise do Diagnóstico e alimenta as oportunidades e ameaças da SWOT.

Em análises completas, prefira rodar em **duas sessões**: a pesquisa enche a conversa de páginas lidas, e com o contexto muito longo os detalhes do começo se perdem. A Sessão 1 cobre os passos 3.0 a 3.3 (mapa de fontes, lista longa e perguntas de contexto local); a Sessão 2 cobre os passos 3.4 a 3.8 (priorização, crenças, cenários, revisão independente e conferência humana).

**Passagem entre as sessões.** A sessão nova não lembra da anterior. Antes de encerrar a Sessão 1, salve na própria entrega `01-macro-peste`, como `rascunho`: o mapa de fontes, a lista longa com fonte, tipo e data de cada variável, e as respostas de contexto local, com quem respondeu. Na ficha, registre "macro-peste: Sessão 1 concluída em [data]; falta a Sessão 2". A Sessão 2 começa lendo esse rascunho e a ficha, e não refaz a pesquisa: só procura de novo o que tiver data marcada para sair ou o que o rascunho deixou como lacuna.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Objeto do PEMD aprovado (Etapa 0) | Limitar a análise | Sim |
| Setor e lugares onde atua (cidade, estado, países) | Escolher fontes e leis | Sim |
| Horizonte do plano | Separar o que pesa agora do que é distante | Sim |
| Órgãos reguladores, conselhos de classe, associações ou boletins técnicos do setor | Montar o mapa de fontes do setor | Sim |
| Quem valida questões legais | Não decidir lei sem especialista | Recomendado |
| Mudanças que o cliente já sente ou teme | Hipóteses iniciais | Recomendado |
| Vendas, custos e sazonalidade por período | Ver efeitos externos nos números | Opcional |
| Tempo disponível | Ajustar a profundidade | Sim |

Sem a Etapa 0, avise que o resultado é rascunho. Se a Etapa 0 existe mas a ficha não registra a aprovação do Objeto, siga a regra 18.

## 2. Fontes

Esta análise pesa sobre toda a estratégia. Antes da primeira busca, leia [fontes.md](../../references/fontes.md) e siga as regras dele. As que mais pesam aqui (*complemento de fora do PEMD*):

- **Comece pelas fontes primárias** da tabela estrutural do `fontes.md` e pelo **Mapa de fontes do setor** (passo 3.0). Imprensa só depois, sempre indo à origem do dado.
- **Barra mais alta em temas críticos:** leis, normas de conselho, impostos, saúde, finanças e políticas de plataforma exigem fonte **Oficial**, **Técnica** ou **Produtor** no texto vigente.
- **Variável priorizada só com base forte:** fonte oficial, técnica ou produtora, ou duas fontes independentes (nos temas não críticos). Sem isso, volta para a lista longa ou fica como lacuna.
- **Reputação independente:** estudo de fornecedor ou consultoria continua sendo fonte **Interessada** (com quem pagou/vende declarado) até confirmação independente.
- **Previsão com dono e consenso** (quem previu, quando, qual faixa) e **pesquisa com ficha** (quem fez, quem pagou, amostra, pergunta).
- **Procure a evidência contrária** de cada variável priorizada e registre se há consenso ou divergência entre boas fontes.
- **Use as palavras da fonte e guarde o trecho literal:** não chame de recorde, inédito ou o maior o que a fonte não chamou, e copie 1 a 2 linhas literais da fonte original para a conferência humana (`Ctrl+F` / `Cmd+F`).
- **Antes de marcar como lacuna um dado com data marcada para sair** (decisão do Copom, índice do mês), procure de novo: pode já ter saído.
- **Sem fonte forte, lacuna.** Não preencha com fonte fraca.

Fonte boa não basta: interprete com as armadilhas da seção 5 do `fontes.md`, sobretudo ao usar dados internos do cliente.

## 3. Passo a passo

### 3.0 Mapa de fontes do setor e temas críticos

Antes de abrir a lista longa, feche a cobertura com o usuário em uma tabela curta (*complemento de fora do PEMD*):

1. Liste de **3 a 5 fontes-mãe do setor** (órgão regulador, conselho de classe, associação ou sindicato patronal, boletim técnico de referência) que se somam às fontes estruturais da seção 3 do `fontes.md`.
2. Marque quais fatores são **temas críticos** para este negócio (impacto legal, regulatório, tributário, sanitário ou financeiro direto).

| Fator | Tema crítico para o cliente? | Fontes-mãe obrigatórias (estruturais + setor) |
| --- | --- | --- |

Consultadas essas fontes, a cobertura está fechada: o objetivo é cobrir as referências autoritativas do setor, não vasculhar toda a internet.

### 3.1 Lista longa

Levante de 8 a 12 variáveis por fator, priorizando o que toca o digital. Se um fator ficar com menos, registre o motivo.

| Fator | O que olhar |
| --- | --- |
| Políticos e legais | Leis do negócio, trabalhistas, tributárias, de consumo, ambientais e de acessibilidade; proteção de dados; agências, conselhos e autorregulação (como o CONAR); sindicatos e grupos de pressão; estabilidade política; leis de outros países, se houver atuação fora |
| Econômicos | Poder de compra e padrão de gasto, juros, inflação, emprego, renda, impostos, câmbio, PIB, custo de energia e de conexão |
| Socioculturais | Barreiras ao uso da internet (benefício percebido, confiança, habilidade, custo), valores e estilo de vida, idade e escolaridade da população, exclusão digital, diferenças regionais e culturais, linguagem e tom, diversidade |
| Tecnológicos | Novas tecnologias e produtos, inteligência artificial, automação de marketing, nuvem, mudanças em plataformas, diferenças de tecnologia entre concorrentes |
| Naturais | Clima e eventos extremos, matérias-primas, água e energia, poluição, crises sanitárias |

Políticos e legais ficam juntos; separe se fizer sentido para o cliente.

Se puder abrir subagentes, passe a pesquisa de cada fator ao agente `pesquisador`, em paralelo, como diz a seção 3 do `fontes.md`. A classificação, o contexto local e a priorização (3.2 a 3.4) continuam com você.

### 3.2 Classifique e encaminhe

- Marque cada variável como **oportunidade** ou **ameaça** para esta organização.
- O que for relevante mas fora da alçada do Marketing vai para o responsável, com o registro de quem recebeu.
- Ligue os fatores entre si: uma mudança tecnológica costuma mexer em leis, costumes e economia.

### 3.3 Pergunte o contexto local

Antes de priorizar, mostre à pessoa a lista longa com a leitura provisória de cada variável e faça, numa mensagem só, as perguntas que a pesquisa não responde (*complemento de fora do PEMD*):

- **Calendário:** a cidade ou a região tem temporada (turismo, safra, festas, férias) ou eventos que mudam a procura?
- **Economia local:** quem são os grandes empregadores e o que mudou há pouco (abertura ou fechamento de empresa, obra, demissões)?
- **Presença da marca:** há algo atípico, como ficha errada no Google, perfil novo, conta bloqueada, mudança de endereço ou campanha parada?
- **Números internos:** os números que vou usar têm alguma explicação conhecida (pouco tempo de vida, mudança de registro, sistema novo)?
- **O que já é feito:** das ações que parecem óbvias (lembrete, retorno, pedido de avaliação), quais já existem e como estão indo?
- **Público real:** de onde vêm os clientes, quem paga (particular, convênio, empresa) e que perfil de renda a equipe percebe?
- **O que não bate:** alguma leitura provisória contradiz o que vocês veem no dia a dia?

Registre as respostas como `Informado`, com quem respondeu. O que ficar sem resposta vira lacuna, e a variável que depende dela não sobe para priorizada com base forte.

### 3.4 Priorize

Reconheça todas as variáveis, mas detalhe **de 3 a 5 por fator** (em microempresas, reduza a quantidade e registre o corte).

Para escolher, passe por dois filtros (*complemento de fora do PEMD*):

1. **Filtro de decisão:** "Se isso acontecer no horizonte do plano, qual decisão de marketing muda?" Sem decisão concreta afetada, fica na lista longa.
2. **Notas de 1 a 5** para o impacto e para a chance de acontecer dentro do horizonte.

### 3.5 Crenças, implicações e o que fazer

Para cada variável priorizada:

| Crença (o que deve acontecer no horizonte) | Implicações para a organização e o mercado | O que precisa estar na estratégia | Evidência (fonte, tipo e data) | Evidência contrária, consenso e explicações alternativas | Sinal a acompanhar |
| --- | --- | --- | --- | --- | --- |

Crença sem evidência não entra. Toda crença é uma estimativa, com premissa. A coluna de sinal e a data de revisão são *complemento de fora do PEMD*.

### 3.6 Cenários (recomendado)

Monte ao menos três: **pessimista**, **realista** (o mais provável) e **otimista**. Comece os extremos juntando as hipóteses ruins e as boas e depois ajuste: cada cenário precisa ser plausível e coerente, ou seja, as hipóteses podem acontecer juntas dentro do horizonte. Para cada um, diga o que muda para a marca e quais sinais mostram que ele está se aproximando. Cenário é estimativa, não previsão.

A exigência de plausibilidade, coerência e sinais é *complemento de fora do PEMD* ([Schoemaker, 1995](https://sloanreview.mit.edu/wp-content/uploads/1995/01/bb0aeaa3ab.pdf)).

### 3.7 Ações imediatas

Separe as mudanças que permitem agir já, sem esperar o plano tático. Não proponha o que a empresa já faz; se já faz e não funciona, diga isso.

### 3.8 Revisão

Antes de entregar, faça as duas revisões da seção 6 do `fontes.md`: um revisor independente e a leitura de quem conhece o lugar. Corrija o que for aceito e registre o resto.

## 4. Cuidados

- **Lei muda.** Confira o texto vigente na data do trabalho. Não use listas de agências ou tecnologias copiadas de livros.
- **Proteção de dados (LGPD):** avisar o titular não basta; todo tratamento precisa de uma das bases legais da lei. O teto de multa por infração não limita a indenização por danos. Agentes de pequeno porte podem ser dispensados de nomear encarregado, mas precisam de um canal para os titulares. Se a marca oferece produto ou serviço digital usado por crianças ou adolescentes, ou dirige anúncios a eles, confira também o ECA Digital (Lei nº 15.211/2025). Anúncio dirigido aos pais não entra nesse caso. Isto não é parecer jurídico.
- **Tecnologia da moda:** "todo mundo está lá" não é motivo para investir. Procure evidência de uso pelo público do cliente. Curvas como o Hype Cycle do Gartner servem de termômetro das expectativas, não de medida de adoção nem de previsão (*complemento de fora do PEMD*).
- **Setor muito regulado:** garanta apoio da direção, aloque processos e recursos, trabalhe junto com o jurídico, conte com mais prazo e planeje como distribuir o conteúdo.
- **Neutralidade:** descreva fatores políticos sem tomar partido e não acuse empresas sem fonte.

## 5. Entrega

Use o modelo de entrega, com: mapa de fontes do setor (3.0); lista completa por fator; variáveis priorizadas e a tabela 3.5; cenários; ações imediatas; temas repassados a outras áreas; respostas de contexto local (3.3); tabela de fontes com tipo, datas e linha de cobertura; registro das revisões, com o que mudou; tabela de conferência humana com o link da fonte original e o trecho literal de cada variável priorizada, para a pessoa conferir com `Ctrl+F` / `Cmd+F` antes de validar (seções 4, 6 e 7 do `fontes.md`).

## 6. Pronto para avançar quando

- O mapa de fontes do setor foi fechado e os cinco fatores foram analisados, ou a ausência está justificada.
- Cada variável priorizada passa no filtro de decisão e tem evidência, data e classificação (fonte oficial, técnica ou produtora nos temas críticos; ou duas fontes independentes nos demais), com consenso e busca pela evidência contrária registrados.
- O contexto local foi perguntado e as respostas estão registradas.
- A revisão independente e a leitura de quem conhece o lugar foram feitas, e o que mudou está registrado.
- A pessoa conferiu os links e os trechos literais das variáveis priorizadas, ou a entrega diz que não foram conferidos.
- O que é legal e relevante foi validado por quem entende, ou está marcado como pendente.

**Próximo passo:** auditorias do microambiente, começando por `capacidades-internas`.
