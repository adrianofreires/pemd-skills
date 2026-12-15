#!/usr/bin/env python3
"""CAC, custo por venda e ROAS a partir de exportacoes de anuncios e do CRM ou planilha.

Uso:
    python3 cac_roas.py --listar arquivo.csv [--linha-cabecalho N] [--aba NOME]
    python3 cac_roas.py config.json

Aceita CSV de qualquer origem (virgula, ponto e virgula ou tabulacao) e XLSX
quando o pacote openpyxl estiver instalado. As colunas sao indicadas no arquivo
de configuracao; veja modelos/config-exemplo.json. Caminhos relativos valem a
partir da pasta do arquivo de configuracao.
"""
import argparse
import csv
import datetime as dt
import io
import itertools
import json
import os
import re
import sys
import unicodedata

VAZIOS = {"", "-", "--", "—", "n/a"}
NOVO_PADRAO = ["sim", "s", "1", "true", "novo", "yes"]


class Erro(Exception):
    pass


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(texto.lower().split())


# ---------------------------------------------------------------- leitura

def detectar_separador(texto, linha_cabecalho=1):
    """Escolhe o separador que divide o cabecalho e mantem a mesma largura nas linhas seguintes."""
    melhor_sep, melhor_placar = ",", (0, 0)
    inicio = max(0, linha_cabecalho - 1)
    for sep in ("\t", ";", ","):
        leitor = csv.reader(io.StringIO(texto, newline=""), delimiter=sep)
        amostra = list(itertools.islice(leitor, inicio, inicio + 25))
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


def ler_linhas(caminho, linha_cabecalho=1, aba=None, avisos=None):
    """Devolve a lista de linhas (listas de celulas) do arquivo."""
    if not os.path.isfile(caminho):
        raise Erro("Arquivo não encontrado: %s" % caminho)
    if caminho.lower().endswith((".xlsx", ".xlsm")):
        try:
            import openpyxl
        except ImportError:
            raise Erro("Sem suporte a Excel aqui. Salve a planilha como CSV: %s" % caminho)
        livro = openpyxl.load_workbook(caminho, read_only=True, data_only=True)
        try:
            if aba:
                if aba not in livro.sheetnames:
                    raise Erro("Aba '%s' não existe em %s. Abas: %s"
                               % (aba, os.path.basename(caminho), ", ".join(livro.sheetnames)))
                planilha = livro[aba]
            else:
                planilha = livro.worksheets[0]
                if len(livro.sheetnames) > 1 and avisos is not None:
                    avisos.append(
                        "%s: o Excel tem %d abas (%s); li a primeira ('%s'). "
                        "Para outra, informe \"aba\" na configuração."
                        % (os.path.basename(caminho), len(livro.sheetnames),
                           ", ".join(livro.sheetnames), planilha.title)
                    )
            return [list(l) for l in planilha.iter_rows(values_only=True)]
        finally:
            livro.close()
    with open(caminho, "rb") as f:
        bruto = f.read()
    if bruto[:2] in (b"\xff\xfe", b"\xfe\xff"):
        texto = bruto.decode("utf-16")
    else:
        try:
            texto = bruto.decode("utf-8-sig")
        except UnicodeDecodeError:
            texto = bruto.decode("cp1252")
    separador = detectar_separador(texto, linha_cabecalho)
    return list(csv.reader(io.StringIO(texto, newline=""), delimiter=separador))


def ler_tabela(caminho, linha_cabecalho=1, aba=None, avisos=None):
    linhas = ler_linhas(caminho, linha_cabecalho=linha_cabecalho, aba=aba, avisos=avisos)
    if len(linhas) < linha_cabecalho or not linhas[linha_cabecalho - 1]:
        raise Erro("Arquivo sem cabeçalho: %s" % caminho)
    cabecalho = [str(c or "").strip() for c in linhas[linha_cabecalho - 1]]
    dados = []
    for linha in linhas[linha_cabecalho:]:
        if not any(str(c if c is not None else "").strip() for c in linha):
            continue
        linha = list(linha) + [None] * (len(cabecalho) - len(linha))
        dados.append(dict(zip(cabecalho, linha)))
    return cabecalho, dados


def exigir_colunas(cabecalho, spec, chaves, arquivo):
    for chave in chaves:
        nome = spec.get(chave)
        if nome and nome not in cabecalho:
            raise Erro("Coluna '%s' (%s) não existe em %s. Colunas: %s"
                       % (nome, chave, arquivo, ", ".join(cabecalho)))


# ---------------------------------------------------------------- numeros e datas

