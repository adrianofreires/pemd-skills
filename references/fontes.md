# Fontes: como pesquisar e o que aceitar

Vale para toda skill que pesquisa dados (`macro-peste`, `competidores`, `kpis`, `pesquisa` e as auditorias). As seções 5 e 6 valem também para dados internos do cliente, em qualquer skill. O diagnóstico sustenta toda a estratégia: um dado errado aqui contamina objetivos, orientações e táticas. Na dúvida, fique com a fonte mais forte e deixe a lacuna aberta, em vez de preencher com uma fonte fraca.

A conferência pesada (busca contrária, confirmação no original, trecho literal, revisão independente e conferência humana) aplica-se às **variáveis priorizadas** e às **afirmações legais ou financeiras**, não a dados periféricos da lista longa.

Todo este arquivo é *complemento de fora do PEMD*.

## 1. Classifique cada fonte

Toda fonte citada numa entrega recebe um destes tipos:

| Tipo | O que é | Exemplos |
| --- | --- | --- |
| **Oficial** | Quem produz o dado ou a regra por obrigação legal | Texto da lei, Diário Oficial, banco central, instituto de estatística, agência reguladora, conselho profissional |
| **Técnica** | Estudo com método publicado e revisão por pares, ou instituto independente que publica o método | Artigo revisado por pares, Cetic.br, FGV IBRE, Ipea |
| **Produtor** | Empresa que publica o próprio índice ou regra, com método ou política descritos | Índice de inadimplência de um birô de crédito, preços e políticas públicos de uma plataforma na página dela |
| **Imprensa** | Veículo que relata o dado de outro | Jornal, portal, revista, inclusive a especializada |
| **Interessada** | Quem vende algo ligado ao dado ou foi pago por quem vende | Pesquisa de empresa de software sobre o próprio mercado, blog de fornecedor, conteúdo de escritório de advocacia ou consultoria |
| **Opinião** | Interpretação de uma pessoa | Coluna, análise de economista, post, vídeo |
| **Pista** | Serve só para saber o que procurar | Fórum, rede social, resposta de assistente de IA, site sem autor |

Pista nunca sustenta um dado. Opinião sustenta só a afirmação "fulano acha que", com nome e data.

**Cada tipo no seu papel:**

- **Fatos, números de mercado e normas:** exigem **autoridade** (Oficial, Técnica ou Produtor).
- **Tendências e projeções:** exigem **especialista com método** e verificação de consenso entre instituições reconhecidas.
- **Realidade local:** primeiro, dado oficial do município ou da região (IBGE Cidades, Novo Caged, DataSUS e órgãos estaduais). Média nacional aplicada ao local é `Estimado`, com a premissa (regra 9).
- **Rotina do negócio** (sazonalidade, quem compra, por que falta): vem da **experiência** direta do cliente e da equipe, registrada como `Informado`, e serve também para conferir se o dado oficial faz sentido no lugar.

## 2. Regras

