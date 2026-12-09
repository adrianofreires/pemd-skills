# Ferramentas de melhoria

Escolha pela pergunta, não pela ferramenta. Comece com o que a organização já usa. Planos, preços e funções mudam: confira no dia. A situação do Clarity e do Adobe XD foi conferida em 08/12/2026, em parte por páginas de terceiros; as demais ferramentas são citadas sem nova conferência.

| Pergunta | Ferramenta | Cuidado |
| --- | --- | --- |
| Como chegam pela busca? | Google Search Console | Só mostra o próprio site |
| O que fazem no site? | Google Analytics ou outra de estatísticas | Base legal e aviso de cookies (guia da ANPD) |
| Onde travam? | [Microsoft Clarity](https://clarity.microsoft.com) (mapas de calor e gravações, sem custo) | Grava a navegação: informe na política de privacidade, mantenha os campos mascarados e tenha base legal. Para visitas da Europa, do Reino Unido e da Suíça, exige sinal de consentimento |
| Está rápido? | PageSpeed Insights, GTmetrix | Separe teste de laboratório de dado de visitante real |
| Está acessível? | WAVE, Lighthouse | É triagem; veja o roteiro em `site-experiencia` |
| A pessoa entende? | Observar algumas pessoas do público fazendo as tarefas | Não ajude enquanto observa |
| Para onde olham e o que sentem? | Rastreamento do olhar e outros, em [neuromarketing](neuromarketing.md) | Caro; dados podem ser sensíveis |
| Como desenhar antes? | Papel, slides, Figma, Penpot, Miro, Whimsical, Lucidchart | O Adobe XD, citado no livro, está em [modo de manutenção](https://www.theregister.com/2024/01/31/adobe_no_plans_to_invest/): não comece projeto novo nele |
| A mudança melhorou a conversão? | [teste_ab.py](../etapa-3-plano-tatico/taticas-site/scripts/teste_ab.py) | Pouco tráfego não permite testar detalhes |
| Quanto demoramos a responder um lead? | [tempo_resposta.py](../etapa-3-plano-tatico/taticas-site/scripts/tempo_resposta.py) | Precisa da data do primeiro contato |
| Quanto custa cada cliente? | [cac_roas.py](../etapa-1-diagnostico/auditoria-midia-paga/scripts/cac_roas.py) | Depende da origem registrada em cada venda |

Antes de instalar um código de terceiro no site, pergunte: que dados ele coleta, quem os recebe, quanto pesa na página e quem vai olhar o resultado.
