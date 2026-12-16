#!/usr/bin/env python3
"""Contas rápidas de marketing, com as fórmulas de references/metricas.md. Só biblioteca padrão.

  python3 metricas.py margem --preco 15 --custo 10        margem e markup de um item
  python3 metricas.py margem --markup 50                  converte markup em margem
  python3 metricas.py margem --margem 33,3                converte margem em markup

  python3 metricas.py empate --fixos 20000 --preco 50 --custo-variavel 30 [--lucro 5000]
      unidades e receita para empatar (ou para chegar ao lucro pedido)

  python3 metricas.py cliente --margem 300 --retencao 80 --desconto 12 \
      [--conversao 1,2 --margem-inicial 10 --gasto-prospect 0,80]
      valor do cliente (margem por período, retenção e desconto em % por período);
      com os três últimos, valor esperado de cada prospect abordado

  python3 metricas.py elasticidade --preco1 100 --qtd1 500 --preco2 110 --qtd2 440 [--custo 60]
      elasticidade entre dois preços testados; com --custo, o preço que maximiza
      a margem total nos dois formatos de curva (linear e de elasticidade constante)

Valores aceitam vírgula ou ponto (1.234,56 ou 1234.56). Percentuais vão sem o símbolo (80, não 0,8).
"""
import argparse
import math


def numero(valor):
    texto = str(valor).replace("R$", "").replace("%", "").replace(" ", "").replace("\xa0", "").strip()
    if not texto:
        raise SystemExit(f"Valor que não é número: {valor!r}")
    negativo = False
    if texto.startswith("(") and texto.endswith(")"):
        negativo = True
        texto = texto[1:-1].strip()
    if texto.startswith("-"):
        negativo = not negativo
        texto = texto[1:].strip()
    elif texto.startswith("+"):
        texto = texto[1:].strip()
    if "," in texto and "." in texto:
        if texto.rfind(",") > texto.rfind("."):
            texto = texto.replace(".", "").replace(",", ".")
        else:
            texto = texto.replace(",", "")
    elif "," in texto:
        if texto.count(",") > 1:
            texto = texto.replace(",", "")
        else:
            antes, depois = texto.split(",")
            if len(depois) == 3 and antes not in ("", "0") and len(antes) <= 3:
                texto = antes + depois
            else:
                texto = antes + "." + depois
    elif "." in texto:
        if texto.count(".") > 1:
            texto = texto.replace(".", "")
        else:
            antes, depois = texto.split(".")
            if len(depois) == 3 and antes not in ("", "0") and len(antes) <= 3:
                texto = antes + depois
    try:
        resultado = float(texto)
    except ValueError:
        raise SystemExit(f"Valor que não é número: {valor!r}")
    return -resultado if negativo else resultado


def reais(valor):
    texto = f"{abs(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"-R$ {texto}" if valor < 0 else f"R$ {texto}"


def pct(valor, casas=1):
    return f"{valor * 100:.{casas}f}%".replace(".", ",")


def dec(valor, casas=2):
    return f"{valor:.{casas}f}".replace(".", ",")


def margem(args):
    if args.preco is not None and args.custo is not None:
        preco, custo = numero(args.preco), numero(args.custo)
        if preco <= 0 or custo < 0:
            raise SystemExit("Preço precisa ser maior que zero e custo não pode ser negativo.")
        m = (preco - custo) / preco
        k = (preco - custo) / custo if custo else float("inf")
        print(f"Margem sobre o preço: {pct(m)}  (lucro bruto de {reais(preco - custo)} por unidade)")
        print(f"Markup sobre o custo: {pct(k) if custo else 'sem custo informado'}")
    elif args.markup is not None:
        k = numero(args.markup) / 100
        if k <= -1:
            raise SystemExit("Markup precisa ser maior que -100%.")
        print(f"Markup de {pct(k)} = margem de {pct(k / (1 + k))} sobre o preço")
    elif args.margem is not None:
        m = numero(args.margem) / 100
        if m >= 1:
            raise SystemExit("Margem precisa ser menor que 100%.")
        print(f"Margem de {pct(m)} = markup de {pct(m / (1 - m))} sobre o custo")
    else:
        raise SystemExit("Informe --preco e --custo, ou --markup, ou --margem.")
    print("Margem é sempre sobre o preço de venda; markup, sobre o custo. Não troque um pelo outro.")


def empate(args):
    fixos, preco, cv = numero(args.fixos), numero(args.preco), numero(args.custo_variavel)
    lucro = numero(args.lucro) if args.lucro is not None else 0.0
    if fixos < 0 or preco <= 0 or cv < 0:
        raise SystemExit("Custos não podem ser negativos e preço precisa ser maior que zero.")
    contribuicao = preco - cv
    if contribuicao <= 0:
        raise SystemExit("O preço não cobre o custo variável: não há ponto de equilíbrio.")
    unidades = (fixos + lucro) / contribuicao
    unidades_int = max(0, math.ceil(unidades - 1e-9))
    alvo = f"lucro de {reais(lucro)}" if lucro else "empatar"
    print(f"Margem de contribuição: {reais(contribuicao)} por unidade ({pct(contribuicao / preco)} do preço)")
    if abs(unidades - unidades_int) > 1e-6:
        print(
            f"Para {alvo}: {unidades_int} unidades ({reais(unidades_int * preco)} de receita); "
            f"exato: {dec(unidades, 1)} unidades ({reais(unidades * preco)})"
        )
    else:
        print(f"Para {alvo}: {unidades_int} unidades, ou {reais(unidades_int * preco)} de receita")
    print("Custos fixos são os que não mudam com a quantidade vendida no período analisado.")


