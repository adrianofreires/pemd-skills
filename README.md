# pemd-skills

Skills para conduzir um Planejamento Estratégico de Marketing na Era Digital (PEMD), seguindo a metodologia de Nino Carvalho (DVS Editora, 2023).

Projeto independente e não oficial, sem vínculo com o autor ou a editora. As skills não substituem o livro: os roteiros são escritos com palavras próprias e a leitura da obra é recomendada.

## Situação

Versão 0.52.0: as Etapas 0 (Setup), 1 (Diagnóstico) e 2 (Direcionamento) estão completas e prontas para teste. A Etapa 3 (Plano Tático) também, com o ponto de partida do plano e as táticas para clientes, potenciais clientes, imprensa e influenciadores, colaboradores, talentos, revendedores e distribuidores, site, redes sociais e mídia paga, a viabilidade econômica e financeira e o acompanhamento do plano.

Próximo passo do projeto: testar o método completo com um cliente real.

## Instalação

No Claude, em **Plugins**, adicione o marketplace `adrianofreires/pemd-skills` e instale o plugin **pemd**. No Claude Code:

```
/plugin marketplace add adrianofreires/pemd-skills
/plugin install pemd@pemd-skills
```

## Como começar

1. Instale o plugin (acima) e deixe ligada a execução de código nas configurações do Claude.
2. Digite `/pemd:iniciar`. Ele pergunta onde guardar o projeto e explica o resto.

| Onde guardar | Como ligar | Requisito |
| --- | --- | --- |
| Computador (inclusive pasta sincronizada do Drive, OneDrive ou Dropbox) | Crie uma pasta `PEMD` e conecte-a pelo botão **+**, em **Add folder** | Aplicativo para computador e plano pago |
| Google Drive | Botão **+**, em **Connectors**, ative o Google Drive e o Google Docs (o Docs permite atualizar os documentos em vez de criar cópias) | Conta Google; em conta de empresa, pode precisar de liberação |
| Nenhum dos dois | O Claude entrega os arquivos; anexe a ficha na conversa seguinte | Nenhum |

Em qualquer caso, cada cliente tem sua pasta, com uma ficha do projeto e os arquivos em nomes padronizados.

Para calcular CAC e ROAS, basta uma exportação dos anúncios e outra do seu CRM ou planilha. Há [planilhas-modelo](etapa-1-diagnostico/auditoria-midia-paga/modelos/).

## Skills

| Comando | Para quê |
| --- | --- |
| `/pemd:iniciar` | Começar ou retomar um projeto e saber o próximo passo |
| `/pemd:marca-alvo` | Delimitar o objeto e o escopo |
| `/pemd:stakeholders` | Listar, classificar e selecionar os públicos |
| `/pemd:competidores` | Escolher concorrentes e benchmarks e comparar atributos |
| `/pemd:portfolio-canais` | Mapear os canais e fechar o setup |
| `/pemd:macro-peste` | Analisar o macroambiente, priorizar e montar cenários |
| `/pemd:capacidades-internas` | Auditar estrutura, equipe, verba, processos e maturidade |
| `/pemd:atendimento-relacionamento` | Testar e medir o atendimento digital da marca e dos concorrentes |
| `/pemd:site-trafego` | Analisar o tráfego do site e comparar com concorrentes |
| `/pemd:site-experiencia` | Analisar arquitetura, usabilidade, acessibilidade e velocidade do site |
| `/pemd:site-seo` | Auditar o SEO e comparar com concorrentes |
| `/pemd:auditoria-midia-paga` | Auditar a mídia paga (Ads): medição, retorno, mensagem, público e verba |
| `/pemd:auditoria-social` | Levantar métricas das redes sociais e comparar |
| `/pemd:analise-sentimento` | Analisar conversas, sentimento e escolher monitoramento |
| `/pemd:swot` | Fechar o diagnóstico com SWOT, TOWS e matrizes |
| `/pemd:dna-organizacional` | Abrir o direcionamento: objetivos da organização e perfil competitivo |
| `/pemd:objetivos` | Escolher e escrever os objetivos do plano em formato SMART |
| `/pemd:orientacoes-estrategicas` | Definir o caminho: crescimento, posicionamento e direcionador |
| `/pemd:fatores-criticos` | Definir as condições para o plano dar certo |
| `/pemd:kpis` | Escolher os indicadores a partir dos objetivos |
| `/pemd:plano-tatico` | Abrir o plano tático: foco, Matriz de Canal x Público e ações |
| `/pemd:taticas-cliente` | Planejar ações para clientes atuais: área exclusiva e e-mail |
| `/pemd:taticas-prospects` | Atrair e converter potenciais clientes |
| `/pemd:taticas-revendedores` | Planejar a rede de revendas e distribuidores: programa, comunicação, ponto de venda, incentivos e leads |
| `/pemd:taticas-imprensa-influenciadores` | Planejar imprensa, influenciadores e eventos |
| `/pemd:taticas-colaboradores` | Planejar comunicação e marketing interno |
| `/pemd:taticas-talentos` | Atrair candidatos e planejar a marca empregadora |
| `/pemd:taticas-site` | Melhorar site, blog e landing pages, testar e responder leads |
| `/pemd:taticas-redes-sociais` | Decidir redes, dimensionar horas, planejar a conversa e a crise |
| `/pemd:taticas-midia-paga` | Planejar, lançar, acompanhar e ampliar anúncios |
| `/pemd:viabilidade` | Verba, retorno, caixa e ponto de equilíbrio do plano |
| `/pemd:acompanhamento` | Apresentar, colocar em prática e revisar o plano |

