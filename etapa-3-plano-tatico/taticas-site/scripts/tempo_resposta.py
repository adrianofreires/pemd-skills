#!/usr/bin/env python3
"""Mede quanto tempo se leva para fazer o primeiro contato com um lead.

Serve para a exportação CSV de qualquer CRM ou planilha. Só biblioteca padrão.

  python3 tempo_resposta.py leads.csv --listar
  python3 tempo_resposta.py leads.csv --entrada "Criado em" --contato "Primeiro contato" \
      [--ganho "Status" --valores-ganho "Cliente,Ganho"] [--fuso -03:00]

Aceita datas com hora: 2026-12-08 14:30, 08/12/2026 14:30, 08/12/26 14:30 ou
ISO-8601 com fuso e milissegundos (ex.: 2026-12-08T14:30:00.000Z ou -03:00).
O tempo é corrido (conta noites e fins de semana).
--fuso: fuso das datas que vêm sem fuso (padrão -03:00, Brasília). Só é usado
quando uma das duas datas da linha traz fuso e a outra não.
"""
import argparse
import csv
import io
import itertools
import re
import statistics
from datetime import datetime, timedelta, timezone

FORMATOS = (
    "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M",
    "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M",
    "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M",
    "%d/%m/%y %H:%M:%S", "%d/%m/%y %H:%M",
    "%d-%m-%Y %H:%M:%S", "%d-%m-%Y %H:%M",
)
FAIXAS = ("até 1 hora", "de 1 a 24 horas", "mais de 24 horas", "sem contato")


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


def data(valor):
    valor = (valor or "").strip()
    if not valor or ":" not in valor:
        return None
    # Normaliza ISO-8601 com fracoes de segundo e fuso (Z, -0300, -03:00).
    iso = re.sub(r"\.\d+", "", valor)
    if iso.endswith(("Z", "z")):
        iso = iso[:-1] + "+00:00"
    iso = re.sub(r"([+-]\d{2})(\d{2})$", r"\1:\2", iso)
    try:
        return datetime.fromisoformat(iso)
    except ValueError:
        pass
    for formato in FORMATOS:
        try:
            return datetime.strptime(valor, formato)
        except ValueError:
            pass
    return None


def br(x):
    return f"{x:.1f}".replace(".", ",")


def ler_fuso(texto):
    """Converte -03:00, -0300 ou -3 num fuso fixo."""
    m = re.fullmatch(r"\s*([+-])(\d{1,2})(?::?(\d{2}))?\s*", texto or "")
    if not m:
        raise SystemExit(f"Fuso inválido: {texto!r}. Use, por exemplo, -03:00.")
    horas, minutos = int(m.group(2)), int(m.group(3) or 0)
    if horas > 14 or minutos > 59:
        raise SystemExit(f"Fuso inválido: {texto!r}.")
    sinal = -1 if m.group(1) == "-" else 1
    return timezone(sinal * timedelta(hours=horas, minutes=minutos))


def main():
    parser = argparse.ArgumentParser(description="Tempo até o primeiro contato")
    parser.add_argument("arquivo")
    parser.add_argument("--listar", action="store_true")
    parser.add_argument("--entrada")
    parser.add_argument("--contato")
    parser.add_argument("--ganho")
    parser.add_argument("--valores-ganho")
    parser.add_argument("--fuso", default="-03:00", help="fuso das datas sem fuso, como -03:00 (padrão)")
    args = parser.parse_args()
    fuso = ler_fuso(args.fuso)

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
    horas, sem_entrada, invalidas, fuso_misto = [], 0, 0, 0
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
            if contato is None:
                invalidas += 1
                continue
            if (entrada.tzinfo is None) != (contato.tzinfo is None):
                if entrada.tzinfo is None:
                    entrada = entrada.replace(tzinfo=fuso)
                else:
                    contato = contato.replace(tzinfo=fuso)
                fuso_misto += 1
            if contato < entrada:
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
    if fuso_misto:
        print(f"Aviso: {fuso_misto} linha(s) tinham fuso horário só em uma das datas; considerei a data sem fuso"
              f" no fuso {args.fuso} (mude com --fuso se o sistema usar outro).")
    print("Use a data do PRIMEIRO contato, não a do último.")
    if args.ganho:
        print("Vender mais nas faixas rápidas não prova que a rapidez causou a venda: leads melhores podem ser atendidos antes.")


if __name__ == "__main__":
    main()
