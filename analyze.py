import argparse
import csv
from pathlib import Path


def load_lines(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["linha", "passageiros", "atrasos"]:
            raise ValueError(
                "O arquivo deve conter exatamente as colunas: linha, passageiros, atrasos"
            )

        lines = []
        seen = set()
        for row_number, row in enumerate(reader, start=2):
            name = row["linha"].strip()
            if not name:
                raise ValueError(f"Linha vazia na linha {row_number}")
            if name in seen:
                raise ValueError(f"Linha duplicada: {name}")

            seen.add(name)
            try:
                passengers = int(row["passageiros"])
                delays = int(row["atrasos"])
            except (TypeError, ValueError) as exc:
                raise ValueError(
                    f"Valores invalidos na linha {row_number}: passageiros e atrasos "
                    "devem ser numeros inteiros"
                ) from exc

            if passengers < 0 or delays < 0:
                raise ValueError(
                    f"Valores negativos nao sao permitidos na linha {row_number}"
                )
            if passengers == 0:
                raise ValueError(
                    f"A linha {name} nao pode ter zero passageiros"
                )

            lines.append(
                {
                    "linha": name,
                    "passageiros": passengers,
                    "atrasos": delays,
                    "taxa": delays / passengers * 1000,
                }
            )

    if not lines:
        raise ValueError("O arquivo nao contem dados")
    return lines


def summarize(lines: list[dict]) -> dict:
    total_passengers = sum(line["passageiros"] for line in lines)
    total_delays = sum(line["atrasos"] for line in lines)

    concentration = sorted(lines, key=lambda line: line["atrasos"], reverse=True)
    top_two_share = (
        sum(line["atrasos"] for line in concentration[:2]) / total_delays * 100
        if total_delays
        else 0
    )
    passenger_share_top_two = (
        sum(line["passageiros"] for line in concentration[:2])
        / total_passengers
        * 100
        if total_passengers
        else 0
    )
    best = min(lines, key=lambda line: line["taxa"])
    worst = max(lines, key=lambda line: line["taxa"])
    overall_rate = total_delays / total_passengers * 1000

    return {
        "total_passengers": total_passengers,
        "total_delays": total_delays,
        "overall_rate": overall_rate,
        "concentration": concentration,
        "top_two_share": top_two_share,
        "passenger_share_top_two": passenger_share_top_two,
        "best": best,
        "worst": worst,
    }


def format_markdown(lines: list[dict], summary: dict) -> str:
    ranked = sorted(lines, key=lambda line: line["taxa"], reverse=True)
    worst = summary["worst"]

    output = [
        "## Resultado da analise",
        "",
        "| Linha | Passageiros | Atrasos | Taxa por 1.000 |",
        "|---|---:|---:|---:|",
    ]
    for line in ranked:
        output.append(
            f"| {line['linha']} | {line['passageiros']:,}".replace(",", ".")
            + f" | {line['atrasos']} | {line['taxa']:.1f} |"
        )

    output.extend(
        [
            "",
            f"- **Total:** {summary['total_passengers']:,}".replace(",", ".")
            + f" passageiros e {summary['total_delays']} atrasos.",
            f"- **Taxa geral:** {summary['overall_rate']:.1f} atrasos por 1.000 passageiros.",
            f"- **Maior taxa:** Linha {worst['linha']} "
            f"({worst['taxa']:.1f} por 1.000).",
            f"- **Menor taxa:** Linha {summary['best']['linha']} "
            f"({summary['best']['taxa']:.1f} por 1.000).",
            f"- As duas linhas com mais atrasos concentram "
            f"{summary['top_two_share']:.0f}% do total.",
        ]
    )
    return "\n".join(output)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analisa atrasos normalizados por passageiros"
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/linhas.csv"),
        help="CSV de entrada",
    )
    args = parser.parse_args()

    try:
        lines = load_lines(args.input)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    print(format_markdown(lines, summarize(lines)))


if __name__ == "__main__":
    main()
