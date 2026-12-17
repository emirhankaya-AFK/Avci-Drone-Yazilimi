"""Independent classroom exercise: descriptive statistics of synthetic room temperatures."""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEMO = ROOT / "data" / "synthetic_room_temperature.csv"
FIELDS = ["sample_id", "temperature_c"]


def read_demo(path: Path) -> list[float]:
    """Read the fixed educational CSV schema, rejecting malformed values."""
    values: list[float] = []
    identifiers: set[str] = set()
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise ValueError("Beklenen sütunlar: sample_id, temperature_c.")
        for index, row in enumerate(reader, 2):
            if None in row or any(row[field] is None for field in FIELDS):
                raise ValueError(f"Satır {index}: sütun sayısı geçersiz.")
            identifier = row["sample_id"].strip()
            if not identifier or identifier in identifiers:
                raise ValueError(f"Satır {index}: örnek kimliği boş veya tekrarlı.")
            try:
                value = float(row["temperature_c"])
            except ValueError as exc:
                raise ValueError(f"Satır {index}: geçersiz sıcaklık.") from exc
            if not math.isfinite(value) or not 0 <= value <= 50:
                raise ValueError(f"Satır {index}: sınıf içi örnek aralığı dışında.")
            identifiers.add(identifier)
            values.append(value)
    if not values:
        raise ValueError("Veri dosyası boş.")
    return values


def describe(values: list[float]) -> dict:
    """Descriptive, not predictive statistics; Celsius units."""
    if not values or any(not math.isfinite(v) for v in values):
        raise ValueError("En az bir sonlu sayı gerekir.")
    return {
        "quantity": "room_temperature",
        "unit": "°C",
        "provenance": "synthetic_educational_example",
        "count": len(values),
        "mean": round(statistics.mean(values), 4),
        "median": round(statistics.median(values), 4),
        "minimum": min(values),
        "maximum": max(values),
        "sample_stdev": round(statistics.stdev(values), 4) if len(values) >= 2 else None,
    }


def markdown_report(report: dict) -> str:
    """Render an explanatory, portable Markdown report."""
    lines = [
        "# Sentetik sınıf sıcaklığı örneği",
        "",
        "**Veri niteliği:** Eğitim amaçlı yapay veri; gerçek ölçüm değildir.",
        "",
        "| Ölçüt | Sonuç |",
        "|---|---:|",
        f"| Örnek sayısı | {report['count']} |",
        f"| Ortalama (°C) | {report['mean']:.4f} |",
        f"| Medyan (°C) | {report['median']:.4f} |",
        f"| En düşük (°C) | {report['minimum']:.2f} |",
        f"| En yüksek (°C) | {report['maximum']:.2f} |",
    ]
    deviation = report["sample_stdev"]
    lines += [
        f"| Örnek standart sapması (°C) | {deviation:.4f} |" if deviation is not None
        else "| Örnek standart sapması (°C) | Hesaplanamaz (n < 2) |",
        "",
        "Bu çıktı yalnızca temel istatistiklerin gösterimidir; gerçek deney veya sistem doğrulaması değildir.",
        "",
    ]
    return "\n".join(lines)


def chart_svg(values: list[float]) -> str:
    """Static SVG classroom bar chart, physical unit and provenance labelled."""
    width, height = 640, 335
    left, top, plot_w, plot_h = 64, 62, 550, 220
    maximum = max(30, math.ceil(max(values) / 10) * 10)
    unit_w = plot_w / len(values)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="Sentetik sınıf sıcaklığı sütun grafiği">',
        '<rect width="640" height="335" fill="#ffffff"/>',
        '<text x="64" y="25" font-family="sans-serif" font-size="20" font-weight="bold">Sentetik sınıf sıcaklığı</text>',
        '<text x="64" y="45" font-family="sans-serif" font-size="12">Eğitim örneği • gerçek ölçüm değildir • °C</text>',
    ]
    for level in range(0, maximum + 1, 10):
        y = top + plot_h * (1 - level / maximum)
        elements += [
            f'<line x1="{left}" x2="{left+plot_w}" y1="{y:.2f}" y2="{y:.2f}" stroke="#d8e1ea"/>',
            f'<text x="54" y="{y+4:.2f}" font-family="sans-serif" font-size="11" text-anchor="end">{level}</text>',
        ]
    for index, value in enumerate(values):
        bar_h = plot_h * value / maximum
        x = left + (index + .15) * unit_w
        elements.append(f'<rect x="{x:.2f}" y="{top+plot_h-bar_h:.2f}" width="{.7*unit_w:.2f}" height="{bar_h:.2f}" fill="#276680"/>')
        if len(values) <= 15:
            elements.append(f'<text x="{x+.35*unit_w:.2f}" y="{top+plot_h+18}" font-family="sans-serif" font-size="11" text-anchor="middle">{index+1}</text>')
    elements.append('<text x="340" y="322" font-family="sans-serif" font-size="12" text-anchor="middle">Örnek sırası</text></svg>')
    return "\n".join(elements)


def run(output: Path) -> dict:
    """Only the bundled synthetic classroom example is processed by the CLI."""
    values = read_demo(DEMO)
    report = describe(values)
    output.mkdir(parents=True, exist_ok=True)
    (output / "summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "report.md").write_text(markdown_report(report), encoding="utf-8")
    (output / "chart.svg").write_text(chart_svg(values), encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Bağımsız eğitim örneği: sentetik sınıf sıcaklığı raporu.")
    parser.add_argument("--output", type=Path, default=ROOT / "output", help="Çıktı klasörü")
    args = parser.parse_args()
    try:
        report = run(args.output)
    except (ValueError, OSError) as error:
        parser.exit(2, f"Hata: {error}\n")
    print(f"Tamamlandı: {report['count']} yapay örnek; çıktı: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
