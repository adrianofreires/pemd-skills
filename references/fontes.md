# Fontes: como pesquisar e o que aceitar

Vale para toda skill que pesquisa dados (macro-peste, competidores, kpis, pesquisa e as auditorias). As seções 5 e 6 valem também para dados internos do cliente, em qualquer skill. O diagnóstico sustenta toda a estratégia: um dado errado aqui contamina objetivos, orientações e táticas. Na dúvida, fique com a fonte mais forte e deixe a lacuna aberta, em vez de preencher com uma fonte fraca.

Todo este arquivo é *complemento de fora do PEMD*.

## 1. Classifique cada fonte

Toda fonte citada numa entrega recebe um destes tipos:

| Tipo | O que é | Exemplos |
| --- | --- | --- |
| **Oficial** | Quem produz o dado ou a regra por obrigação legal | Texto da lei, Diário Oficial, banco central, instituto de estatística, agência reguladora, conselho profissional |
| **Técnica** | Estudo com método publicado e revisão por pares, ou instituto independente que publica o método | Artigo revisado por pares, Cetic.br, FGV IBRE |
| **Produtor** | Empresa que publica o próprio índice, com método descrito | Índice de inadimplência de um birô de crédito, preços públicos de uma plataforma na página dela |
| **Imprensa** | Veículo que relata o dado de outro | Jornal, portal, revista, inclusive a especializada |
| **Interessada** | Quem vende algo ligado ao dado ou foi pago por quem vende | Pesquisa de empresa de software sobre o próprio mercado, blog de fornecedor, conteúdo de escritório de advocacia ou consultoria |
| **Opinião** | Interpretação de uma pessoa | Coluna, análise de economista, post, vídeo |
| **Pista** | Serve só para saber o que procurar | Fórum, rede social, resposta de assistente de IA, site sem autor |

Pista nunca sustenta um dado. Opinião sustenta só a afirmação "fulano acha que", com nome e data.

## 2. Regras

1. **Vá à origem.** Se uma matéria cita um dado de outra instituição, abra a instituição e cite a origem. Se não conseguir abrir, escreva "via [veículo], original não aberto". Um dado assim não sustenta sozinho uma variável priorizada.
2. **Variável priorizada precisa de base forte:** uma fonte oficial, técnica ou produtora, ou então duas fontes independentes. Independentes quer dizer que não repetem a mesma origem: três portais que reproduzem o mesmo release contam como uma fonte.
3. **Pergunte quem ganha com o número.** Fonte interessada é sempre declarada como tal na entrega, com o nome de quem pagou ou vende. Ela só entra numa variável priorizada com confirmação de uma fonte independente.
4. **Pesquisa precisa de ficha.** Antes de usar o número de uma pesquisa, encontre: quem fez, quem pagou, quantas pessoas, como foram escolhidas (painel on-line, clientes da própria empresa, amostra probabilística), quando e qual foi a pergunta. Sem essas informações, a pesquisa vira pista. Amostra de clientes de uma empresa descreve os clientes dela, não a população.
5. **Previsão tem dono.** Toda projeção diz quem previu, quando e, se houver, a faixa. Prefira consenso ou fonte oficial (boletim Focus, relatório do banco central, agência meteorológica). Nunca escreva "o mercado espera" sem dizer qual levantamento.
6. **Duas datas.** Registre a data do dado (período a que se refere) e a data em que foi consultado. Antes de fechar, veja se já saiu um número mais novo da mesma série.
7. **Fato separado de interpretação.** Leve para a entrega o número e o fato, não o enquadramento da matéria. Título não é conteúdo: leia o corpo. Não importe adjetivos (recorde, histórico, explosão) que a fonte original não usa.
8. **Escala certa.** Diga se o dado é do país, do estado, da região ou do município. Dado nacional aplicado a uma cidade é `Estimado`, com a premissa.
9. **Coincidência não é causa.** "A procura caiu depois de X" é hipótese até haver dado que ligue as duas coisas.
10. **Política com fatos.** Em fatores políticos, use registros oficiais (resultados eleitorais, leis publicadas, projetos em tramitação). Se a variável depender de análise, mostre mais de uma leitura e diga de quem é cada uma.
11. **Contradição fica registrada.** Quando fontes boas discordam, registre as duas, o motivo provável e qual foi usada. Não escolha a que confirma a hipótese.
12. **Procure o contrário.** Para cada variável priorizada, faça ao menos uma busca pela evidência contrária (por exemplo, "juros caindo" quando a crença é "juros altos"). Registre se achou e o que muda.
13. **Leitura confirmada.** Quando a página chegou resumida por uma ferramenta, e não como texto integral, confirme o número de cada variável priorizada numa segunda leitura ou no documento original (PDF, tabela). Se não conseguir, marque "não confirmado no original".
14. **Sem fonte forte, lacuna.** Não preencha com fonte fraca para fechar a tabela. Lacuna aberta é informação útil; dado fraco tratado como forte é risco.

## 3. Onde buscar primeiro (Brasil)

Comece pelas instituições abaixo. Em outros países, use as equivalentes (diário oficial, banco central, instituto de estatística, agências) e anote quais foram.