def limpar_numero(valor):
    texto = str(valor if valor is not None else "").strip()
    texto = re.sub(r"(?i)r\$|brl|us\$|usd|%|\s|\xa0", "", texto)
    return "" if texto.lower() in VAZIOS else texto


def detectar_decimal(valores, nome):
    """Descobre se a coluna usa virgula ou ponto decimal. Recusa adivinhar."""
    votos, ambiguos = set(), []
    for v in valores:
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            continue
        t = limpar_numero(v)
        virgulas, pontos = t.count(","), t.count(".")
        if virgulas and pontos:
            votos.add("," if t.rfind(",") > t.rfind(".") else ".")
        elif virgulas or pontos:
            sep = "," if virgulas else "."
            if (virgulas or pontos) > 1:
                votos.add("." if sep == "," else ",")
                continue
            antes, depois = t.split(sep)
            antes = antes.lstrip("-")
            if len(depois) != 3 or antes in ("", "0") or len(antes) > 3:
                votos.add(sep)
            else:
                ambiguos.append(t)
    if len(votos) > 1:
        raise Erro("A coluna '%s' mistura vírgula e ponto decimal. Corrija o arquivo." % nome)
    if votos:
        return votos.pop()
    if ambiguos:
        raise Erro("Não dá para saber se '%s' na coluna '%s' é milhar ou decimal. "
                   "Informe \"decimal\": \",\" ou \".\" na configuração." % (ambiguos[0], nome))
    return "."


def para_numero(valor, decimal):
    if isinstance(valor, (int, float)) and not isinstance(valor, bool):
        return float(valor)
    t = limpar_numero(valor)
    if not t:
        return None
    milhar = "." if decimal == "," else ","
    t = t.replace(milhar, "").replace(decimal, ".")
    return float(t)


def coluna_numerica(linhas, nome, spec, arquivo, avisos):
    """Converte a coluna inteira; celulas ilegiveis viram None e geram aviso."""
    valores = [l.get(nome) for l in linhas]
    decimal = spec.get("decimal") or detectar_decimal(valores, nome)
    saida, ruins = [], 0
    for v in valores:
        try:
            saida.append(para_numero(v, decimal))
        except ValueError:
            saida.append(None)
            ruins += 1
    if ruins:
        avisos.append("%s: %d valor(es) ilegível(is) na coluna '%s', fora das somas." % (arquivo, ruins, nome))
    return saida


def para_data(valor, formato=None):
    if isinstance(valor, dt.datetime):
        return valor.date()
    if isinstance(valor, dt.date):
        return valor
    t = str(valor or "").strip()
    if not t:
        return None
    t = re.split(r"[ T]", t)[0]
    for f in ([formato] if formato else ["%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y", "%d-%m-%Y"]):
        try:
            return dt.datetime.strptime(t, f).date()
        except ValueError:
            pass
    return None


def filtrar_periodo(linhas, spec, periodo, arquivo, avisos):
    coluna = spec.get("data")
    if not periodo:
        return linhas
    if not coluna:
        avisos.append("%s: sem coluna de data; assumi que a exportação cobre exatamente o período." % arquivo)
        return linhas
    de, ate = para_data(periodo.get("de")), para_data(periodo.get("ate"))
    if not de or not ate or de > ate:
        raise Erro("Período inválido. Use {\"de\": \"AAAA-MM-DD\", \"ate\": \"AAAA-MM-DD\"}.")
    dentro, sem_data = [], 0
    for l in linhas:
        d = para_data(l.get(coluna), spec.get("formato_data"))
        if d is None:
            sem_data += 1
            continue
        if de <= d <= ate:
            dentro.append(l)
    if sem_data:
        avisos.append("%s: %d linha(s) sem data legível, fora da conta." % (arquivo, sem_data))
    if linhas and not dentro:
        avisos.append("%s: nenhuma linha dentro do período. Confira a coluna e o formato da data." % arquivo)
    return dentro


# ---------------------------------------------------------------- calculo

def novo_grupo():
    return {"gasto": 0.0, "custo": 0.0, "conv": None, "valor_conv": None,
            "leads": 0, "vendas": 0, "receita": 0.0, "novos": 0}


def somar(atual, valor):
    if valor is None:
        return atual
    return (atual or 0.0) + valor


