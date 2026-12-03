"""Calcula, sem o Power BI, os números que o painel deve mostrar.

Lê dados/municipios.csv com o módulo csv e grava powerbi/conferencia.md.
Uso, a partir da pasta do projeto: python powerbi/conferencia.py
"""
import csv
from collections import defaultdict
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
CSV_PATH = FOLDER.parent / "dados" / "municipios.csv"


def to_number(text):
    return float(text) if text.strip() else None


def mean(values):
    valid = [v for v in values if v is not None]
    return sum(valid) / len(valid) if valid else None


def summarize(rows):
    early = [to_number(r["ideb_anos_iniciais"]) for r in rows]
    late = [to_number(r["ideb_anos_finais"]) for r in rows]
    mean_early, mean_late = mean(early), mean(late)
    return {
        "municipios": len(rows),
        "populacao": sum(int(r["populacao"]) for r in rows),
        "ini": mean_early,
        "fin": mean_late,
        "queda": None if mean_early is None or mean_late is None else mean_early - mean_late,
        "sem_ini": early.count(None),
        "sem_fin": late.count(None),
    }


def br(value, decimals=1):
    if value is None:
        return "(vazio)"
    text = f"{value:,.{decimals}f}"
    return text.replace(",", "X").replace(".", ",").replace("X", ".")


def ranking(summaries, key):
    """UFs da maior para a menor média; UFs sem nenhum valor ficam de fora."""
    with_value = [uf for uf in summaries if summaries[uf][key] is not None]
    return sorted(with_value, key=lambda uf: summaries[uf][key], reverse=True)


with CSV_PATH.open(encoding="utf-8-sig", newline="") as source:
    rows = list(csv.DictReader(source))

rows_by_uf = defaultdict(list)
for row in rows:
    rows_by_uf[row["uf"]].append(row)

brazil = summarize(rows)
states = {uf: summarize(uf_rows) for uf, uf_rows in rows_by_uf.items()}
order_early = ranking(states, "ini")
order_late = ranking(states, "fin")

output = [
    "# Conferência do painel",
    "",
    "Números calculados por `powerbi/conferencia.py`, lendo o CSV direto, sem o Power BI.",
    "IDEB: média simples dos municípios com valor; campos vazios ficam de fora (não contam como zero).",
    "O Power BI mostra uma casa decimal; pequenas diferenças de arredondamento na última casa são esperadas.",
    "",
    "## Página 'Ranking das UFs', sem filtro (Brasil)",
    "",
    f"- Municípios: {br(brazil['municipios'], 0)} (contagem de linhas)",
    f"- IDEB anos iniciais (média): {br(brazil['ini'])} (valor exato {brazil['ini']:.4f})",
    f"- IDEB anos finais (média): {br(brazil['fin'])} (valor exato {brazil['fin']:.4f})",
    f"- Queda iniciais para finais: {br(brazil['queda'])} (diferença entre as duas médias)",
    f"- Municípios sem IDEB (iniciais): {br(brazil['sem_ini'], 0)} (campos vazios)",
    "",
    f"- Maior IDEB anos iniciais: {order_early[0]} ({br(states[order_early[0]]['ini'])}); "
    f"menor: {order_early[-1]} ({br(states[order_early[-1]]['ini'])})",
    f"- Maior IDEB anos finais: {order_late[0]} ({br(states[order_late[0]]['fin'])}); "
    f"menor: {order_late[-1]} ({br(states[order_late[-1]]['fin'])})",
    "",
    "## Página 'Detalhe por UF': tabela 'Indicadores por UF'",
    "",
    "| UF | Municípios | População | IDEB iniciais | IDEB finais | Queda | Sem IDEB iniciais | Sem IDEB finais |",
    "|---|---:|---:|---:|---:|---:|---:|---:|",
]
for uf in sorted(states):
    s = states[uf]
    output.append(f"| {uf} | {br(s['municipios'], 0)} | {br(s['populacao'], 0)} | {br(s['ini'])} | "
                  f"{br(s['fin'])} | {br(s['queda'])} | {s['sem_ini']} | {s['sem_fin']} |")

with_ideb = [r for r in rows if r["ideb_anos_iniciais"].strip()]
lowest = sorted(with_ideb, key=lambda r: float(r["ideb_anos_iniciais"]))[:5]
output += ["", "## Gráfico '15 municípios com menor IDEB', sem filtro: os cinco primeiros", ""]
for r in lowest:
    ideb = float(r["ideb_anos_iniciais"])
    output.append(f"- {r['municipio']} - {r['uf']}: IDEB {br(ideb)}, distância até 6,0 = {br(6 - ideb)}")

(FOLDER / "conferencia.md").write_text("\n".join(output) + "\n", encoding="utf-8")
print("\n".join(output))
