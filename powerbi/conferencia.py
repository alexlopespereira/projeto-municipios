"""Calcula, sem o Power BI, os números que o painel deve mostrar.

Lê dados/municipios.csv com o módulo csv e grava powerbi/conferencia.md.
Uso, a partir da pasta do projeto: python powerbi/conferencia.py
"""
import csv
from collections import defaultdict
from pathlib import Path

PASTA = Path(__file__).resolve().parent
CSV = PASTA.parent / "dados" / "municipios.csv"


def numero(texto):
    return float(texto) if texto.strip() else None


def media(valores):
    validos = [v for v in valores if v is not None]
    return sum(validos) / len(validos) if validos else None


def resumo(linhas):
    ini = [numero(l["ideb_anos_iniciais"]) for l in linhas]
    fin = [numero(l["ideb_anos_finais"]) for l in linhas]
    m_ini, m_fin = media(ini), media(fin)
    return {
        "municipios": len(linhas),
        "populacao": sum(int(l["populacao"]) for l in linhas),
        "ini": m_ini,
        "fin": m_fin,
        "queda": m_ini - m_fin,
        "sem_ini": ini.count(None),
        "sem_fin": fin.count(None),
    }


def br(valor, casas=1):
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


with CSV.open(encoding="utf-8-sig", newline="") as arquivo:
    linhas = list(csv.DictReader(arquivo))

por_uf = defaultdict(list)
for linha in linhas:
    por_uf[linha["uf"]].append(linha)

brasil = resumo(linhas)
ufs = {uf: resumo(ls) for uf, ls in por_uf.items()}
ordem_ini = sorted(ufs, key=lambda uf: ufs[uf]["ini"], reverse=True)
ordem_fin = sorted(ufs, key=lambda uf: ufs[uf]["fin"], reverse=True)

saida = [
    "# Conferência do painel",
    "",
    "Números calculados por `powerbi/conferencia.py`, lendo o CSV direto, sem o Power BI.",
    "IDEB: média simples dos municípios com valor; campos vazios ficam de fora (não contam como zero).",
    "O Power BI mostra uma casa decimal; pequenas diferenças de arredondamento na última casa são esperadas.",
    "",
    "## Página 'Ranking das UFs', sem filtro (Brasil)",
    "",
    f"- Municípios: {br(brasil['municipios'], 0)} (contagem de linhas)",
    f"- IDEB anos iniciais (média): {br(brasil['ini'])} (valor exato {brasil['ini']:.4f})",
    f"- IDEB anos finais (média): {br(brasil['fin'])} (valor exato {brasil['fin']:.4f})",
    f"- Queda iniciais para finais: {br(brasil['queda'])} (diferença entre as duas médias)",
    f"- Municípios sem IDEB (iniciais): {br(brasil['sem_ini'], 0)} (campos vazios)",
    "",
    f"- Maior IDEB anos iniciais: {ordem_ini[0]} ({br(ufs[ordem_ini[0]]['ini'])}); menor: {ordem_ini[-1]} ({br(ufs[ordem_ini[-1]]['ini'])})",
    f"- Maior IDEB anos finais: {ordem_fin[0]} ({br(ufs[ordem_fin[0]]['fin'])}); menor: {ordem_fin[-1]} ({br(ufs[ordem_fin[-1]]['fin'])})",
    "",
    "## Página 'Detalhe por UF': tabela 'Indicadores por UF'",
    "",
    "| UF | Municípios | População | IDEB iniciais | IDEB finais | Queda | Sem IDEB iniciais | Sem IDEB finais |",
    "|---|---:|---:|---:|---:|---:|---:|---:|",
]
for uf in sorted(ufs):
    r = ufs[uf]
    saida.append(f"| {uf} | {br(r['municipios'], 0)} | {br(r['populacao'], 0)} | {br(r['ini'])} | "
                 f"{br(r['fin'])} | {br(r['queda'])} | {r['sem_ini']} | {r['sem_fin']} |")

com_ideb = [l for l in linhas if l["ideb_anos_iniciais"].strip()]
piores = sorted(com_ideb, key=lambda l: float(l["ideb_anos_iniciais"]))[:5]
saida += ["", "## Gráfico '15 municípios com menor IDEB', sem filtro: os cinco primeiros", ""]
for l in piores:
    ideb = float(l["ideb_anos_iniciais"])
    saida.append(f"- {l['municipio']} - {l['uf']}: IDEB {br(ideb)}, distância até 6,0 = {br(6 - ideb)}")

(PASTA / "conferencia.md").write_text("\n".join(saida) + "\n", encoding="utf-8")
print("\n".join(saida))
