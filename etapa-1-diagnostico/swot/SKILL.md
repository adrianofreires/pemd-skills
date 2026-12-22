---
name: swot
description: Etapa 1 do PEMD, fechamento do diagnóstico. Use quando o usuário pedir SWOT ou FOFA, matriz TOWS ou SWOT cruzada, matriz de oportunidades, matriz de ameaças, ou quiser organizar e priorizar os achados do diagnóstico.
---

# SWOT, TOWS e matrizes (Etapa 1)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

A SWOT organiza e prioriza o que o diagnóstico encontrou. **Não é o começo do planejamento**, não basta sozinha e não é hora de inventar nada.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Entregas do diagnóstico (macroambiente, capacidades internas, atendimento, site, redes e sentimento, mais mídia paga quando houver) | Origem de cada item | Sim |
| Concorrentes e benchmark da Etapa 0 | Comparar | Sim |
| Período que o plano cobre | Avaliar as matrizes | Sim |
| Quem vai participar do rascunho | Reduzir o viés de uma só pessoa | Recomendado |

Liste as entregas que faltam. Se o usuário quiser seguir assim, marque a SWOT como rascunho.

## 2. Confira a coerência e monte a lista longa

### 2.1 Coerência entre as entregas (em duas passadas)

*Complemento de fora do PEMD.* Ler 9 ou 10 relatórios inteiros de uma vez aumenta o risco de deixar contradições passarem. Faça a conferência em duas passadas antes de montar a SWOT (em projetos enxutos com poucas entregas, um único lote basta):

**Passada 1 — Extração em dois lotes.** Abra a versão atual de cada entrega (não um resumo antigo) dividindo em dois blocos:

- **Lote A:** as entregas da Etapa 0 que trazem números ou atributos (`marca-alvo`, `competidores` e o Objeto do PEMD em `portfolio-canais`), `macro-peste`, `capacidades-internas` e `atendimento-relacionamento`.
- **Lote B:** `site-trafego`, `site-experiencia`, `site-seo`, `auditoria-midia-paga` (se houver), `auditoria-social`, `analise-sentimento` e a seção *Regras conferidas* da `ficha-do-projeto`.

A Etapa 0 entra porque números da `marca-alvo` (agenda, origem dos clientes, faltas) e os atributos de `competidores` costumam ser reusados nas auditorias e na priorização da SWOT.

De cada entrega, extraia numa tabela de trabalho: **números-chave** (com período e marcação de dado), **candidatos a Força, Fraqueza, Oportunidade ou Ameaça** (com evidência), **afirmações legais** e **lacunas abertas**.

**Passada 2 — Reconciliação.** Cruze as extrações dos dois lotes e procure:

- o mesmo dado com valores diferentes em duas entregas (contagem, verba, taxa);
- um achado mais novo que desmente outro mais antigo;
- itens que se contradizem, como uma oportunidade que outra entrega mostra como ameaça, ou uma força desmentida por uma fraqueza;
- afirmações legais diferentes da seção *Regras conferidas* da ficha.

Fique com a fonte mais direta e mais nova (dado medido vale mais que estimativa) e leve para o item a marca da evidência (`Estimado`, amostra pequena). Consolide as divergências nesta tabela antes de abrir a SWOT e registre na ficha, como pendência, cada entrega anterior que precisa ser corrigida:

| Tema ou dado | Entregas em conflito | Diferença encontrada | Decisão e motivo | Entrega a corrigir |
| --- | --- | --- | --- | --- |

### 2.2 Lista longa

Com os lotes reconciliados, monte a lista longa:

| Origem | Vai para |
| --- | --- |
| Ambiente interno: equipe, verba, marca, produtos, parceiros, site, canais, atendimento, conteúdo, campanhas | Forças e Fraquezas |
| Ambiente externo: PESTE, concorrentes, mercado | Oportunidades e Ameaças |

- Escreva tudo o que for relevante antes de cortar.
- *Ajuste de fora do PEMD:* não há meta de quantidade. Quadrante com poucos itens (o livro alerta para cinco ou menos) é sinal para rever o diagnóstico, não para completar.
- Cada item é **específico**, compreensível para quem não é da área e tem evidência (entrega, dado, data). "Internet" ou "globalização" não dizem nada.
- *Complemento:* plano ou intenção não é força.
- Se aparecer algo que não está no diagnóstico, volte ao diagnóstico.

## 3. Reduza o viés

