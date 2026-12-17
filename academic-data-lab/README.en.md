# Academic Data Lab — Python data reporting from scratch

[🇹🇷 Türkçe](README.md) · **English**

An independent, offline learning exercise that converts a classroom's **synthetic room-temperature** values into descriptive statistics, a human-readable report and a chart. The data are artificial, not measurements. This software does not connect to hardware or implement aircraft control, tracking or interception.

- [Installation and step-by-step user guide (English)](docs/GUIDE.en.md)
- [Kurulum ve kullanım rehberi (Türkçe)](docs/REHBER.md)
- [Test evidence / test sonuçları (Türkçe)](TEST_RESULTS.md)

## Learning objectives

- Understand CSV columns and Python file reading, numeric validation and functions.
- Calculate the mean, median, minimum, maximum and sample standard deviation.
- Compare JSON, Markdown and SVG output formats.
- Run automated unit tests and document reproducible computational results.

## Quick start

Requires Python 3.10 or later, available at [python.org](https://www.python.org/downloads/). No third-party packages, API keys, paid services or external hardware are required.

Download the files listed in the [guide](docs/GUIDE.en.md). Open a terminal in the `academic-data-lab` directory and run:

```bash
python --version
python lab.py
python -m unittest discover -s tests -v
```

Use `python3` on Linux/macOS or `py` on Windows if necessary. The optional command `python lab.py --output classroom-report` changes the output directory. By default the output is written to `output/` next to the script.

## File structure

| File | Purpose |
| --- | --- |
| `lab.py` | CSV parsing, input validation, descriptive statistics, Markdown/JSON/SVG generation |
| `data/synthetic_room_temperature.csv` | Six synthetic observations in degrees Celsius |
| `tests/test_lab.py` | Validation and statistical tests |
| `tests/test_cli.py` | CLI behavior, failure handling and reproducibility tests |
| `.gitignore` | Excludes temporary output and Python caches |

## Input and output

The bundled CSV has columns `sample_id` (sample identifier) and `temperature_c` (synthetic classroom temperature in °C). Its six manually created observations are 21, 22, 23, 24, 25 and 26 °C. The CLI reads only this bundled educational dataset.

`Bundled CSV → validation → descriptive statistics → report and chart`

The generated files are:

- `summary.json`: machine-readable results, units and data provenance.
- `report.md`: explanatory table and evidence limitations.
- `chart.svg`: static bar chart that opens in a web browser.

Expected results: count = 6; mean = 23.5 °C; median = 23.5 °C; minimum = 21 °C; maximum = 26 °C; sample standard deviation ≈ 1.8708 °C. The implementation currently uses Turkish console and rendered report labels; the documentation is bilingual.

## Methods

The mean divides the sum by the number of observations. The median is the middle value after sorting; for an even number of observations it is the mean of the middle two. Sample standard deviation quantifies the spread around the sample mean and needs at least two observations. With one observation, the JSON standard-deviation field is null.

## Testing and evidence

Run `python -m unittest discover -s tests -v`. The current suite has 26 tests covering invalid or duplicate identifiers, missing or extra columns, malformed/non-finite values, educational value bounds, hand-checkable statistics, SVG format, provenance and output files, CLI errors and reproducibility.

Recorded evidence: 26/26 local tests passed using Python 3.12.16; [GitHub Actions run 50162210548](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50162210548) succeeded. See [TEST_RESULTS.md](TEST_RESULTS.md) for the historical test record. These checks verify only the independent educational software, not physical experiments or hardware.

## Reproducibility and limitations

Record the Python version, execution date, commit identifier and test results. Label all outputs as synthetic learning examples. No real measurements, external service or hardware validation is included. Python's standard library is sufficient; NumPy, pandas and Matplotlib are not required.

Official Python references: [Tutorial](https://docs.python.org/3/tutorial/), [csv](https://docs.python.org/3/library/csv.html), [statistics](https://docs.python.org/3/library/statistics.html), [unittest](https://docs.python.org/3/library/unittest.html).
