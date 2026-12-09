#!/usr/bin/env python3
"""Planeja e lê um teste A/B de conversão. Usa só a biblioteca padrão.

  python3 teste_ab.py tamanho --taxa 3 --melhora 20 [--visitas-dia 200]
  python3 teste_ab.py resultado --a VISITAS CONVERSOES --b VISITAS CONVERSOES

--taxa é a conversão atual em %. --melhora é o ganho relativo que vale a pena
detectar (20 = passar de 3% para 3,6%). Com mais de uma versão contra a atual,
informe --comparacoes (3 versões novas = 3).
"""
import argparse
import math
from statistics import NormalDist

NORMAL = NormalDist()


def br(x, casas=2):
    return f"{x:.{casas}f}".replace(".", ",")


def tamanho(args):
    p1 = args.taxa / 100
    p2 = p1 * (1 + args.melhora / 100)
    if not (0 < p1 < 1 and 0 < p2 < 1 and p1 != p2):
        raise SystemExit("Informe taxa entre 0 e 100 e uma melhora que mantenha a nova taxa nesse intervalo.")
    za = NORMAL.inv_cdf(1 - 0.05 / args.comparacoes / 2)
    zb = NORMAL.inv_cdf(0.80)
    media = (p1 + p2) / 2
    n = math.ceil((za * math.sqrt(2 * media * (1 - media))
                   + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2)
    versoes = args.comparacoes + 1
    print(f"Para distinguir {br(p1 * 100)}% de {br(p2 * 100)}%: {n} visitas por versão, {n * versoes} no total.")
    print("Premissas: 5% de chance de falso positivo (dividida entre as comparações) e 80% de chance de detectar o ganho.")
    if args.visitas_dia:
        dias = math.ceil(n * versoes / args.visitas_dia)
        semanas = math.ceil(dias / 7)
        print(f"Com {args.visitas_dia} visitas por dia: {dias} dias. Rode semanas inteiras: {semanas} semana(s).")
        if semanas > 8:
            print("Aviso: teste longo demais para este tráfego. Teste uma mudança maior ou observe pessoas usando a página.")


def resultado(args):
    (na, ca), (nb, cb) = args.a, args.b
    for n, c in ((na, ca), (nb, cb)):
        if n <= 0 or c < 0 or c > n:
            raise SystemExit("Visitas devem ser positivas e conversões não podem passar das visitas.")
    pa, pb = ca / na, cb / nb
    junta = (ca + cb) / (na + nb)
    ep_junto = math.sqrt(junta * (1 - junta) * (1 / na + 1 / nb))
    p = 2 * (1 - NORMAL.cdf(abs(pb - pa) / ep_junto)) if ep_junto else 1.0
    alfa = 0.05 / args.comparacoes
    ep = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    z = NORMAL.inv_cdf(1 - alfa / 2)
    baixo, alto = (pb - pa - z * ep) * 100, (pb - pa + z * ep) * 100
    print(f"A: {br(pa * 100)}%   B: {br(pb * 100)}%")
    print(f"Diferença (B - A): {br((pb - pa) * 100)} ponto(s); intervalo de {br((1 - alfa) * 100, 1)}%: {br(baixo)} a {br(alto)}")
    print(f"Valor-p: {br(p, 4)} (limite {br(alfa, 4)})")
    if min(ca, cb, na - ca, nb - cb) < 10:
        print("Aviso: poucas conversões; este cálculo não é confiável. Não conclua.")
    elif p < alfa:
        print("Diferença difícil de explicar só pelo acaso. Veja se o tamanho do ganho paga a mudança.")
    else:
        print("Não dá para separar do acaso. Isso não prova que as versões são iguais.")
    print("A leitura só vale se a duração foi definida antes de começar.")


def main():
    parser = argparse.ArgumentParser(description="Teste A/B de conversão")
    sub = parser.add_subparsers(dest="modo", required=True)
    t = sub.add_parser("tamanho")
    t.add_argument("--taxa", type=float, required=True)
    t.add_argument("--melhora", type=float, required=True)
    t.add_argument("--visitas-dia", type=int)
    t.add_argument("--comparacoes", type=int, default=1)
    t.set_defaults(funcao=tamanho)
    r = sub.add_parser("resultado")
    r.add_argument("--a", type=int, nargs=2, required=True, metavar=("VISITAS", "CONVERSOES"))
    r.add_argument("--b", type=int, nargs=2, required=True, metavar=("VISITAS", "CONVERSOES"))
    r.add_argument("--comparacoes", type=int, default=1)
    r.set_defaults(funcao=resultado)
    args = parser.parse_args()
    if args.comparacoes < 1:
        raise SystemExit("--comparacoes deve ser 1 ou mais.")
    args.funcao(args)


if __name__ == "__main__":
    main()
