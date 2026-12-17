# Installation and usage guide from scratch

[🇹🇷 Türkçe](REHBER.md) · **English** · [English README](../README.en.md)

## 0. Purpose and boundaries

Academic Data Lab is a fully offline, independent Python learning exercise. It reads a bundled synthetic classroom-temperature dataset and produces descriptive statistics, JSON and Markdown reports, and a static SVG chart. The data are not real measurements. No aircraft, electronic board, firmware, network connection or paid service is required to run the example. The guide documents only the independent educational software.

## 1. Obtain the files

Open the files in the [academic-data-lab branch directory](../) and use GitHub's **Raw / Download raw file** option, keeping their names and directory structure. Check that the browser has not appended a `.txt` extension.

| File | Local destination |
| --- | --- |
| [Program](../lab.py) | academic-data-lab/lab.py |
| [Synthetic CSV](../data/synthetic_room_temperature.csv) | academic-data-lab/data/synthetic_room_temperature.csv |
| [Core tests](../tests/test_lab.py) | academic-data-lab/tests/test_lab.py |
| [CLI tests](../tests/test_cli.py) | academic-data-lab/tests/test_cli.py |
| [README in English](../README.en.md) | academic-data-lab/README.en.md |
| [README in Turkish](../README.md) | academic-data-lab/README.md |

```text
academic-data-lab/
├── lab.py
├── data/
│   └── synthetic_room_temperature.csv
├── tests/
│   ├── test_lab.py
│   └── test_cli.py
├── README.md
├── README.en.md
└── docs/
    ├── REHBER.md
    └── GUIDE.en.md
```

## 2. Install Python

Python is a general-purpose programming language. Its interpreter executes the script, which uses only the Python standard library. Python 3.10+ is required (the recorded local verification used Python 3.12.16).

### Windows 10/11

1. Download a supported Python 3 version from the [official download page](https://www.python.org/downloads/).
2. Install a version suitable for your operating system.
3. Open a new PowerShell or Windows Terminal window and check the version:

```powershell
py --version
python --version
```

Only one of these commands needs to report Python 3.10 or newer. Use whichever works on your system.

### Linux (Ubuntu / Debian)

Check the installed version:

```bash
python3 --version
```

If Python is absent, you may install the packages from the operating system's package manager:

```bash
sudo apt update
sudo apt install python3 python3-venv
```

Other distributions may use different package names or package managers. If the system version is older than 3.10, use a supported newer Python version for your distribution.

### macOS

Check `python3 --version`. If needed, install the macOS package from the official Python download page, reopen the terminal and verify the version.

## 3. Open the project directory

Open a terminal in the local `academic-data-lab` directory. Confirm that `lab.py`, `data/` and `tests/` are present.

Windows PowerShell:

```powershell
Get-Location
Get-ChildItem
```

Linux/macOS:

```bash
pwd
ls
```

## 4. Optional virtual environment

A virtual environment is not required because there are no external Python dependencies. It can isolate the interpreter from other work.

Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe lab.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Linux/macOS:

```bash
python3 -m venv .venv
.venv/bin/python --version
.venv/bin/python lab.py
.venv/bin/python -m unittest discover -s tests -v
```

These commands use the virtual environment's interpreter directly, without activation.

## 5. First run and expected output

If you are not using a virtual environment, run:

- Windows: `py lab.py`
- Linux/macOS: `python3 lab.py`

The CLI reads only the six bundled synthetic values, then creates the `output/` directory next to the script. You may choose another directory with `--output classroom-report`.

- `summary.json`: machine-readable statistical summary.
- `report.md`: explanatory table of results.
- `chart.svg`: static bar chart; open in a local web browser.

The program and generated Markdown/SVG text currently use Turkish labels. You can inspect the JSON with any text editor. The expected count is 6; mean and median are 23.5 °C; minimum and maximum are 21 and 26 °C; sample standard deviation is approximately 1.8708 °C. These are synthetic values.

## 6. Tests and evidence

- Windows: `py -m unittest discover -s tests -v`
- Linux/macOS: `python3 -m unittest discover -s tests -v`

The current suite has 26 tests in `test_lab.py` and `test_cli.py`. A successful test run displays `OK`. The recorded local verification used Python 3.12.16 and passed 26/26 tests. Automated [GitHub Actions run 50162210548](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50162210548) succeeded. Historical details are in [TEST_RESULTS.md](../TEST_RESULTS.md) (Turkish).

Tests verify the independent educational example, not any physical system.

## 7. Troubleshooting

| Problem | Solution |
| --- | --- |
| Python command not found | Complete installation and open a new terminal. Try py on Windows or python3 on Linux/macOS. |
| lab.py not found | Check the terminal's current project directory. |
| CSV not found | Check the data/synthetic_room_temperature.csv path. |
| Missing or incomplete tests | Check that both test files are located under tests/, and run discovery from the project directory. |
| Output cannot be written | Specify a writable directory using --output. |

## 8. Document the reproducible result

1. Record the Python version and commit identifier.
2. Run only the independent bundled synthetic classroom example.
3. Inspect the JSON, Markdown and SVG output.
4. Run the 26 automated tests and record their actual result and date.
5. Distinguish the synthetic provenance and independent software evidence from any physical experiment.

No real measurements or physical validation were performed by this exercise. Do not interpret its outputs as proof of field performance. The scope excludes hardware integration and operational configuration.

## 9. Official references

- [Python downloads](https://www.python.org/downloads/)
- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Virtual environments](https://docs.python.org/3/tutorial/venv.html)
- [unittest documentation](https://docs.python.org/3/library/unittest.html)