- Quem está animado com a empresa tende a ver forças; quem está frustrado, fraquezas. *Ajuste de fora do PEMD:* não force equilíbrio. Desequilíbrio grande pede conferir o viés e o diagnóstico; nenhum item é criado ou cortado para igualar.
- Faça o primeiro esboço com 5 a 10 pessoas de áreas e níveis diferentes, que conheçam o diagnóstico. Você facilita e fecha a versão final.
- *Complemento:* cada pessoa lista sozinha antes da conversa. Grupos que geram ideias falando juntos tendem a produzir menos que as mesmas pessoas separadas ([Mullen et al., 1991](https://doi.org/10.1207/s15324834basp1201_1), não lido na íntegra).

## 4. Teste cada oportunidade

Sem uma força para aproveitá-la no período, não há oportunidade concreta; se um concorrente tiver essa força, pode ser ameaça. Marque à parte as que dependem de corrigir uma fraqueza: elas entram no cruzamento Fraquezas × Oportunidades.

## 5. Feche a SWOT

Agrupe, filtre e priorize. Numere os itens (F1, Fr1, O1, A1), destaque os prioritários de cada quadrante e diga o critério. Listas longas, genéricas e sem prioridade [costumam não ser usadas depois](https://doi.org/10.1016/s0024-6301%2896%2900095-7) (não lido na íntegra).

| Quadrante | O que mostra |
| --- | --- |
| Forças | Principais ativos de marketing |
| Fraquezas | Prioridades de melhoria e o que evitar |
| Oportunidades | Fontes novas de vantagem |
| Ameaças | Riscos e recursos extras que o plano vai exigir |

Quando houver dados, faça a comparação também para os principais concorrentes.

*Complemento de fora do PEMD (Yanaze, cap. 13):* nos itens ligados aos atributos de `competidores`, priorize primeiro a fraqueza num atributo que pesa muito na decisão do cliente; depois, a força num atributo que pesa muito, para manter. Use notas e pesos só para ordenar: somar tudo num índice único dá uma falsa precisão. Para cada fraqueza prioritária, anote a causa interna (equipe, processo, fornecedor, custo, tecnologia) antes de propor ação: às vezes a solução não é de marketing.

## 6. Matriz TOWS

Cruze os itens para levantar caminhos de ação. Forças e Fraquezas são sempre internas; Oportunidades e Ameaças, externas.

| | Oportunidades | Ameaças |
| --- | --- | --- |
| **Forças** | Ofensiva: usar forças para aproveitar | Defensiva: usar forças para reduzir o impacto |
| **Fraquezas** | Debilidades: reduzir fraquezas aproveitando | Vulnerabilidades: reduzir fraquezas e evitar ameaças |

Cada ação cita os itens cruzados (F1 × O2). São reflexões preliminares, não o Plano Tático.

## 7. Matriz de Oportunidades

Classifique **cada** oportunidade por atratividade (dentro do período do plano) e probabilidade de sucesso (a organização consegue transformar em resultado?).

| | Probabilidade alta | Probabilidade baixa |
| --- | --- | --- |
| **Atratividade alta** | Foco | Examinar com cuidado |
| **Atratividade baixa** | Examinar com cuidado | Pequena ou improvável |

## 8. Matriz de Ameaças

Classifique **cada** ameaça por probabilidade de ocorrer e tamanho do impacto.

| | Probabilidade alta | Probabilidade baixa |
| --- | --- | --- |
| **Impacto alto** | Acompanhar de perto e ter plano de contingência | Monitorar e ter contingência simples |
| **Impacto baixo** | Monitorar | Em geral, ignorar |

*Ajuste de fora do PEMD, por precaução:* ameaça de impacto alto tem plano de contingência **mesmo sendo improvável**: o que dispara, quem decide e os primeiros passos. Não há estudo mostrando que isso melhora resultados; a regra existe porque a matriz é só uma triagem e [matrizes de risco podem classificar mal](https://doi.org/10.1111/j.1539-6924.2008.01030.x) (não lido na íntegra), e porque uma contingência simples custa pouco.

Nas duas matrizes (*complemento de fora do PEMD*):

- Combine antes o que é "alto" e "baixo" e registre o motivo, quem avaliou e a data. Não use só cor.
- Oportunidade cujo dado decisivo está em lacuna (o tamanho do mercado, o custo, a data) não entra em Foco: classifique como Examinar com cuidado e diga qual dado falta.
- Ameaça de impacto alto cujo dado decisivo está em lacuna fica em Acompanhar de perto, com contingência: faltar o dado pede mais atenção, não menos. Diga qual dado falta, quem vai buscá-lo e até quando.
- Se mais da metade dos itens de uma matriz cair no quadrante de cima, o critério não está separando: aponte os 3 primeiros, em ordem, com o motivo, e diga que os outros vêm depois.

## 9. Entrega

Siga o modelo de entrega. Inclua a SWOT priorizada (com a origem de cada item), a tabela de divergências entre entregas com a decisão de cada uma, a TOWS, as duas matrizes, as contingências e, em anexo, a lista longa. Escreva para quem vai aprovar: sócios, direção e equipe.

## 10. Pronto para avançar quando

- Todo item aponta para uma evidência do diagnóstico.
- A conferência de coerência em duas passadas foi feita e as divergências foram resolvidas ou registradas.
- Toda oportunidade e toda ameaça está numa matriz.
- Cada quadrante tem prioridades marcadas, e toda ameaça de impacto alto tem contingência.
- A TOWS tem ações nos quatro cruzamentos, ou o motivo de não ter.
- *Complemento:* o patrocinador executivo leu e validou.

Com isso, o Diagnóstico (Etapa 1) está concluído.

**Próximo passo:** `dna-organizacional`, que abre a Etapa 2 (Direcionamento Estratégico).