1. **Vá à origem.** Se uma matéria cita um dado de outra instituição, abra a instituição e cite a origem. Se não conseguir abrir, escreva "via [veículo], original não aberto". Um dado assim não sustenta sozinho uma variável priorizada.
2. **Temas críticos têm barra mais alta.** Leis, resoluções de conselho de classe, tributos, saúde, segurança, finanças e políticas de plataforma que podem gerar multa, bloqueio ou prejuízo direto só se sustentam com fonte **Oficial**, **Técnica** ou **Produtor** (no texto vigente). Imprensa ou fonte interessada nunca bastam aqui.
3. **Variável priorizada precisa de base forte:** uma fonte oficial, técnica ou produtora, ou então duas fontes independentes (nos temas que não são críticos pela regra 2). Independentes quer dizer que não repetem a mesma origem: três portais que reproduzem o mesmo release contam como uma fonte.
4. **Reputação vem de fora, não de si mesmo.** Uma empresa ou consultoria chamar o próprio material de "estudo" ou "referência" não muda o tipo da fonte: ela continua **Interessada** até que terceiros independentes e reconhecidos confirmem o dado. Declare sempre quem pagou ou vende.
5. **Pesquisa precisa de ficha.** Antes de usar o número de uma pesquisa, encontre: quem fez, quem pagou, quantas pessoas, como foram escolhidas (painel on-line, clientes da própria empresa, amostra probabilística), quando e qual foi a pergunta. Sem essas informações, a pesquisa vira pista. Amostra de clientes de uma empresa descreve os clientes dela, não a população.
6. **Previsão tem dono e consenso.** Toda projeção diz quem previu, quando e, se houver, a faixa. Prefira consenso ou fonte oficial (boletim Focus, relatório do banco central, agência meteorológica). Nunca escreva "o mercado espera" sem dizer qual levantamento.
7. **Duas datas.** Registre a data do dado (período a que se refere) e a data em que foi consultado. Antes de fechar, veja se já saiu um número mais novo da mesma série.
8. **Fato separado de interpretação.** Leve para a entrega o número e o fato, não o enquadramento da matéria. Título não é conteúdo: leia o corpo. Não importe adjetivos (recorde, histórico, explosão) que a fonte original não usa.
9. **Escala certa.** Diga se o dado é do país, do estado, da região ou do município. Dado nacional aplicado a uma cidade é `Estimado`, com a premissa.
10. **Coincidência não é causa.** "A procura caiu depois de X" é hipótese até haver dado que ligue as duas coisas.
11. **Política com fatos.** Em fatores políticos, use registros oficiais (resultados eleitorais, leis publicadas, projetos em tramitação). Se a variável depender de análise, mostre mais de uma leitura e diga de quem é cada uma.
12. **Consenso e contradição ficam registrados.** Verifique se instituições reconhecidas concordam. Quando fontes boas discordam, registre as duas, o motivo provável e qual foi usada. Não escolha a que confirma a hipótese.
13. **Procure o contrário.** Para cada variável priorizada, faça ao menos uma busca pela evidência contrária (por exemplo, "juros caindo" quando a crença é "juros altos"). Registre se achou e o que muda.
14. **Leitura confirmada e trecho literal.** Quando a página chegou resumida por uma ferramenta, e não como texto integral, confirme o número de cada variável priorizada numa segunda leitura ou no documento original (PDF, tabela). Se não conseguir, marque "não confirmado no original". Para cada variável priorizada, copie uma frase curta literal (1 a 2 linhas) do documento original para facilitar a conferência humana.
15. **Sem fonte forte, lacuna.** Não preencha com fonte fraca para fechar a tabela. Lacuna aberta é informação útil; dado fraco tratado como forte é risco.

## 3. Onde buscar primeiro (Brasil)

Comece pelas instituições abaixo (cobertura estrutural). Em outros países, use as equivalentes (diário oficial, banco central, instituto de estatística, agências) e anote quais foram.

| Fator | Fontes primárias |
| --- | --- |
| Políticos e legais | Planalto (legislação federal), Diário Oficial da União, assembleias e câmaras para leis locais, ANPD, Senacon e Procons, conselhos profissionais federal e regional do setor, CONAR, TSE, Câmara e Senado (projetos em tramitação) |
| Econômicos | Banco Central (comunicados do Copom, boletim Focus, Relatório de Política Monetária, câmbio), IBGE (IPCA, PNAD Contínua, PIB, SIDRA, Cidades), Ministério do Trabalho (Novo Caged), Receita Federal, FGV IBRE (índices de confiança), Ipea |
| Socioculturais | IBGE (Censo, PNAD), Cetic.br, Ministério da Saúde e DataSUS, INEP, artigos revisados por pares (SciELO, PubMed) |
| Tecnológicos | Documentação e páginas de preços e políticas oficiais das plataformas (Meta, Google, WhatsApp Business e outras), Anatel, Cetic.br |
| Naturais | Inmet, Cemaden, CPTEC/INPE, Organização Meteorológica Mundial, NOAA, Ministério da Saúde e secretarias estaduais (boletins de doenças), Defesa Civil |

