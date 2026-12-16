---
name: acompanhamento
description: Fechamento do PEMD, apresentação, adoção e acompanhamento do plano. Use quando o usuário quiser apresentar o PEMD para aprovação, preparar o resumo executivo, colocar o plano em prática, montar relatórios de acompanhamento, saber quando revisar o planejamento ou avaliar se vale adotar uma novidade (nova rede, tecnologia ou ferramenta).
---

# Apresentação e acompanhamento (depois da Etapa 3)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

O plano só vale se for adotado, acompanhado e revisto quando a realidade mudar.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Entregas do PEMD e a ficha do projeto | Base do resumo | Sim |
| Indicadores e fichas de `kpis` | O que acompanhar | Sim |
| Plano de ação em 5W2H da versão resumida de `plano-tatico` (ou as ações com responsável, prazo e custo) | O que cobrar | Sim |
| Resultado de `viabilidade` | Comparar previsto e realizado | Recomendado |
| Quem decide, quem executa e quem precisa saber | Adaptar a conversa | Sim |

Se faltar etapa, apresente como parcial e diga o que ficou sem base.

## 2. Resumo executivo

Curto, claro e voltado a decisões:

1. Os principais achados e o que eles mudam.
2. Objetivos e como serão medidos.
3. O que será feito, por quem, quando e com quanto, e o retorno e o caixa esperados (`viabilidade`).
4. O que **não** será feito.
5. Riscos, premissas e dados que faltam (`Estimado` aparece como estimado).
6. O que se pede para aprovar.

Use a versão resumida de `plano-tatico` e não leve dados pessoais para a apresentação.

## 3. Garanta a adoção

- Abra um canal e um prazo para dúvidas e sugestões, e peça retorno.
- Cada responsável confirma o que vai fazer.
- A equipe fica sabendo antes do público (`taticas-colaboradores`).
- Registre quem aprovou, quando e com quais ressalvas.

## 4. Combine a rotina

*Complemento de fora do PEMD:* um ritmo inicial, a ajustar ao tamanho da organização.

| Ritmo | Olhar | Decidir |
| --- | --- | --- |
| Semanal | Ações atrasadas e problemas | O que destravar |
| Mensal | Indicadores-chave contra a meta; venda extra e gasto previstos contra realizados | Manter, ajustar ou parar táticas |
| Trimestral | Premissas, SWOT, concorrentes | O que do plano precisa ser refeito |

**Pauta da semana** (*complemento de fora do PEMD*): use o plano de ação em 5W2H como lista de cobrança, com mais duas colunas, Situação (`a fazer`, `em andamento`, `feita`, `atrasada`) e Última atualização. Cada responsável atualiza a própria linha. Ação atrasada duas semanas seguidas vai para a conversa mensal com uma pergunta: destravar, adiar ou cortar, pela régua de corte de `plano-tatico`.

Venda incremental, linha de base e aumento da promoção seguem o [dicionário de métricas](../../references/metricas.md), seção 4. Em serviço, a leitura mensal inclui faltas, espera e falhas mais frequentes ([serviços](../../references/servicos.md), seção 12). Cada relatório diz **o que mudou, por que provavelmente mudou e o que será feito**. Número que não leva a decisão sai.

## 5. Combine a regra antes de cada mudança

*Complemento de fora do PEMD.* Preencha antes de começar:

| O que muda | O que se espera | Indicador principal | Indicadores de proteção | Menor ganho que paga a mudança | Comparado com | Data de leitura | Regra para decidir | Quem decide |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

*Complemento de fora do PEMD (Kohavi, Tang e Xu, *Trustworthy Online Controlled Experiments*):*

- **Um indicador principal, escolhido antes.** Os de proteção (devoluções, descadastros, reclamações, velocidade da página) só podem piorar dentro de um limite combinado. Não troque de indicador nem procure, depois, o subgrupo em que deu certo.
- **Resultado surpreendente pede conferir a medição** antes de comemorar: número bom demais costuma ser erro.
- **Semanas inteiras**, e veja o efeito semana a semana: novidade atrai no começo e pode sumir; mudança que exige costume pode demorar a aparecer.
- **Liberação gradual:** em mudança de site ou de campanha com risco, comece com uma parte pequena do público por um ou dois dias para pegar erros; depois divida como planejado.
- **Combine a expectativa com o cliente:** a maior parte das ideias testadas não melhora o indicador. Teste sem ganho também é aprendizado, e entra no registro de testes da ficha.


Na data, escolha uma saída:

- **Manter:** cumpriu a regra.
- **Seguir testando:** aponta na direção certa, mas ainda faltam dados. Marque nova data.
- **Desfazer:** ficou pior pela mesma régua.
- **Inconclusivo:** sem base de comparação, medição com falha ou outra coisa mudou junto.

Mude uma coisa por vez, espere o tempo que o cliente leva para decidir e não escolha a data olhando o resultado. Para teste de duas versões de página, use `../taticas-site/scripts/teste_ab.py`; ele confere primeiro se a divisão do tráfego saiu como planejado. Antes do primeiro teste com uma ferramenta nova, rode um teste A/A (duas versões iguais) para conferir a ferramenta e a medição.

**Sem tráfego para sortear grupos** (*complemento*, mesma fonte): o livro recomenda ao menos milhares de pessoas por teste. Com menos, use um destes, sabendo que são mais fracos que o sorteio:

- **Comparação entre regiões ao longo do tempo:** escolha a região de comparação antes de começar, confira que as duas andavam juntas nos meses anteriores e que nada mais mudou numa delas (loja nova, concorrente, mídia local). O efeito é a diferença entre o quanto cada uma mudou.
- **Série antes e depois:** várias medições antes da mudança, para projetar o que aconteceria sem ela, e várias depois. Sazonalidade e mudanças de mercado no mesmo período confundem a leitura.

Ação sem nenhuma comparação possível pode ser feita, mas o relatório não diz que ela causou o resultado.

*Ajuste de fora do PEMD (D61):* em promoção de preço, leia o resultado também depois do fim, comparando com período ou região sem promoção. Venda abaixo do normal logo depois indica que parte da venda foi só antecipada. Em produto novo, acompanhe também a recompra de quem experimentou na promoção.

## 6. Saiba quando revisar

Mudança de mercado, concorrente, lei, verba ou equipe; indicador fora do rumo em duas leituras seguidas; premissa que caiu. Refaça só a parte afetada, rodando a skill daquela etapa, e siga a regra de versões do modelo de entrega (no Google Docs com conector, edite o mesmo documento; no computador, salve nova versão).

## 7. Antes de adotar uma novidade

Primeiro o básico: atendimento, comunicação interna, processos, entrega, canais que já funcionam e os dados que a organização já tem (CRM, atendimento, e-mails). Depois, para a novidade:

- que objetivo ajuda e que problema resolve;
- quanto custa em dinheiro e horas;
- teste pequeno, com prazo e critério de saída.

## 8. Entrega e pronto

Siga o modelo de entrega, com o resumo, o registro de aprovação, o calendário de acompanhamento, o quadro de mudanças em teste e a ficha do projeto atualizada.

Está pronto quando há aprovação registrada, data da primeira leitura e um responsável pelo acompanhamento.