| Fator | Fontes primárias |
| --- | --- |
| Políticos e legais | Planalto (legislação federal), Diário Oficial da União, assembleias e câmaras para leis locais, ANPD, Senacon e Procons, conselhos profissionais federal e regional do setor, CONAR, TSE, Câmara e Senado (projetos em tramitação) |
| Econômicos | Banco Central (comunicados do Copom, boletim Focus, Relatório de Política Monetária, câmbio), IBGE (IPCA, PNAD Contínua, PIB, SIDRA, Cidades), Ministério do Trabalho (Novo Caged), Receita Federal, FGV IBRE (índices de confiança) |
| Socioculturais | IBGE (Censo, PNAD), Cetic.br, Ministério da Saúde e DataSUS, INEP, artigos revisados por pares (SciELO, PubMed) |
| Tecnológicos | Documentação e páginas de preços oficiais das plataformas (Meta, Google, WhatsApp Business e outras), Anatel, Cetic.br |
| Naturais | Inmet, Cemaden, CPTEC/INPE, Organização Meteorológica Mundial, NOAA, Ministério da Saúde e secretarias estaduais (boletins de doenças), Defesa Civil |

Se o site oficial não abrir ou o dado estiver num painel que a ferramenta não lê, diga isso e peça à pessoa que abra e informe o número, ou deixe a lacuna.

## 4. Como mostrar na entrega

A lista de fontes vira uma tabela:

| Fonte (link) | Tipo | Data do dado | Consultada em | Sustenta |
| --- | --- | --- | --- | --- |

No topo da lista, uma linha de cobertura: quantas fontes são oficiais, técnicas ou produtoras, e quais variáveis priorizadas se apoiam só em imprensa, fonte interessada ou leitura não confirmada.

## 5. Armadilhas de interpretação

Uma fonte boa não garante uma leitura boa. Antes de tirar conclusão de um número, passe por estas perguntas:

1. **Dado interno mede a marca, não o mercado.** Um número da própria empresa (origem dos clientes, faltas, vendas por canal) mostra o desempenho atual dela. Antes de usá-lo como evidência sobre o público, pergunte o que mais explica o número: tempo de vida da marca, posição no canal, concorrente ocupando o espaço, forma de registro, quanto já se investiu ali. Canal que traz pouco pode estar mal ocupado, não ser irrelevante.
2. **Quem informa também tem interesse.** O relato de um sócio, gestor ou funcionário sobre a causa de um problema é hipótese. Procure também a explicação que não culpa terceiros (o cliente, o mercado, a economia).
3. **Duas explicações alternativas.** Antes de aceitar uma causa, escreva ao menos duas outras que expliquem o mesmo número e diga o que as separaria.
4. **A faixa inteira.** Quando um número tem faixa (de 20% a 42%), mostre a faixa. Nunca escolha o extremo que confirma a tese.
5. **Média esconde distribuição.** Renda média baixa não prova que falta público de topo. Procure sinais do topo, como um concorrente caro que se sustenta.
6. **Base de comparação certa.** Compare com similares (mesma região, mesmo porte), não com uma média puxada por extremos, como o estado puxado pela capital. PIB per capita não é renda das famílias.
7. **Dado velho em área que muda depressa** subestima a mudança. Diga a idade do dado e a direção provável.
8. **Contexto local antes do padrão genérico.** Calendário, turismo, safra, economia e eventos da cidade mudam a leitura. Pergunte à pessoa antes de aplicar um padrão nacional.
9. **Amostra pequena.** Com menos de 30 casos, mostre contagens ("2 de 14"), não porcentagens, e não defina metas ou limiares a partir delas (regra prática).
10. **O que já é feito.** Antes de chamar uma ação de alavanca, pergunte se a empresa já faz e como está indo.
11. **História coerente não é prova.** Quando todos os dados encaixam numa mesma história, procure o dado que a quebraria.

Registre na entrega qual armadilha mudou alguma leitura.

## 6. Revisão por quem não fez o trabalho

O autor tende a confirmar o que escreveu. Antes de entregar uma análise com variáveis priorizadas, faça duas revisões (*complemento de fora do PEMD*):

1. **Revisor independente.** Se você puder abrir um subagente, passe a ele o briefing de [revisao-independente.md](revisao-independente.md), com o material que ele pede, e nada da sua conversa. Sem subagente, releia como revisor cético, item por item, com as armadilhas da seção 5, e diga na entrega que a revisão foi do próprio autor.
2. **Quem conhece o lugar.** Mostre à pessoa a leitura de cada variável priorizada e pergunte se ela bate com o que ela e o cliente veem. Essa revisão vem junto com a conferência dos links (seção 7).

Registre na entrega o que cada revisão apontou, o que foi aceito, o que não foi e por quê.

## 7. Conferência humana

No fim, liste as variáveis priorizadas com o link da fonte principal de cada uma e peça que a pessoa confira esses links antes de validar. Registre na entrega quem conferiu e quando. A ferramenta de busca favorece portais e marketing de conteúdo, e a leitura automática pode errar; a conferência das variáveis que mudam a estratégia é o que fecha essa brecha.
