#!/usr/bin/env python3
"""Rede de revendas: quem compra, quanto a rede depende de poucos e quanto da promoção chega ao cliente.

Serve para CSV exportado de qualquer planilha ou sistema. Só biblioteca padrão.

Resumo da rede (uma linha por parceiro):
  python3 rede.py parceiros.csv --listar
  python3 rede.py parceiros.csv --parceiro "Revenda" --compras "Compras 12m" \
      [--vendas "Vendas ao cliente 12m"] [--grupo "Região"]

  --compras  quanto o parceiro comprou da marca no período (sell-in)
  --vendas   opcional; quanto ele vendeu ao cliente final no mesmo período (sell-out)
  --grupo    opcional; região, tipo ou nível do parceiro

Repasse de promoção (uma linha por produto e loja, ou por pedido):
  python3 rede.py promocao.csv --repasse --preco-normal "Preço antes" \
      --preco-promo "Preço na promoção" --desconto "Desconto dado à revenda por unidade"

  Repasse = queda do preço ao cliente ÷ desconto dado à revenda. 100% = repassou tudo.
  Use preços ao cliente observados (visita, foto, site), não a tabela sugerida.
"""
import argparse
import csv
import statistics


def ler(caminho):
    for codificacao in ("utf-8-sig", "latin-1"):
        try:
            with open(caminho, newline="", encoding=codificacao) as arquivo:
                texto = arquivo.read()
            break
        except UnicodeDecodeError:
            continue
    linhas = texto.splitlines()
    if not linhas:
        raise SystemExit("Arquivo vazio.")
    separador = max((";", ",", "\t"), key=linhas[0].count)
    leitor = csv.DictReader(texto.splitlines(keepends=True), delimiter=separador)
    return leitor.fieldnames or [], list(leitor)


def numero(valor):
    """Aceita 1.234,56 / 1234,56 / 1,234.56 / 1234.56 / R$ 1.234 / vazio."""
    texto = (valor or "").replace("R$", "").replace(" ", "").replace(" ", "").strip()
    if not texto or texto == "-":
        return 0.0
    negativo = texto.startswith("(") and texto.endswith(")")
    texto = texto.strip("()")
    if "," in texto and "." in texto:
        if texto.rfind(",") > texto.rfind("."):
            texto = texto.replace(".", "").replace(",", ".")
        else:
            texto = texto.replace(",", "")
    elif "," in texto:
        texto = texto.replace(",", ".") if len(texto.split(",")[-1]) != 3 else texto.replace(",", "")
    elif texto.count(".") > 1 or (texto.count(".") == 1 and len(texto.split(".")[-1]) == 3):
        texto = texto.replace(".", "")
    try:
        resultado = float(texto)
    except ValueError:
        raise SystemExit(f"Valor que não é número: {valor!r}")
    return -resultado if negativo else resultado



def reais(valor):
    texto = f"{abs(valor):,.0f}".replace(",", ".")
    return f"-R$ {texto}" if valor < 0 else f"R$ {texto}"


def pct(x):
    return f"{x * 100:.0f}%".replace(".", ",")


def coluna(campos, nome):
    if nome not in campos:
        raise SystemExit(f"Coluna {nome!r} não encontrada. Colunas: {', '.join(campos)}")
    return nome


