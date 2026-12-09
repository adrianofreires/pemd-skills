#!/usr/bin/env python3
"""Mede quanto tempo se leva para fazer o primeiro contato com um lead.

Serve para a exportação CSV de qualquer CRM ou planilha. Só biblioteca padrão.

  python3 tempo_resposta.py leads.csv --listar
  python3 tempo_resposta.py leads.csv --entrada "Criado em" --contato "Primeiro contato" \
      [--ganho "Status" --valores-ganho "Cliente,Ganho"]

Datas com hora: 2026-12-08 14:30 ou 08/12/2026 14:30 (segundos opcionais).
O tempo é corrido (conta noites e fins de semana).
"""
import argparse
import csv
import statistics
from datetime import datetime

FORMATOS = ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M",
            "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M")
FAIXAS = ("até 1 hora", "de 1 a 24 horas", "mais de 24 horas", "sem contato")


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


def data(valor):
    valor = (valor or "").strip()
    for formato in FORMATOS:
        try:
            return datetime.strptime(valor, formato)
        except ValueError:
            pass
    return None


def br(x):
    return f"{x:.1f}".replace(".", ",")


def main():
    parser = argparse.ArgumentParser(description="Tempo até o primeiro contato")
    parser.add_argument("arquivo")
    parser.add_argument("--listar", action="store_true")
    parser.add_argument("--entrada")
    parser.add_argument("--contato")
    parser.add_argument("--ganho")
    parser.add_argument("--valores-ganho")
    args = parser.parse_args()

    colunas, linhas = ler(args.arquivo)
    if args.listar:
        print("Colunas:", " | ".join(colunas))
        print("Linhas:", len(linhas))
        return
    if not args.entrada or not args.contato:
        raise SystemExit("Informe --entrada e --contato (veja os nomes com --listar).")
    if args.ganho and not args.valores_ganho:
        raise SystemExit("Com --ganho, informe --valores-ganho (os valores que significam venda).")
    for nome in (args.entrada, args.contato, args.ganho):
        if nome and nome not in colunas:
            raise SystemExit(f"Coluna não encontrada: {nome}")

    ganhos = {v.strip().lower() for v in (args.valores_ganho or "").split(",") if v.strip()}
    contagem = {faixa: [0, 0] for faixa in FAIXAS}
    horas, sem_entrada, invalidas = [], 0, 0
    for linha in linhas:
        entrada = data(linha[args.entrada])
        if entrada is None:
            sem_entrada += 1
            continue
        bruto = (linha[args.contato] or "").strip()
        if not bruto:
            faixa = "sem contato"
        else:
            contato = data(bruto)
            if contato is None or contato < entrada:
                invalidas += 1
                continue
            h = (contato - entrada).total_seconds() / 3600
            horas.append(h)
            faixa = FAIXAS[0] if h <= 1 else FAIXAS[1] if h <= 24 else FAIXAS[2]
        contagem[faixa][0] += 1
        if args.ganho and (linha[args.ganho] or "").strip().lower() in ganhos:
            contagem[faixa][1] += 1

    total = sum(n for n, _ in contagem.values())
    if not total:
        raise SystemExit("Nenhuma linha com datas válidas. Confira o formato (data e hora).")
    print(f"Leads analisados: {total}")
    if horas:
        print(f"Mediana até o primeiro contato (só os contatados): {br(statistics.median(horas))} horas")
    for faixa in FAIXAS:
        n, vendas = contagem[faixa]
        texto = f"- {faixa}: {n} ({br(100 * n / total)}%)"
        if args.ganho and n:
            texto += f"; vendas: {vendas} ({br(100 * vendas / n)}%)"
        print(texto)
    if sem_entrada:
        print(f"Aviso: {sem_entrada} linha(s) fora por data de entrada ausente ou sem hora.")
    if invalidas:
        print(f"Aviso: {invalidas} linha(s) fora por data de contato inválida ou anterior à entrada.")
    print("Use a data do PRIMEIRO contato, não a do último.")
    if args.ganho:
        print("Vender mais nas faixas rápidas não prova que a rapidez causou a venda: leads melhores podem ser atendidos antes.")


if __name__ == "__main__":
    main()
