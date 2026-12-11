---
name: site-trafego
description: Etapa 1 do PEMD, auditoria de tráfego do site. Use quando o usuário quiser analisar visitas, usuários, páginas vistas, origem do tráfego, rejeição ou duração no site, landing page ou blog de uma marca, ler dados do Google Analytics, Matomo ou Adobe Analytics, ou comparar o tráfego com concorrentes usando SimilarWeb, Semrush ou ferramenta parecida.
---

# Tráfego do site (Etapa 1)

Leia antes: `../../references/regras-das-skills.md` e `../../references/modelo-de-entrega.md`.

Primeira das três auditorias do site (tráfego, experiência do cliente e SEO). O site é o principal canal e o único que a organização controla por inteiro: o que ela publica e os dados que coleta. Vale também para landing pages, blogs e outras páginas.

Faça em duas fases: primeiro a própria marca, a fundo; depois a comparação com concorrentes e benchmarks.

## 1. Peça os dados

| Dado | Para quê | Obrigatório |
| --- | --- | --- |
| Endereços a auditar (site, blog, landing pages) e tipo de site (institucional, loja, notícias) | Definir escopo e com quem comparar | Sim |
| Ao menos 2 ou 3 concorrentes e benchmarks (Etapa 0) | Comparação | Sim |
| Acesso ou exportação do analytics (Google Analytics, Adobe Analytics, Matomo) | Dados reais da marca | Sim; sem analytics, é o primeiro achado |
| Histórico de 6 a 12 meses e recorte dos últimos 3 meses | Sazonalidade, tendência e momento atual | Sim |
| O que conta como conversão e quais eventos estão configurados | Ligar tráfego a resultado | Recomendado |
| Mudanças no período (site novo, troca de ferramenta, campanhas, quedas) | Explicar picos sem adivinhar | Recomendado |
| Ferramentas pagas a que a agência ou o cliente têm acesso | Melhorar a comparação | Opcional |

Peça relatórios agregados. Não peça dados que identifiquem visitantes.

Se você não conseguir abrir uma ferramenta, peça a exportação ou a captura de tela. Nunca preencha um número de memória.

## 2. Confira a medição

*Complemento de fora do PEMD.* Antes de analisar, verifique se a coleta é confiável:

- A tag dispara em todas as páginas, uma única vez.
- Acessos da equipe e testes estão separados.
- As conversões são registradas de ponta a ponta (por exemplo, um envio do formulário web-to-lead aparece no analytics e no Perfex).
- Links de campanha usam UTM.
- O aviso de cookies muda o que é medido? Registre. Para dizer se o site precisa pedir consentimento, siga a regra 20 de [regras das skills](../../references/regras-das-skills.md). O [guia da ANPD sobre cookies](https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf) admite o legítimo interesse para medir audiência em certos contextos (dados agregados, sem formar perfil) e trata o banner como boa prática; ferramentas que gravam sessões ou servem a anúncios pedem mais cuidado. Confira a versão vigente.

Falha de medição é achado e entra nas correções urgentes.

## 3. A própria marca

Métricas mínimas, mesmo em empresa pequena. Acrescente as que a empresa valoriza.

| Métrica | O que olhar |
| --- | --- |
| Visitas (sessões), visitantes (usuários) e páginas vistas | Volume e as razões: visitas por visitante, páginas por visita, páginas por visitante |
| Páginas e seções mais e menos acessadas | O que interessa e o que está escondido |
| Duração média | Se há tempo para o que a página propõe |
| Taxa de rejeição | Leia a definição da ferramenta antes |
| Tecnologia | Celular ou computador, navegador, sistema, resolução |
| Localização | Onde estão os visitantes |
| Origem do tráfego | Busca, direto, referências, redes sociais, campanhas |
| Perfil | Cidade, idade e outros dados disponíveis, com a cobertura informada |

**Rejeição no GA4** é a parcela de sessões sem engajamento: [engajada é a que passa de 10 segundos, tem evento principal ou 2 páginas vistas](https://support.google.com/analytics/answer/12195621) (*complemento*). Não compare com a rejeição do antigo Universal Analytics nem com a de outra ferramenta.

## 4. Comparação

- Use **a mesma ferramenta para todas as marcas**, incluindo a própria. Não compare o seu analytics com a estimativa do concorrente.
- Opções gratuitas ou com plano grátis: SimilarWeb (preferência do autor; pode não mostrar sites muito pequenos), Semrush, Ubersuggest, SpyFu, WooRank, Website Grader, Nibbler, Sitechecker. Paga: Comscore. Ferramentas mudam: confirme que existem e o que o plano mostra.
- Google Trends não serve para comparar audiência (use na auditoria de SEO).
- Todo número de concorrente é `Estimado`.
- *Complemento de fora do PEMD:* zero numa ferramenta de estimativa quer dizer que ela não enxerga o site, o que é comum em sites pequenos e locais. Escreva "sem dado", não "sem tráfego". Para saber se um concorrente anuncia, não use o tráfego pago estimado: consulte o [Centro de Transparência de Anúncios do Google](https://adstransparency.google.com) e a [Biblioteca de Anúncios da Meta](https://www.facebook.com/ads/library), ou pesquise na cidade, pelo celular.
- Ordene as marcas só por **visitas e visitantes** estimados: aí a posição relativa tende a se manter.
- Rejeição e duração de concorrentes são pista fraca: se mostrar, não conclua quem é melhor. *Ajuste de fora do PEMD:* nessas duas, as estimativas acompanham bem menos o Google Analytics do próprio site ([Jansen et al., 2022](https://doi.org/10.1371/journal.pone.0268212)).
- Compare com sites do mesmo tipo: loja virtual, portal de notícias e site institucional têm padrões diferentes.
- Registre ferramenta, plano, país e período de cada coleta.

## 5. Análise

Para cada métrica: o que mostra, por que importa para os objetivos, como a marca está diante dos concorrentes. Causa sem dado que a sustente é hipótese (`Estimado`).

## 6. Entrega

Use o modelo de entrega, com:

- Tabela e gráficos da marca (12 meses e últimos 3), cada um com uma leitura curta.
- Tabela comparativa: marca, concorrentes e benchmark destacado.
- Forças e fraquezas com evidência (vão para a SWOT).
- Correções urgentes (medição quebrada, página que importa sem acesso) separadas das ideias para o plano tático.
- Perguntas que o tráfego levantou para a auditoria de experiência.

## 7. Pronto para avançar quando

- A medição foi conferida, ou os problemas estão registrados.
- Todas as marcas foram medidas na mesma ferramenta e período.
- Cada número tem fonte, data e marca (`Informado`, `Pesquisado` ou `Estimado`).

**Próximo passo:** `site-experiencia`.
