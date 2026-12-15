<div align="center">

# Vector Space Explorer

**Explore span, linear independence, basis, and dimension in \(\mathbb{R}^2\) and \(\mathbb{R}^3\).**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Tests](https://github.com/MrCheeku/Vector-Space-Explorer/actions/workflows/tests.yml/badge.svg)](https://github.com/MrCheeku/Vector-Space-Explorer/actions/workflows/tests.yml)
[![License: not specified](https://img.shields.io/badge/License-not%20specified-lightgrey.svg)](#license)

A Linear Algebra academic project featuring exact-rational calculations, step-by-step row reduction, 2D/3D visualizations, and selected independent checks.

</div>

---

## Overview

Vector Space Explorer helps students investigate four central Linear Algebra questions:

- What is the span of a given set of vectors?
- Are the vectors linearly independent or dependent?
- Which original input vectors form a basis for the span?
- What is the dimension of the span?

The Python backend implements the main calculations using Python's `fractions.Fraction`. NumPy and SymPy are used by a separate verification module; they do not generate the application's primary answers.

## Interfaces

| Interface | Entry point | What it provides |
|---|---|---|
| Desktop application | `main.py` | PySide6 interface with 10 sections, row-operation navigation, plots, and verification output |
| Browser application | `web_app.py` | Streamlit interface with 8 tabs, the shared Python backend, plots, and verification output |
| Static preview | `index.html` | Standalone JavaScript preview suitable for static hosting such as GitHub Pages |

The three interfaces are not feature-identical. The static preview is a separate JavaScript implementation: it currently accepts up to 6 vectors and does not include the optional `A c = b` membership calculation. The Python backend accepts up to 8 vectors.

## Features

- Exact rational input such as `3/4`, `-2`, and `0.5`.
- Gaussian elimination and reduced row echelon form (RREF).
- Pivot-column and rank detection.
- Linear independence/dependence and dependence relations.
- Basis selection from the **original input vectors** at pivot columns.
- Span classification as the origin, a line, a plane, or the full space (as appropriate for the selected dimension).
- Cofactor expansion for determinants of square matrices.
- Optional `A c = b` solving in the Python interfaces, including inconsistent-system detection.
- Recorded row operations and 2D/3D vector/span plots.
- Separate NumPy/SymPy checks for selected outputs.

## Example

For the vectors

\[
v_1=(1,2), \qquad v_2=(2,4)
\]

in \(\mathbb{R}^2\):

| Result | Output |
|---|---|
| Rank | 1 |
| Linear independence | Dependent |
| Dependence relation | \(v_2=2v_1\) |
| Span | A line through the origin |
| Basis | \(\{(1,2)\}\) |
| Dimension of the span | 1 |

For \(b=(1,1)\), the Python application identifies that \(b\) is not in the span because the augmented system is inconsistent.

## Requirements

- Python **3.12** is the version recorded as tested in the project report.
- Python 3.11 is the intended minimum, but 3.11 has not yet been tested in this submission.
- `requirements.txt` installs the browser-app and mathematical dependencies.
- `requirements-desktop.txt` installs those dependencies plus PySide6.

## Run locally (Windows PowerShell)

```powershell
git clone https://github.com/MrCheeku/Vector-Space-Explorer.git
cd Vector-Space-Explorer

py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip

# Desktop application
pip install -r requirements-desktop.txt
python main.py
```

### Run the browser application

From the activated environment:

```powershell
pip install -r requirements.txt
streamlit run web_app.py
```

Streamlit will print a local URL in the terminal and open the app in your browser.

### Run the tests

```powershell
python -m unittest discover -v
```

The current test suite covers eight required matrix cases, consistent and inconsistent systems, input validation, the plain-English meaning helper, and selected verification results. It tests the Python backend; it does **not** automate desktop/browser navigation or visual plot rendering.

## Deploy the static preview with GitHub Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch `main` and folder `/(root)`.
4. Save the settings.

Make sure `index.html` is in the repository root. The preview URL will follow this pattern:

`https://MrCheeku.github.io/Vector-Space-Explorer/`

GitHub Pages serves the static JavaScript preview only. It does not run `main.py` or `web_app.py`.

## Deploy the Python browser application

Deploy `web_app.py` using [Streamlit Community Cloud](https://streamlit.io/cloud) or another compatible Streamlit host. Select this repository and set `web_app.py` as the application entry point. Use `requirements.txt` for dependencies; it intentionally does not install PySide6.

## Project structure

```text
Vector-Space-Explorer/
├── .github/
│   └── workflows/
│       └── tests.yml
├── docs/
│   ├── architecture.svg
│   ├── IMPLEMENTATION_NOTES.md
│   └── Vector_Space_Explorer_Report.docx
├── backend.py
├── index.html
├── main.py
├── plotting.py
├── PROMPT.md
├── requirements-desktop.txt
├── requirements.txt
├── test_app.py
├── verification.py
└── web_app.py
```

## Architecture

![Project architecture](docs/architecture.svg)

The desktop and Streamlit interfaces share the Python backend. The static HTML preview is a separate JavaScript implementation and does not call the Python files.

## Documentation

- [Academic project report](docs/Vector_Space_Explorer_Report.docx)
- [Implementation notes and known limitations](docs/IMPLEMENTATION_NOTES.md)
- [Original project prompt](PROMPT.md)

## Known limitations

- The Python backend supports only \(\mathbb{R}^2\) and \(\mathbb{R}^3\), with a maximum of 8 input vectors.
- The static HTML preview has a 6-vector limit and does not implement the optional `A c = b` check.
- The verification status covers only the checks implemented in `verification.py`; it is not proof that every displayed result has been independently checked.
- The “Understand the Mathematics” notes appear on selected mathematical views, not every module requested in the original prompt.
- Automated tests cover backend behaviour, not full UI workflows.
- Python 3.11 compatibility has not yet been confirmed by a test run.

See [IMPLEMENTATION_NOTES.md](docs/IMPLEMENTATION_NOTES.md) for the detailed verification scope and differences between interfaces.

## Team

**Group 6 — Linear Algebra**

Anus Faisal · Akmal · Amna

## License

No open-source license has been added. The repository is public for viewing and academic review; public visibility alone does not grant permission to reuse, modify, or redistribute the code. Confirm the team's preferred license before adding one.