def processar_midia(especificacoes, base, periodo, acrescimos, grupos, avisos):
    if isinstance(especificacoes, dict):
        especificacoes = [especificacoes]
    acrescimos = {normalizar(k): float(v) for k, v in acrescimos.items()}
    usados = set()
    for spec in especificacoes:
        arquivo = spec["arquivo"]
        cab, linhas = ler_tabela(
            os.path.join(base, arquivo),
            int(spec.get("linha_cabecalho", 1)),
            aba=spec.get("aba"),
            avisos=avisos,
        )
        if not spec.get("gasto"):
            raise Erro("Indique a coluna de gasto de %s." % arquivo)
        if not (spec.get("plataforma") or spec.get("plataforma_fixa")):
            raise Erro("Indique 'plataforma' (coluna) ou 'plataforma_fixa' (nome) para %s." % arquivo)
        exigir_colunas(cab, spec, ["gasto", "plataforma", "data", "campanha", "conversoes", "valor_conversoes"], arquivo)

        # Linhas de total do proprio relatorio dobrariam o gasto.
        uteis, totais = [], 0
        for l in linhas:
            primeira = normalizar(l.get(cab[0]))
            campanha = l.get(spec["campanha"]) if spec.get("campanha") else None
            if primeira.startswith("total") or normalizar(campanha).startswith("total") \
                    or (spec.get("campanha") and not normalizar(campanha)):
                totais += 1
                continue
            uteis.append(l)
        if totais:
            avisos.append("%s: ignorei %d linha(s) de total ou sem campanha." % (arquivo, totais))
        uteis = filtrar_periodo(uteis, spec, periodo, arquivo, avisos)

        gastos = coluna_numerica(uteis, spec["gasto"], spec, arquivo, avisos)
        convs = coluna_numerica(uteis, spec["conversoes"], spec, arquivo, avisos) if spec.get("conversoes") else None
        valores = coluna_numerica(uteis, spec["valor_conversoes"], spec, arquivo, avisos) if spec.get("valor_conversoes") else None
        for i, l in enumerate(uteis):
            nome = str(spec.get("plataforma_fixa") or l.get(spec.get("plataforma")) or "").strip()
            if not nome:
                nome = "(sem plataforma)"
            chave = next((k for k in grupos if normalizar(k) == normalizar(nome)), nome)
            g = grupos.setdefault(chave, novo_grupo())
            gasto = gastos[i] or 0.0
            extra = acrescimos.get(normalizar(chave), 0.0)
            if extra:
                usados.add(normalizar(chave))
            g["gasto"] += gasto
            g["custo"] += gasto * (1 + extra / 100.0)
            g["conv"] = somar(g["conv"], convs[i] if convs else None)
            g["valor_conv"] = somar(g["valor_conv"], valores[i] if valores else None)
    for nome in set(acrescimos) - usados:
        if acrescimos[nome]:
            avisos.append("Acréscimo informado para '%s', mas não há gasto dessa plataforma." % nome)


def processar_vendas(spec, base, periodo, config, grupos, avisos):
    arquivo = spec["arquivo"]
    cab, linhas = ler_tabela(
        os.path.join(base, arquivo),
        int(spec.get("linha_cabecalho", 1)),
        aba=spec.get("aba"),
        avisos=avisos,
    )
    if not spec.get("origem"):
        raise Erro("Indique a coluna de origem em 'vendas'.")
    exigir_colunas(cab, spec, ["origem", "data", "valor", "id", "status", "novo_cliente"], arquivo)
    status_venda = [normalizar(s) for s in config.get("status_venda", [])]
    if spec.get("status") and not status_venda:
        raise Erro("Informe 'status_venda': quais status contam como venda. Valores na coluna: %s"
                   % ", ".join(sorted({str(l.get(spec["status"]) or "") for l in linhas})[:30]))
    linhas = filtrar_periodo(linhas, spec, periodo, arquivo, avisos)
    if spec.get("id"):
        # Quando o mesmo ID aparece mais de uma vez, vale a linha que e venda.
        def eh_venda(l):
            return not spec.get("status") or normalizar(l.get(spec["status"])) in status_venda
        escolhidas, sem_id, repetidas = {}, [], 0
        for l in linhas:
            ident = str(l.get(spec["id"]) or "").strip()
            if not ident:
                sem_id.append(l)
            elif ident not in escolhidas:
                escolhidas[ident] = l
            else:
                repetidas += 1
                if eh_venda(l) and not eh_venda(escolhidas[ident]):
                    escolhidas[ident] = l
        linhas = list(escolhidas.values()) + sem_id
        if repetidas:
            avisos.append("%s: %d linha(s) com ID repetido foram contadas uma vez. "
                          "Confira se não são itens do mesmo pedido com valores a somar." % (arquivo, repetidas))

    mapa = {}
    for plataforma, nomes in config.get("origens", {}).items():
        for nome in nomes:
            mapa[normalizar(nome)] = plataforma
    valores = coluna_numerica(linhas, spec["valor"], spec, arquivo, avisos) if spec.get("valor") else None
    novos_validos = [normalizar(v) for v in config.get("valores_novo", NOVO_PADRAO)]

    fora, vendas_sem_valor = {}, 0
    for i, l in enumerate(linhas):
        origem = str(l.get(spec["origem"]) or "").strip()
        plataforma = mapa.get(normalizar(origem))
        venda = not spec.get("status") or normalizar(l.get(spec["status"])) in status_venda
        valor = valores[i] if valores else None
        if plataforma is None:
            f = fora.setdefault(origem or "(sem origem)", {"linhas": 0, "vendas": 0, "receita": 0.0})
            f["linhas"] += 1
            if venda:
                f["vendas"] += 1
                f["receita"] += valor or 0.0
            continue
        chave = next((k for k in grupos if normalizar(k) == normalizar(plataforma)), plataforma)
        g = grupos.setdefault(chave, novo_grupo())
        g["leads"] += 1
        if venda:
            g["vendas"] += 1
            if valor is None:
                vendas_sem_valor += 1
            g["receita"] += valor or 0.0
            if spec.get("novo_cliente") and normalizar(l.get(spec["novo_cliente"])) in novos_validos:
                g["novos"] += 1
    if vendas_sem_valor and spec.get("valor"):
        avisos.append("%s: %d venda(s) de anúncios sem valor; a receita está incompleta." % (arquivo, vendas_sem_valor))
    return fora


