#!/usr/bin/env python3
"""Viabilidade de um plano de marketing, mês a mês: dá lucro? tem caixa? quando volta?

Serve para um CSV exportado de qualquer planilha: uma linha por mês. Só biblioteca padrão.

  python3 viabilidade.py plano.csv --listar
  python3 viabilidade.py plano.csv --receita "Receita extra" --gasto "Gasto do plano" \
      --impostos 15 --custo-variavel 40 [--prazo 1] [--taxa 1] [--cenarios -30,0,30]

  --cenarios aceita números negativos logo depois do nome (-30,0,30) ou com = (--cenarios=-30,0,30).

Colunas:
  --receita  venda extra prevista no mês, com impostos, que não aconteceria sem o plano
  --gasto    o que o plano desembolsa no mês (mídia, agência, produção, brindes, equipe extra)
  --mes      opcional; rótulo do mês (senão, 1, 2, 3...)
Percentuais sobre a receita: --impostos (sobre vendas, pelo contador) e --custo-variavel
(custo do produto ou serviço, comissões, fretes e taxas de pagamento).
--prazo: em quantos meses a venda vira dinheiro (0 = no mesmo mês).
--taxa: custo do capital da empresa, ou rendimento de uma aplicação segura, em % ao mês.

Simplificações: impostos e custos variáveis saem no mês da venda; o gasto, no mês informado;
imposto sobre o lucro fica fora. Só conta os meses do arquivo: efeito que continue depois
não entra, e isso muda a taxa de retorno.
"""
import argparse
import csv
import sys
import io
import itertools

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


def numero(valor):
    """Aceita 1.234,56 / 1234,56 / 1,234.56 / 1234.56 / 0,500 / R$ 1.234 / vazio."""
    texto = str(valor or "").replace("R$", "").replace(" ", "").replace("\xa0", "").strip()
    if texto.lower() in VAZIOS:
        return 0.0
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


def primeiro_mes(acumulado):
    """Primeiro mês a partir do qual o acumulado fica >= 0 e não volta a ficar negativo."""
    for i in range(len(acumulado)):
        if all(v >= 0 for v in acumulado[i:]):
            return i
    return None


def tir(fluxo):
    """Devolve (taxa_mensal, trocas_de_sinal). Com mais de uma troca de sinal, não calcula TIR."""
    nao_zeros = [v for v in fluxo if v != 0]
    trocas = sum(1 for a, b in zip(nao_zeros, nao_zeros[1:]) if (a < 0) != (b < 0))
    if trocas != 1:
        return None, trocas

    def vp(taxa):
        return sum(v / (1 + taxa) ** (k + 1) for k, v in enumerate(fluxo))

    baixo, alto = -0.99, 10.0
    if vp(baixo) * vp(alto) > 0:
        return None, trocas
    for _ in range(300):
        meio = (baixo + alto) / 2
        if vp(baixo) * vp(meio) <= 0:
            alto = meio
        else:
            baixo = meio
    return (baixo + alto) / 2, trocas


