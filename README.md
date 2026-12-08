# pemd-skills

Skills para conduzir um Planejamento Estratégico de Marketing na Era Digital (PEMD), seguindo a metodologia de Nino Carvalho (DVS Editora, 2023).

Projeto independente e não oficial, sem vínculo com o autor ou a editora. As skills não substituem o livro: os roteiros são escritos com palavras próprias e a leitura da obra é recomendada.

## Situação

Versão 0.5.0: a Etapa 0 (Setup) e, na Etapa 1, o macroambiente, as capacidades internas, o atendimento e o tráfego do site estão prontos para teste. A experiência do cliente no site está parcial (arquitetura da informação). O restante ainda não tem skills.

## Instalação

No Claude, em **Plugins**, adicione o marketplace `adrianofreires/pemd-skills` e instale o plugin **pemd**. No Claude Code:

```
/plugin marketplace add adrianofreires/pemd-skills
/plugin install pemd@pemd-skills
```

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
| `/pemd:site-experiencia` | Analisar a experiência no site (por enquanto, arquitetura da informação) |

Cada skill começa pedindo os dados de que precisa. Guarde as entregas na pasta do cliente. **Não envie dados de clientes para este repositório.**

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `skills/iniciar/` | Porta de entrada |
| `etapa-0-setup/` | Skills do Setup |
| `etapa-1-diagnostico/` | Skills do Diagnóstico |
| `references/` | Regras, modelo de entrega, referências e divergências |

## Documentos

- [Regras das skills](references/regras-das-skills.md)
- [Modelo de entrega](references/modelo-de-entrega.md)
- [Controle de referências](references/referencias.md)
- [Divergências com outras fontes](references/divergencias.md)