def dividir(a, b):
    if a is None or not b:
        return None
    return a / b


def fmt(valor, casas=2, moeda=False):
    if valor is None:
        return "—"
    texto = "{:,.{c}f}".format(valor, c=casas).replace(",", "@").replace(".", ",").replace("@", ".")
    return "R$ " + texto if moeda else texto


def relatorio(config, grupos, fora, avisos):
    spec = config["vendas"]
    tem_status = bool(spec.get("status"))
    tem_valor = bool(spec.get("valor"))
    tem_novo = bool(spec.get("novo_cliente"))
    extras = float(config.get("custos_extras", 0) or 0)
    margem = config.get("margem")
    if margem is not None:
        margem = float(margem)
        if not 0 < margem <= 100:
            raise Erro("'margem' é a margem de contribuição em porcentagem, entre 0 e 100.")

    total = novo_grupo()
    for g in grupos.values():
        for k in ("gasto", "custo", "leads", "vendas", "receita", "novos"):
            total[k] += g[k]
        total["conv"] = somar(total["conv"], g["conv"])
        total["valor_conv"] = somar(total["valor_conv"], g["valor_conv"])
    total["custo"] += extras

    nomes = sorted(grupos)
    colunas = [grupos[n] for n in nomes] + [total]
    periodo = config.get("periodo")

    def linha(rotulo, funcao):
        return "| %s | %s |" % (rotulo, " | ".join(funcao(g) for g in colunas))

    saida = ["# CAC e ROAS", ""]
    if periodo:
        saida += ["Período: %s a %s" % (periodo["de"], periodo["ate"]), ""]
    saida += ["| Medida | %s |" % " | ".join(nomes + ["Total"]),
              "| --- |" + " ---: |" * len(colunas),
              linha("Gasto no painel", lambda g: fmt(g["gasto"], moeda=True)),
              linha("Custo considerado", lambda g: fmt(g["custo"], moeda=True)),
              linha("Leads (CRM)", lambda g: fmt(g["leads"], 0) if tem_status else "—"),
              linha("Vendas (CRM)", lambda g: fmt(g["vendas"], 0)),
              linha("Receita (CRM)", lambda g: fmt(g["receita"], moeda=True) if tem_valor else "—"),
              linha("Novos clientes", lambda g: fmt(g["novos"], 0) if tem_novo else "—"),
              linha("Custo por lead", lambda g: fmt(dividir(g["custo"], g["leads"]), moeda=True) if tem_status else "—"),
              linha("Custo por venda", lambda g: fmt(dividir(g["custo"], g["vendas"]), moeda=True)),
              linha("CAC de mídia paga", lambda g: fmt(dividir(g["custo"], g["novos"]), moeda=True) if tem_novo else "—"),
              linha("ROAS pelo CRM", lambda g: fmt(dividir(g["receita"], g["custo"])) if tem_valor else "—"),
              linha("Conversões no painel", lambda g: fmt(g["conv"], 0)),
              linha("ROAS do painel", lambda g: fmt(dividir(g["valor_conv"], g["gasto"])))]
    if margem is not None and tem_valor:
        saida.append(linha("Margem menos custo", lambda g: fmt(g["receita"] * margem / 100 - g["custo"], moeda=True)))
        saida += ["", "ROAS de empate: %s (margem de contribuição de %s%%)." % (fmt(100 / margem), fmt(margem, 1))]

    saida += ["", "## Como ler", "",
              "- Custo considerado: gasto do painel mais os acréscimos informados. Só o Total inclui os custos extras (%s)." % fmt(extras, moeda=True),
              "- Impostos cobrados por fora (como PIS/Cofins e ISS na Meta) podem incidir 'por dentro' na nota fiscal (ex.: 12,15% por dentro equivale a cerca de 13,83% sobre o gasto do painel). Confira o total da nota fiscal.",
              "- Vendas e receita são as que o CRM ou a planilha marcam com origem de anúncio. Isso não prova que o anúncio causou a venda.",
              "- CAC de mídia paga considera só os custos acima, não a equipe de vendas e outros custos de aquisição.",
              "- ROAS do painel usa o gasto do painel; ROAS pelo CRM usa o custo considerado."]
    if not tem_novo:
        saida.append("- CAC não calculado: falta uma coluna que diga se o cliente é novo. Use o custo por venda sem chamá-lo de CAC.")

    if fora:
        saida += ["", "## Origens que ficaram fora (não ligadas a nenhum anúncio)", "",
                  "| Origem | Linhas | Vendas | Receita |", "| --- | ---: | ---: | ---: |"]
        for origem, f in sorted(fora.items(), key=lambda x: -x[1]["linhas"])[:25]:
            saida.append("| %s | %d | %d | %s |" % (origem.replace("|", "/"), f["linhas"], f["vendas"],
                                                    fmt(f["receita"], moeda=True) if tem_valor else "—"))
        if len(fora) > 25:
            saida.append("\nHá mais %d origens não listadas." % (len(fora) - 25))

    for nome in nomes:
        g = grupos[nome]
        if g["gasto"] and not g["leads"]:
            avisos.append("%s: há gasto, mas nenhuma linha do CRM com origem ligada a ela. Confira 'origens'." % nome)
        if g["leads"] and not g["gasto"]:
            avisos.append("%s: há linhas no CRM, mas nenhum gasto. Confira o nome da plataforma." % nome)
        if g["conv"] is not None and g["conv"] > g["vendas"]:
            avisos.append("%s: o painel informa %s conversões e o CRM %d venda(s). Confira o que o painel conta como conversão."
                          % (nome, fmt(g["conv"], 0), g["vendas"]))
    if avisos:
        saida += ["", "## Avisos", ""] + ["- " + a for a in avisos]
    return "\n".join(saida)


