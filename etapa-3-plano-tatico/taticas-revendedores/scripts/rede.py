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
import io
import itertools
import statistics

VAZIOS = {"", "-", "--", "—", "n/a"}


def detectar_separador(texto):
    melhor_sep, melhor_placar = ",", (0, 0)
    for sep in ("\t", ";", ","):
        leitor = csv.reader(io.StringIO(texto, newline=""), delimiter=sep)
        amostra = list(itertools.islice(leitor, 25))
        if not amostra:
            continue
        cols_cab = len(amostra[0])
        if cols_cab <= 1:
            continue
        iguais = sum(
            1 for r in amostra[1:]
            if any(c.strip() for c in r) and len(r) == cols_cab
        )
        placar = (iguais, cols_cab)
        if placar > melhor_placar:
            melhor_placar, melhor_sep = placar, sep
    return melhor_sep


def ler(caminho):
    texto = None
    for codificacao in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            with open(caminho, newline="", encoding=codificacao) as arquivo:
                texto = arquivo.read()
            break
        except UnicodeDecodeError:
            continue
    if not texto or not texto.strip():
        raise SystemExit("Arquivo vazio.")
    separador = detectar_separador(texto)
    leitor = csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador)
    return leitor.fieldnames or [], list(leitor)


def numero(valor, opcional=False):
    """Aceita 1.234,56 / 1234,56 / 1,234.56 / 1234.56 / 0,500 / R$ 1.234 / vazio."""
    texto = str(valor or "").replace("R$", "").replace(" ", "").replace("\xa0", "").strip()
    if texto.lower() in VAZIOS:
        return None if opcional else 0.0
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
        d = dados.setdefault(nome, {"compras": 0.0, "vendas": 0.0, "tem_vendas": False, "grupo": ""})
        d["compras"] += numero(l.get(cc))
        if cv:
            v = numero(l.get(cv), opcional=True)
            if v is not None:
                d["vendas"] += v
                d["tem_vendas"] = True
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
    parte = pct(sum(d["compras"] for _, d in ordem[:topo]) / total)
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
        com_venda = {n: d for n, d in dados.items() if d["tem_vendas"]}
        sem_venda = len(dados) - len(com_venda)
        if not com_venda:
            print("Sem vendas ao cliente final informadas.")
        else:
            tc = sum(d["compras"] for d in com_venda.values())
            tv = sum(d["vendas"] for d in com_venda.values())
            if tv > 0:
                razao = f"{tc / tv:.2f}".replace(".", ",")
                print(
                    f"Vendas ao cliente final somadas ({len(com_venda)} de {len(dados)} parceiros): "
                    f"{reais(tv)} (compras ÷ vendas nesse grupo = {razao})"
                )
            else:
                print(f"Vendas ao cliente final zeradas nos {len(com_venda)} parceiro(s) com dado informado.")
            if sem_venda:
                print(f"Aviso: {sem_venda} parceiro(s) sem dado de vendas ficaram fora da razão e do alerta.")
            alerta = [(n, d) for n, d in com_venda.items() if d["compras"] > 0 and d["compras"] > 1.2 * d["vendas"]]
            if alerta:
                print("Compraram mais de 20% acima do que venderam (estoque parado ou compra adiantada):")
                for n, d in sorted(alerta, key=lambda kv: kv[1]["compras"] - kv[1]["vendas"], reverse=True)[:10]:
                    print(f"  {n}: comprou {reais(d['compras'])}, vendeu {reais(d['vendas'])}")
        print("Compras e vendas precisam ser do mesmo período e na mesma base de preço (ambas a preço de compra, por exemplo).")


def repasse(campos, linhas, a):
    cn = coluna(campos, a.preco_normal)
    cp = coluna(campos, a.preco_promo)
    cd = coluna(campos, a.desconto)
    taxas, sem_desc, sem_preco = [], 0, 0
    for l in linhas:
        desc = numero(l.get(cd), opcional=True)
        if desc is None or desc <= 0:
            sem_desc += 1
            continue
        pn = numero(l.get(cn), opcional=True)
        pp = numero(l.get(cp), opcional=True)
        if pn is None or pp is None:
            sem_preco += 1
            continue
        taxas.append((pn - pp) / desc)
    if not taxas:
        raise SystemExit("Nenhuma linha válida com preços e desconto maior que zero.")
    notas = []
    if sem_desc:
        notas.append(f"{sem_desc} sem desconto")
    if sem_preco:
        notas.append(f"{sem_preco} sem preço")
    extra = f" (ignoradas: {', '.join(notas)})" if notas else ""
    print(f"Linhas lidas: {len(taxas)}{extra}")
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
