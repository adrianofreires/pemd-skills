---
name: kpis
description: Etapa 2 do PEMD, indicadores-chave de desempenho (KPIs). Use quando o usuário quiser definir ou revisar KPIs, escolher métricas de marketing e digital, ligar indicadores aos objetivos, definir metas por indicador, montar a árvore objetivo, KPI e tática, preparar a oficina de indicadores ou comparar com OKRs.
---

# Indicadores-chave de desempenho (Etapa 2)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

Os indicadores nascem dos objetivos, **antes** das táticas. Indicador criado depois do plano tático serve para justificar ações, não para mostrar se elas ajudam. A ordem é: objetivo, indicadores, táticas.
Parta dos indicadores principais já definidos em `objetivos` para consolidar o painel de 5 a 9 indicadores-chave, validar fórmulas, incluir indicadores de proteção e montar a ficha completa de cada um.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Objetivos aprovados (O1, O2) | Origem de cada indicador | Sim |
| Orientações estratégicas e fatores críticos | O que mais precisa ser acompanhado | Sim |
| Fontes e ferramentas disponíveis (CRM, Analytics, planilhas, plataformas, pesquisas) | Só vale o que dá para medir | Sim |
| Valores atuais e histórico | Linha de base | Sim, ou lacuna com data |
| Quem coleta, quem lê e quem decide | Rotina | Sim |

## 2. Liste à vontade

Para cada objetivo, levante quantos indicadores forem úteis, quantitativos e qualitativos. Um mesmo indicador pode servir a vários objetivos. Pontos de partida:

| Foco | Exemplos |
| --- | --- |
| Captação e conhecimento | Alcance no público certo, lembrança e consideração da marca, visitantes novos, contatos qualificados |
| Engajamento e retenção | Retorno, recompra, permanência, perda de clientes |
| Conversão e finanças | Vendas, receita, margem, ticket, custo de aquisição, retorno sobre anúncios, custo de atendimento, casos resolvidos no autoatendimento |
| Causa ou serviço público | Adoção do serviço, mudança de atitude medida por pesquisa, apoio ativo |

- Objetivo de marca pede pesquisa com o público certo, repetida do mesmo jeito. Ao comparar imagem entre marcas, compare usuários com usuários: marcas grandes pontuam melhor só por terem mais usuários (veja `competidores`).
- *Complemento de fora do PEMD (Yanaze, cap. 17):* meça pelo ponto da decisão em que o objetivo de comunicação atua. Conhecer e preferir: pesquisa de lembrança e preferência, repetida com as mesmas perguntas e o mesmo tipo de amostra ([pesquisa](../../references/pesquisa.md)). Comprar: vendas e conversão. Satisfação, fidelidade e recomendação: recompra, perda de clientes e indicações. Não cobre venda de ação feita para tornar a marca conhecida, nem lembrança de ação de venda direta.
- Objetivo de aprendizado tem como indicador o que precisa ser descoberto e a data.
- Recomendação (NPS) não é indicador único. Curtidas e seguidores não medem retenção.
- Para custo de aquisição e retorno sobre anúncios, use o cálculo da skill `auditoria-midia-paga` (`scripts/cac_roas.py`).

## 3. Priorize

O livro recomenda concentrar o plano em **cinco a nove indicadores-chave**. Os demais ficam como apoio. Todo objetivo precisa de pelo menos um indicador-chave; se não couber, há objetivos demais.

## 4. Faça a ficha de cada um

| Campo | O que registrar |
| --- | --- |
| Indicador e objetivos | Nome e a quais O serve |
| Definição e fórmula | Como se calcula, na definição da ferramenta usada; confira no [dicionário de métricas](../../references/metricas.md) |
| Fonte | Onde o número é lido |
| Linha de base | Valor, período e data |
| Meta e prazo | Quanto e até quando; diga se a variação é em % ou em pontos percentuais |
| Frequência e responsável | Quem lê e de quanto em quanto tempo |
| Se sair do rumo | Que decisão se toma |

Indicador e meta ficam em campos separados. Se ajudar a comunicar, escreva também a frase completa: "Reduzir a taxa de rejeição em 20% nos próximos seis meses."

## 5. Teste cada um

1. **Mostra se o objetivo avança?** Se pode subir enquanto o objetivo cai, não é indicador-chave.
2. **Dá para medir hoje?** Se não, quem instala a medição e até quando.
3. **Muda alguma decisão?** Número que ninguém usa sai.
4. **Mede o caminho escolhido?** O indicador olha para o segmento, o público e o posicionamento das `orientacoes-estrategicas`. Indicador herdado de um objetivo aprovado antes das orientações e que mede outra coisa se ajusta agora, antes da primeira leitura, ou fica registrado como desalinhado, com a data da decisão.
5. *Complemento de fora do PEMD:* **dá para "bater a meta" estragando o resto?** Se sim, acompanhe um indicador de proteção ao lado (exemplo: custo por contato junto com a taxa de contatos que viram venda).

Número de plataforma de anúncios é atribuição, não prova de que a venda veio do anúncio.

Em serviço, junte medidas concretas (espera, faltas, falhas) às de percepção, sem medir a diferença entre expectativa e percepção ([serviços](../../references/servicos.md), seção 12; D71).

## 6. Oficina de indicadores

É uma conversa separada da dos objetivos, com marketing e as áreas próximas (vendas, atendimento, tecnologia, finanças). Roteiro: rever os objetivos, listar, priorizar, preencher as fichas e combinar a rotina de leitura.

## 7. Se a organização usa OKRs

Não crie duas camadas. Escreva os resultados-chave como resultados mensuráveis, nunca como tarefas ("fazer 100 ligações" é atividade; "faturar um valor com clientes novos" é resultado), com poucos objetivos por ciclo e acompanhamento frequente. OKR não substitui a estratégia.

## 8. Entrega

Siga o modelo de entrega, com:

- A árvore objetivo, indicadores e táticas, com a coluna de táticas em branco para `plano-tatico`.
- A ficha de cada indicador-chave e a lista de apoio.
- A rotina de leitura e as lacunas de medição.

## 9. Pronto para avançar quando

- Todo objetivo tem indicador-chave.
- Cada indicador tem fonte, responsável, e meta ou data para defini-la.
- Quem decide aprovou.

Com isso termina o Direcionamento.

**Próximo passo:** `plano-tatico`, que abre o Plano Tático.