def calcular(caminho_config):
    with open(caminho_config, encoding="utf-8-sig") as f:
        config = json.load(f)
    for chave in ("midia", "vendas"):
        if chave not in config:
            raise Erro("Falta '%s' na configuração." % chave)
    base = os.path.dirname(os.path.abspath(caminho_config))
    periodo = config.get("periodo")
    avisos, grupos = [], {}
    processar_midia(config["midia"], base, periodo, config.get("acrescimo_percentual", {}), grupos, avisos)
    fora = processar_vendas(config["vendas"], base, periodo, config, grupos, avisos)
    return relatorio(config, grupos, fora, avisos)


def main():
    p = argparse.ArgumentParser(description="CAC e ROAS a partir de anuncios e CRM ou planilha.")
    p.add_argument("config", nargs="?", help="arquivo de configuracao .json")
    p.add_argument("--listar", metavar="ARQUIVO", help="mostra as colunas de um arquivo")
    p.add_argument("--linha-cabecalho", type=int, default=1)
    p.add_argument("--aba", help="nome da aba, quando o arquivo for Excel")
    args = p.parse_args()
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    try:
        if args.listar:
            avisos = []
            cab, linhas = ler_tabela(args.listar, args.linha_cabecalho, aba=args.aba, avisos=avisos)
            print("Colunas: " + " | ".join(cab))
            print("Linhas de dados: %d" % len(linhas))
            for a in avisos:
                print("Aviso: " + a)
        elif args.config:
            print(calcular(args.config))
        else:
            p.error("informe o arquivo de configuracao ou --listar")
    except (Erro, json.JSONDecodeError) as e:
        print("ERRO: %s" % e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
