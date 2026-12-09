# Modelo de entrega

Toda skill entrega neste formato. Escreva em linguagem simples, curta e visual, para quem não é de Marketing.

## Cabeçalho

Cliente, objeto do PEMD, etapa, data, versão e quem preparou.

## Resumo

Comece pelos principais achados, antes dos detalhes. Muitos leitores param aqui.

## 1. O que foi feito

Uma ou duas frases.

## 2. Método

Fontes consultadas, ferramentas e período coberto.

## 3. Dados

Tabelas, listas, gráficos e capturas de tela, ainda sem interpretar. Toda figura ou tabela leva fonte e data.

Cada informação leva uma marca:

- `Informado`: veio do usuário ou do cliente.
- `Pesquisado`: com fonte e data.
- `Estimado`: com a premissa usada.

O que não foi obtido aparece como `Lacuna`. Nunca preencha uma lacuna com suposição sem marca.

Nas tabelas comparativas, a ordem das colunas é: a marca, os concorrentes e, por último e destacado, o benchmark. Use verde para positivo, vermelho para negativo e laranja ou cinza para neutro. A cor nunca vai sozinha: cada nível tem também um símbolo ou palavra própria (por exemplo, `✓ bom`, `~ médio`, `✕ ruim`, `– não se aplica`), com legenda.

## 4. Análise

Problemas, pontos fortes, comparação com concorrentes ou benchmarks e caminhos possíveis. Ideias de ação podem aparecer como sementes; o plano tático vem na Etapa 3. Explicação de causa sem dado que a sustente é hipótese (`Estimado`).

## Conclusão da etapa

Ao terminar o conjunto de análises, consolide os principais achados e os rumos possíveis num resumo único.

## Fechamento

- **Lacunas:** o que falta e quem pode fornecer.
- **Complementos de fora do PEMD:** quais foram usados nesta entrega.
- **Validação:** nome e data de quem aprovou.

## Onde guardar

Quem usa pode nunca ter ligado uma pasta ao Claude. Não presuma: veja o que você consegue fazer nesta conversa e explique em linguagem simples só o caso que vale.

```
PEMD/
└── nome-do-cliente/
    ├── ficha-do-projeto.md
    ├── 0-setup/
    ├── 1-diagnostico/
    └── dados/          (exportações e planilhas recebidas)
```

**Caso 1: há uma pasta conectada.** Crie você mesmo a estrutura que faltar e grave os arquivos. Diga onde ficaram.

**Caso 2: a pessoa usa o Claude no computador, mas não conectou a pasta.** Com plano pago e o aplicativo Claude para computador, peça que ela:

1. Crie uma pasta chamada `PEMD` em Documentos. Uma só serve para todos os clientes.
2. Na conversa, clique em **+**, escolha **Add folder** (adicionar pasta) e selecione a pasta `PEMD`.

Se numa conversa nova a pasta não aparecer para você, peça para repetir o passo 2.

**Caso 3: sem acesso a pasta** (navegador, celular ou plano gratuito). Entregue a ficha e cada entrega como arquivos para baixar. Se não puder criar arquivos, entregue o texto para copiar. Peça que a pessoa:

1. Guarde os arquivos numa pasta por cliente.
2. Na próxima conversa, anexe a `ficha-do-projeto.md` e as entregas que a skill pedir.

Só diga que salvou o que de fato gravou. Dados de clientes nunca vão para o repositório do plugin.