def cliente(args):
    m, r, d = numero(args.margem), numero(args.retencao) / 100, numero(args.desconto) / 100
    if not 0 <= r < 1:
        raise SystemExit("Retenção precisa estar entre 0 e 100% (exclusive).")
    if d < 0:
        raise SystemExit("Desconto não pode ser negativo.")
    vida = m * r / (1 + d - r)
    print(f"Valor do cliente: {reais(vida)}")
    print(f"  margem de {reais(m)} por período, retenção de {pct(r)} e desconto de {pct(d)} por período;")
    print(f"  duração média esperada da relação: {dec(1 / (1 - r), 1)} períodos.")
    print("  Supõe margem e retenção constantes e começa no período depois da primeira compra.")
    extras = (args.conversao, args.margem_inicial, args.gasto_prospect)
    if any(x is not None for x in extras):
        if None in extras:
            raise SystemExit("Para o valor do prospect, informe --conversao, --margem-inicial e --gasto-prospect.")
        conv = numero(args.conversao) / 100
        inicial, gasto = numero(args.margem_inicial), numero(args.gasto_prospect)
        prospect = conv * (inicial + vida) - gasto
        teto = conv * (inicial + vida)
        print(f"Valor de cada prospect abordado: {reais(prospect)}")
        print(f"  ({pct(conv, 2)} viram clientes; gasto de {reais(gasto)} por prospect)")
        print(f"  Gasto máximo por prospect para não perder dinheiro: {reais(teto)}")
        print("  Positivo: a abordagem se paga. Negativo: reveja público, oferta ou gasto.")
    print("Use números do próprio cliente; o que for estimado entra como `Estimado`.")


def elasticidade(args):
    p1, q1, p2, q2 = (numero(x) for x in (args.preco1, args.qtd1, args.preco2, args.qtd2))
    if p1 <= 0 or p2 <= 0 or q1 <= 0 or q2 <= 0 or p1 == p2:
        raise SystemExit("Preços e quantidades precisam ser positivos, com dois preços diferentes.")
    e = ((q2 - q1) / ((q1 + q2) / 2)) / ((p2 - p1) / ((p1 + p2) / 2))
    print(f"Elasticidade entre os dois preços: {dec(e)}")
    if e >= 0:
        print("  Positiva: a quantidade subiu junto com o preço. Provavelmente outra coisa mudou ao mesmo tempo; não use.")
        return
    print("  Sensível a preço (vende proporcionalmente mais que o preço muda)." if e < -1
          else "  Pouco sensível a preço nessa faixa.")
    print("  Referência: média de -2,62 em 1.851 estimativas, a maioria de bens de consumo (veja references/metricas.md).")
    if args.custo is None:
        return
    c = numero(args.custo)
    if c < 0:
        raise SystemExit("Custo não pode ser negativo.")
    b = (q1 - q2) / (p2 - p1)
    a = q1 + b * p1
    p_lin = p_const = None
    if b > 0:
        preco_max = a / b
        if preco_max <= c:
            print(f"Curva linear: o preço máximo estimado ({reais(preco_max)}) não cobre o custo ({reais(c)}).")
        else:
            p_lin = (preco_max + c) / 2
            print(f"Curva linear pelos dois pontos: preço que maximiza a margem total ≈ {reais(p_lin)}"
                  f" (preço máximo em que alguém compra ≈ {reais(preco_max)})")
    if e < -1:
        p_const = c * e / (1 + e)
        print(f"Elasticidade constante: preço ótimo ≈ {reais(p_const)} (margem de {pct(-1 / e)} sobre o preço)")
    else:
        print("Elasticidade constante: com |elasticidade| até 1, a conta manda subir o preço sem limite;"
              " teste um degrau maior em vez de confiar nela.")
    menor, maior = min(p1, p2), max(p1, p2)
    sugeridos = [x for x in (p_lin, p_const) if x is not None]
    if any(x > maior * 1.3 or x < menor * 0.7 for x in sugeridos):
        print("Atenção: o preço sugerido fica longe dos preços testados; a curva pode não valer lá. Teste um passo de cada vez.")
    print("Os dois formatos dão respostas diferentes; trate como faixa a testar, não como preço final.")
    print("Só vale se nada mais mudou entre os dois períodos ou regiões (concorrente, estação, mídia).")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="conta", required=True)

    s = sub.add_parser("margem")
    s.add_argument("--preco"); s.add_argument("--custo")
    s.add_argument("--markup"); s.add_argument("--margem")
    s.set_defaults(func=margem)

    s = sub.add_parser("empate")
    s.add_argument("--fixos", required=True); s.add_argument("--preco", required=True)
    s.add_argument("--custo-variavel", required=True); s.add_argument("--lucro")
    s.set_defaults(func=empate)

    s = sub.add_parser("cliente")
    s.add_argument("--margem", required=True); s.add_argument("--retencao", required=True)
    s.add_argument("--desconto", required=True)
    s.add_argument("--conversao"); s.add_argument("--margem-inicial"); s.add_argument("--gasto-prospect")
    s.set_defaults(func=cliente)

    s = sub.add_parser("elasticidade")
    for nome in ("--preco1", "--qtd1", "--preco2", "--qtd2"):
        s.add_argument(nome, required=True)
    s.add_argument("--custo")
    s.set_defaults(func=elasticidade)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