Cada skill começa pedindo os dados de que precisa e atualiza a ficha do projeto do cliente.

## Agentes

| Agente | Para quê |
| --- | --- |
| `conferente` | Confere a consistência entre as entregas, a ficha e a versão resumida no fim de cada etapa e antes de validar. Só lê e aponta: recebe cópias em texto numa pasta e tem apenas ferramentas de leitura de arquivos. Funciona onde o Claude abre subagentes (Cowork e Claude Code); no chat comum, a skill faz a mesma conferência na conversa |
| `revisor` | Revisor independente: julga se as conclusões do Diagnóstico, os objetivos, a estratégia e o plano seguem da evidência e se as premissas se sustentam. Usado antes de entregar análises com variáveis priorizadas, no fim da Etapa 2 e com o plano tático fechado. Lê cópias em texto numa pasta e pode abrir fontes na web (o Claude pode pedir permissão para isso), mas não escreve nada. No chat comum, o próprio autor faz a revisão e diz isso na entrega |
| `verificador` | Confere no texto oficial as regras que o projeto usa (leis, normas de órgãos e conselhos, termos de plataformas) e diz se cada afirmação confere, vai além, fica aquém ou diverge do texto. Usado antes de sair uma ação que dependa de uma regra e no fim do Diagnóstico e das Etapas 2 e 3. Lê cópias em texto e abre os textos oficiais na web; o Claude pode pedir permissão para cada site, e quem usa sempre o plugin pode liberar os sites oficiais nas configurações. Não escreve nada e não é parecer jurídico |
| `pesquisador` | Pesquisa em fontes públicas os fatos de que uma skill precisa (macroambiente, mercado, concorrentes, plataformas), seguindo o `fontes.md`, e devolve achados com fonte, tipo, datas e trecho literal. Usado quando a pesquisa tem muitas buscas, um pedido por fator ou tema, para que as buscas fiquem fora da conversa principal. Não interpreta, não prioriza e não pesquisa pessoas; o Claude pode pedir permissão para cada site | **Não envie dados de clientes para este repositório.**

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `skills/iniciar/` | Porta de entrada |
| `etapa-0-setup/` | Skills do Setup |
| `etapa-1-diagnostico/` | Skills do Diagnóstico |
| `etapa-2-direcionamento/` | Skills do Direcionamento |
| `etapa-3-plano-tatico/` | Skills do Plano Tático |
| `agents/` | Agentes conferente, revisor, verificador e pesquisador |
| `references/` | Regras, modelo de entrega, referências e divergências |

## Créditos

A auditoria de mídia paga não vem do livro. A divisão em retorno, oferta, público e verba e os bloqueios partem do [aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills), de Aaron He Zhu, publicado sob licença Apache 2.0. O texto foi reescrito, simplificado e adaptado ao PEMD e ao Brasil. O mesmo vale para a tática de mídia paga, o plano de crise e o registro de promessas.

A viabilidade econômica e financeira parte de Mitsuru Higuchi Yanaze, *Gestão de marketing e comunicação: avanços e aplicações* (3ª ed., Saraiva, 2020), capítulos 21 e 22, reescritos e com correções registradas nas divergências.

## Documentos

- [Regras das skills](references/regras-das-skills.md)
- [Modelo de entrega](references/modelo-de-entrega.md)
- [Modelo da ficha do projeto](references/ficha-do-projeto.md)
- [Controle de referências](references/referencias.md)
- [Divergências com outras fontes](references/divergencias.md)
- [Pesquisa com clientes e públicos](references/pesquisa.md)
- [Quando a marca vende serviço](references/servicos.md)
- [Dicionário de métricas](references/metricas.md)
- [Fontes: como pesquisar e o que aceitar](references/fontes.md)
- [Revisão independente: quando pedir e o que mandar ao revisor](references/revisao-independente.md)

## Licença

Apache 2.0: veja [LICENSE](LICENSE) e [NOTICE](NOTICE). Pode usar, modificar e redistribuir, inclusive comercialmente, mantendo os avisos de autoria e indicando o que mudou.