def resumo(campos, linhas, a):
    cp = coluna(campos, a.parceiro)
    cc = coluna(campos, a.compras)
    cv = coluna(campos, a.vendas) if a.vendas else None
    cg = coluna(campos, a.grupo) if a.grupo else None
    dados = {}
    for l in linhas:
        nome = (l.get(cp) or "").strip()
        if not nome:
            continue
        d = dados.setdefault(nome, {"compras": 0.0, "vendas": 0.0, "grupo": ""})
        d["compras"] += numero(l.get(cc))
        if cv:
            d["vendas"] += numero(l.get(cv))
        if cg and not d["grupo"]:
            d["grupo"] = (l.get(cg) or "").strip() or "sem grupo"
    if not dados:
        raise SystemExit("Nenhum parceiro com nome na coluna indicada.")
    total = sum(d["compras"] for d in dados.values())
    ativos = [n for n, d in dados.items() if d["compras"] > 0]
    print(f"Parceiros na lista: {len(dados)}")
    print(f"Compraram no período: {len(ativos)} ({pct(len(ativos) / len(dados))})")
    print(f"Compras somadas: {reais(total)}")
    if total <= 0:
        return
    ordem = sorted(dados.items(), key=lambda kv: kv[1]["compras"], reverse=True)
    acum, n80 = 0.0, None
    for k, (_, d) in enumerate(ordem, 1):
        acum += d["compras"]
        if n80 is None and acum >= 0.8 * total:
            n80 = k
    topo = max(1, round(len(ordem) * 0.2))
    parte = pct(sum(d['compras'] for _, d in ordem[:topo]) / total)
    quem = "O maior parceiro" if topo == 1 else f"Os {topo} maiores"
    verbo = "soma" if topo == 1 else "somam"
    print(f"{quem} (20% da lista) {verbo} {parte} das compras.")
    print(f"{n80} parceiro(s) fazem 80% das compras.")
    print("Maiores:")
    for nome, d in ordem[:5]:
        print(f"  {nome}: {reais(d['compras'])} ({pct(d['compras'] / total)})")
    if cg:
        print("Por grupo:")
        grupos = {}
        for d in dados.values():
            g = grupos.setdefault(d["grupo"], [0, 0, 0.0])
            g[0] += 1
            g[1] += d["compras"] > 0
            g[2] += d["compras"]
        for g, (n, at, v) in sorted(grupos.items(), key=lambda kv: -kv[1][2]):
            print(f"  {g}: {n} parceiro(s), {at} com compra, {pct(v / total)} das compras")
    if cv:
        com_venda = {n: d for n, d in dados.items() if d["vendas"] > 0 or d["compras"] > 0}
        tv = sum(d["vendas"] for d in com_venda.values())
        if tv:
            razao = f"{total / tv:.2f}".replace(".", ",")
            print(f"Vendas ao cliente final somadas: {reais(tv)} (compras ÷ vendas = {razao})")
        else:
            print("Sem vendas ao cliente final informadas.")
        alerta = [(n, d) for n, d in com_venda.items() if d["compras"] > 1.2 * d["vendas"]]
        if alerta:
            print("Compraram mais de 20% acima do que venderam (estoque parado ou compra adiantada):")
            for n, d in sorted(alerta, key=lambda kv: kv[1]["compras"] - kv[1]["vendas"], reverse=True)[:10]:
                print(f"  {n}: comprou {reais(d['compras'])}, vendeu {reais(d['vendas'])}")
        print("Compras e vendas precisam ser do mesmo período e na mesma base de preço (ambas a preço de compra, por exemplo).")


def repasse(campos, linhas, a):
    cn = coluna(campos, a.preco_normal)
    cp = coluna(campos, a.preco_promo)
    cd = coluna(campos, a.desconto)
    taxas, sem = [], 0
    for l in linhas:
        desc = numero(l.get(cd))
        if desc <= 0:
            sem += 1
            continue
        taxas.append((numero(l.get(cn)) - numero(l.get(cp))) / desc)
    if not taxas:
        raise SystemExit("Nenhuma linha com desconto dado à revenda maior que zero.")
    print(f"Linhas lidas: {len(taxas)}" + (f" (ignoradas {sem} sem desconto)" if sem else ""))
    print(f"Repasse médio: {pct(statistics.mean(taxas))}; mediana: {pct(statistics.median(taxas))}")
    faixas = [("nada ou preço subiu (<= 0%)", lambda t: t <= 0), ("até metade (0 a 50%)", lambda t: 0 < t <= 0.5),
              ("mais da metade (50 a 100%)", lambda t: 0.5 < t < 1), ("tudo ou mais (>= 100%)", lambda t: t >= 1)]
    for nome, f in faixas:
        n = sum(1 for t in taxas if f(t))
        print(f"  {nome}: {n} ({pct(n / len(taxas))})")
    print("Repasse abaixo de 100% não é irregular: a revenda decide o próprio preço. Use o número para escolher onde vale dar desconto.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("arquivo")
    p.add_argument("--listar", action="store_true")
    p.add_argument("--parceiro")
    p.add_argument("--compras")
    p.add_argument("--vendas")
    p.add_argument("--grupo")
    p.add_argument("--repasse", action="store_true")
    p.add_argument("--preco-normal")
    p.add_argument("--preco-promo")
    p.add_argument("--desconto")
    a = p.parse_args()
    campos, linhas = ler(a.arquivo)
    if a.listar:
        print("Colunas:", ", ".join(campos))
        print("Linhas:", len(linhas))
        return
    if a.repasse:
        if not (a.preco_normal and a.preco_promo and a.desconto):
            raise SystemExit("Para --repasse, informe --preco-normal, --preco-promo e --desconto.")
        repasse(campos, linhas, a)
    else:
        if not (a.parceiro and a.compras):
            raise SystemExit("Informe --parceiro e --compras (ou --listar, ou --repasse).")
        resumo(campos, linhas, a)


if __name__ == "__main__":
    main()