def calcular(receitas, gastos, impostos, custo_variavel, prazo, taxa):
    n = len(receitas)
    margem_pct = 1 - impostos - custo_variavel
    resultado = [r * margem_pct - g for r, g in zip(receitas, gastos)]
    entradas = [0.0] * n
    for i, r in enumerate(receitas):
        if i + prazo < n:
            entradas[i + prazo] += r
    caixa = [e - r * (impostos + custo_variavel) - g for e, r, g in zip(entradas, receitas, gastos)]
    a_receber = sum(r for i, r in enumerate(receitas) if i + prazo >= n)
    acum_res, acum_cx, acum_desc, s1, s2, s3 = [], [], [], 0.0, 0.0, 0.0
    for k in range(n):
        s1 += resultado[k]
        s2 += caixa[k]
        s3 += resultado[k] / (1 + taxa) ** (k + 1)
        acum_res.append(s1)
        acum_cx.append(s2)
        acum_desc.append(s3)
    pior = min(range(n), key=lambda k: acum_cx[k])
    taxa_tir, trocas = tir(resultado)
    return {
        "margem_pct": margem_pct, "resultado": resultado, "caixa": caixa,
        "acum_res": acum_res, "acum_cx": acum_cx, "pior": pior, "a_receber": a_receber,
        "volta": primeiro_mes(acum_res), "volta_desc": primeiro_mes(acum_desc),
        "vpl": s3, "tir": taxa_tir, "trocas": trocas,
        "equilibrio": (sum(gastos) / margem_pct) if margem_pct > 0 else None,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("arquivo")
    p.add_argument("--listar", action="store_true", help="mostra as colunas e sai")
    p.add_argument("--mes")
    p.add_argument("--receita")
    p.add_argument("--gasto")
    p.add_argument("--impostos", type=float, help="%% sobre a receita")
    p.add_argument("--custo-variavel", type=float, help="%% sobre a receita")
    p.add_argument("--prazo", type=int, default=0, help="meses até receber (padrão 0)")
    p.add_argument("--taxa", type=float, default=0.0, help="%% ao mês (padrão 0)")
    p.add_argument("--cenarios", default="-30,0,30", help="variação da receita em %%, separada por vírgula")
    argv = sys.argv[1:]
    for i in range(len(argv) - 1):
        if argv[i] == "--cenarios" and argv[i + 1].startswith("-"):
            argv[i:i + 2] = ["--cenarios=" + argv[i + 1]]
            break
    a = p.parse_args(argv)

    colunas, linhas = ler(a.arquivo)
    if a.listar:
        print("Colunas:", ", ".join(colunas))
        print("Linhas (meses):", len(linhas))
        return
    faltam = [n for n, v in (("--receita", a.receita), ("--gasto", a.gasto),
                             ("--impostos", a.impostos), ("--custo-variavel", a.custo_variavel)) if v is None]
    if faltam:
        raise SystemExit("Faltam: " + ", ".join(faltam) + ". Use --listar para ver as colunas.")
    for nome in (a.receita, a.gasto, a.mes):
        if nome and nome not in colunas:
            raise SystemExit(f"Coluna não encontrada: {nome!r}. Colunas: {', '.join(colunas)}")
    if not linhas:
        raise SystemExit("Nenhum mês no arquivo.")
    if a.prazo < 0:
        raise SystemExit("--prazo não pode ser negativo.")
    if a.impostos < 0 or a.custo_variavel < 0:
        raise SystemExit("--impostos e --custo-variavel não podem ser negativos.")
    if a.taxa <= -100:
        raise SystemExit("--taxa precisa ser maior que -100%.")

    meses = [(l.get(a.mes) or str(i + 1)).strip() if a.mes else str(i + 1) for i, l in enumerate(linhas)]
    receitas = [numero(l.get(a.receita)) for l in linhas]
    gastos = [numero(l.get(a.gasto)) for l in linhas]
    impostos, cv, taxa = a.impostos / 100, a.custo_variavel / 100, a.taxa / 100
    base = calcular(receitas, gastos, impostos, cv, a.prazo, taxa)

    print(f"Meses: {len(meses)} | receita extra: {reais(sum(receitas))} | gasto do plano: {reais(sum(gastos))}")
    print(f"Margem de contribuição: {base['margem_pct'] * 100:.1f}% da receita "
          f"(impostos {a.impostos:g}% e custo variável {a.custo_variavel:g}%)")
    if base["margem_pct"] <= 0:
        print("ATENÇÃO: margem zero ou negativa. Cada venda extra aumenta o prejuízo.")
    print()
    print(f"{'Mês':<10}{'Resultado':>16}{'Acumulado':>16}{'Caixa':>16}{'Caixa acum.':>16}")
    for k, m in enumerate(meses):
        print(f"{m[:9]:<10}{reais(base['resultado'][k]):>16}{reais(base['acum_res'][k]):>16}"
              f"{reais(base['caixa'][k]):>16}{reais(base['acum_cx'][k]):>16}")
    print()

    total = base["acum_res"][-1]
    print("1. Dá lucro?", "Sim" if total > 0 else "Não", f"— resultado extra no período: {reais(total)}.")
    pior = base["pior"]
    if base["acum_cx"][pior] < 0:
        print(f"2. Tem caixa? Precisa cobrir até {reais(-base['acum_cx'][pior])}, no mês {meses[pior]}. "
              "Compare com o caixa disponível sem empréstimo caro.")
    else:
        print("2. Tem caixa? O caixa acumulado do plano não fica negativo.")
    if base["a_receber"]:
        print(f"   Ainda a receber depois do último mês: {reais(base['a_receber'])}.")
    print("3. Mexe no patrimônio? Só vale calcular se o gasto for grande perto do patrimônio: leve ao contador.")
    print()
    if base["equilibrio"] is not None:
        print(f"Equilíbrio: são precisos {reais(base['equilibrio'])} de receita extra no período para pagar o gasto.")
    volta = base["volta"]
    print("Volta do dinheiro (simples):", f"mês {meses[volta]}" if volta is not None else "não volta no período")
    if a.taxa:
        vd = base["volta_desc"]
        print(f"Volta descontada a {a.taxa:g}% ao mês:", f"mês {meses[vd]}" if vd is not None else "não volta no período")
        print(f"Valor presente do resultado a {a.taxa:g}% ao mês: {reais(base['vpl'])}"
              + (" (ganha da taxa)" if base["vpl"] > 0 else " (perde para a taxa)"))
    if base["trocas"] > 1:
        print(f"Taxa de retorno: não exibida (o resultado troca de sinal {base['trocas']} vezes; use o valor presente para decidir).")
    elif base["tir"] is not None:
        print(f"Taxa de retorno mensal, só com estes meses: {base['tir'] * 100:.2f}%"
              + (f" (taxa de referência: {a.taxa:g}%)" if a.taxa else ""))
    print("   Taxa de retorno não é 1 dividido pelo prazo de volta, e muda com quanto tempo o efeito dura.")

    cenarios = [c.strip() for c in a.cenarios.split(",") if c.strip()]
    if cenarios:
        print()
        print(f"{'Receita':<12}{'Resultado':>16}{'Pior caixa':>16}{'Volta':>10}")
        for c in cenarios:
            try:
                var = float(c)
            except ValueError:
                raise SystemExit(f"Cenário inválido em --cenarios: {c!r}. Use números separados por vírgula (ex.: -30,0,30).")
            fator = 1 + var / 100
            r = calcular([v * fator for v in receitas], gastos, impostos, cv, a.prazo, taxa)
            nome = "base" if var == 0 else f"{var:+g}%"
            volta_c = meses[r["volta"]] if r["volta"] is not None else "não volta"
            print(f"{nome:<12}{reais(r['acum_res'][-1]):>16}{reais(min(r['acum_cx'] + [0.0])):>16}{volta_c:>10}")
    print()
    print("Simplificações: impostos e custos variáveis saem no mês da venda; o gasto sai no mês informado; imposto sobre o lucro fica fora.")
    print("Números estimados. Impostos e custos devem vir do contador e do financeiro do cliente.")


if __name__ == "__main__":
    main()
