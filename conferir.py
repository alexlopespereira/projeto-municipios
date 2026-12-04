"""Confere dados/municipios.csv sem alterá-lo. Imprime OK ou lista cada problema."""
import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "dados" / "municipios.csv"
COLUMNS = [
    "codigo_ibge", "municipio", "uf", "populacao",
    "pib_mil_reais", "ideb_anos_iniciais", "ideb_anos_finais",
]
UFS = set(
    "AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split()
)
# Valores documentados em dados/LEIA-ME.md
EXPECTED_ROWS = 5570
EXPECTED_POPULATION = 203_080_756
EXPECTED_BLANKS = {"ideb_anos_iniciais": 140, "ideb_anos_finais": 188}


def is_ascii_digits(text):
    return text.isascii() and text.isdecimal()


def main():
    problems = []
    if not DATA.exists():
        print(f"PROBLEMA: {DATA} não existe")
        return 1

    with DATA.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != COLUMNS:
            print(f"PROBLEMA: colunas {reader.fieldnames}, esperado {COLUMNS}")
            return 1
        rows = list(reader)

    if len(rows) != EXPECTED_ROWS:
        problems.append(f"{len(rows)} linhas; esperado {EXPECTED_ROWS}")

    seen = {}
    population = 0
    blanks = dict.fromkeys(EXPECTED_BLANKS, 0)
    for line, row in enumerate(rows, start=2):  # linha 1 é o cabeçalho
        where = f"linha {line} ({row.get('municipio', '?')}/{row.get('uf', '?')})"
        if None in row or any(value is None for value in row.values()):
            problems.append(f"{where}: número de campos diferente do cabeçalho")
            continue

        code = row["codigo_ibge"]
        if not (len(code) == 7 and is_ascii_digits(code)):
            problems.append(f"{where}: codigo_ibge '{code}' não tem sete dígitos")
        if code in seen:
            problems.append(f"{where}: codigo_ibge {code} repete a linha {seen[code]}")
        seen.setdefault(code, line)

        if not row["municipio"].strip():
            problems.append(f"{where}: município vazio")
        if row["uf"] not in UFS:
            problems.append(f"{where}: UF '{row['uf']}' inválida")

        for column in ("populacao", "pib_mil_reais"):
            text = row[column].strip()
            if not is_ascii_digits(text) or int(text) <= 0:
                problems.append(f"{where}: {column} '{text}' não é um inteiro positivo")
            elif column == "populacao":
                population += int(text)

        for column in EXPECTED_BLANKS:
            text = row[column].strip()
            if not text:
                blanks[column] += 1
                continue
            try:
                value = float(text)
            except ValueError:
                problems.append(f"{where}: {column} '{text}' não é número")
                continue
            if not 0 <= value <= 10:
                problems.append(f"{where}: {column} {value} fora do intervalo [0, 10]")

    if population != EXPECTED_POPULATION:
        problems.append(f"população soma {population:,}; esperado {EXPECTED_POPULATION:,}".replace(",", "."))
    for column, expected in EXPECTED_BLANKS.items():
        if blanks[column] != expected:
            problems.append(f"{column}: {blanks[column]} campos vazios; esperado {expected}")

    if problems:
        print(f"{len(problems)} problema(s) em {DATA.name}:")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print(f"OK: {len(rows)} municípios conferidos em {DATA.name}.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