**Mapa de fontes do setor:** antes de pesquisar, combine com o usuário de 3 a 5 fontes-mãe específicas do nicho do cliente (órgão regulador, conselho de classe, associação ou sindicato patronal, boletim técnico ou estudos setoriais como Sebrae, sempre conferindo o método). Consultadas as fontes estruturais acima e o mapa do setor, a cobertura está fechada: não tente ler toda a internet.

Se o site oficial não abrir ou o dado estiver num painel que a ferramenta não lê, diga isso e peça à pessoa que abra e informe o número, ou deixe a lacuna.

**Pesquisa com subagente.** Quando a pesquisa tiver muitas buscas (por exemplo, um fator do macro-peste), você pode passá-la ao agente `pesquisador` deste plugin, um pedido por fator ou tema, ao mesmo tempo. Assim as buscas ficam fora da conversa principal. Salve numa pasta de trabalho fora da pasta do cliente e de qualquer repositório, um `PEDIDO.md` com:

- o cliente em termos gerais (setor, porte, região, públicos), sem nomes de pessoas nem dados internos;
- o que pesquisar e quantos achados por tema;
- as fontes-mãe do setor combinadas com a pessoa e a data de hoje;
- se quiser atualizar o projeto, os números de fontes públicas que ele já registrou, com a fonte. Números internos do cliente (receita, preços, clientes, resultados de campanha) não entram no pedido.

Passe ao agente só o caminho da pasta. Ele segue as regras deste arquivo e devolve achados com fonte, tipo, datas e trecho literal, mas não interpreta nem prioriza: leitura, priorização e conferência das variáveis priorizadas (seções 2, 6 e 7) continuam com você. O Claude pode pedir permissão para cada site. Sem subagente, pesquise na própria conversa, como sempre.

## 4. Como mostrar na entrega

A lista de fontes vira uma tabela:

| Fonte (link) | Tipo | Data do dado | Consultada em | Sustenta |
| --- | --- | --- | --- | --- |

No topo da lista, uma linha de cobertura: quantas fontes são oficiais, técnicas ou produtoras, se todas as fontes do mapa do setor foram consultadas e quais variáveis priorizadas se apoiam só em imprensa, fonte interessada ou leitura não confirmada.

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

1. **Revisor independente.** Se você puder abrir um subagente, chame o agente `revisor` deste plugin com o material que [revisao-independente.md](revisao-independente.md) pede, e nada da sua conversa. Sem subagente, releia como revisor cético, item por item, com as armadilhas da seção 5, e diga na entrega que a revisão foi do próprio autor.
2. **Quem conhece o lugar.** Mostre à pessoa a leitura de cada variável priorizada e pergunte se ela bate com o que ela e o cliente veem. Essa revisão vem junto com a conferência dos links (seção 7).

Registre na entrega o que cada revisão apontou, o que foi aceito, o que não foi e por quê.

## 7. Conferência humana

No fim, entregue a tabela de conferência rápida para as variáveis priorizadas e peça que a pessoa verifique os links antes de validar:

| Variável | Tema crítico? | Afirmação ou número usado | Link da fonte original | Trecho literal (para buscar com Ctrl+F / Cmd+F) | Conferido por / data |
| --- | --- | --- | --- | --- | --- |

Para conferir em segundos: abra o link, confirme o domínio da instituição e busque o número ou três palavras do trecho literal com `Ctrl+F` (`Cmd+F` no Mac). Se o link falhar ou o trecho não estiver lá, o dado é descartado ou corrigido antes da validação. A ferramenta de busca favorece portais e marketing de conteúdo, e a leitura automática pode errar; essa conferência das variáveis que mudam a estratégia é o que fecha a brecha.
