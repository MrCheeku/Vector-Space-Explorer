<div align="center">

<img src="docs/readme-banner.svg" alt="Vector Space Explorer — Linear Algebra Project" width="100%">

<p>
  <strong>An interactive learning tool for exploring vector spaces in R² and R³.</strong>
  <br>
  Span · Linear Independence · Basis · Dimension
</p>

<p>
  <a href="https://github.com/MrCheeku/Vector-Space-Explorer/actions/workflows/tests.yml">
    <img src="https://github.com/MrCheeku/Vector-Space-Explorer/actions/workflows/tests.yml/badge.svg" alt="Project checks">
  </a>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Interfaces-Desktop%20%7C%20Web%20%7C%20Static-2563EB" alt="Desktop, web and static interfaces">
  <img src="https://img.shields.io/badge/Math-Exact%20Fractions-0F766E" alt="Exact fraction arithmetic">
</p>

<p>
  <a href="#-overview">Overview</a> ·
  <a href="#-features">Features</a> ·
  <a href="#-get-started">Get started</a> ·
  <a href="#-documentation">Documentation</a>
</p>

</div>

---

## ✦ Overview

**Vector Space Explorer** is a Linear Algebra project designed to make fundamental vector-space concepts easier to understand through calculations, row-reduction steps, and visualizations.

It helps answer four essential questions:

| Concept | What it tells you |
|---|---|
| **Span** | Which vectors can be reached through linear combinations? |
| **Linear independence** | Does every vector contribute a new direction? |
| **Basis** | Which original vectors form an independent spanning set? |
| **Dimension** | How many vectors are needed to describe the span? |

The Python calculation engine uses `fractions.Fraction` for exact rational arithmetic. NumPy and SymPy are used separately to cross-check selected results; they do not generate the application's primary answers.

## ✧ Interfaces

Choose the interface that fits the way you want to explore the project.

| Interface | Technology | Entry point |
|:--|:--|:--|
| **Desktop app** | Python · PySide6 | `main.py` |
| **Browser app** | Python · Streamlit | `web_app.py` |
| **Static preview** | HTML · JavaScript | `index.html` |

> [!NOTE]
> These interfaces are not feature-identical. The desktop and Streamlit applications share the Python backend, which supports up to **8 vectors** and the optional (Ac=b) membership calculation. The independent static preview supports up to **6 vectors** and does not include the optional (Ac=b) check.

## ✦ Features

- **Exact rational input** — enter values such as `3/4`, `-2`, or `0.5`.
- **Gaussian elimination and RREF** — inspect the reduced matrix and recorded row operations.
- **Rank and pivot detection** — identify pivot columns and the dimension of the span.
- **Independence analysis** — detect dependent vectors and show dependence relations.
- **Basis selection** — select basis vectors from the original input columns.
- **Span classification** — identify the origin, a line, a plane, or the full space.
- **Determinants** — calculate square-matrix determinants using cofactor expansion.
- **Membership check** — solve (Ac=b) and detect inconsistent systems in the Python interfaces.
- **2D and 3D plots** — visualize input vectors and their span.
- **Independent checks** — compare selected results with NumPy and SymPy.

## ⌁ A quick mathematical example

Consider two vectors in (mathbb{R}^2):

[
v_1=(1,2), qquad v_2=(2,4)
]

Since (v_2=2v_1), the vectors point in the same direction.

| Result | Answer |
|:--|:--|
| Rank | **1** |
| Independence | **Dependent** |
| Span | A line through the origin |
| Basis | ({(1,2)}) |
| Dimension | **1** |

For (b=(1,1)), the Python application identifies that (b) is not in this span because the augmented system is inconsistent.

## ⚙ Get started

### 1. Clone the repository

```bash
git clone https://github.com/MrCheeku/Vector-Space-Explorer.git
cd Vector-Space-Explorer
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

**macOS / Linux**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### 3. Launch an interface

<details>
<summary><strong>Desktop application · PySide6</strong></summary>

Install the desktop dependencies and run:

```bash
pip install -r requirements-desktop.txt
python main.py
```

</details>

<details>
<summary><strong>Browser application · Streamlit</strong></summary>

Install the browser dependencies and run:

```bash
pip install -r requirements.txt
streamlit run web_app.py
```

Streamlit prints the local address in the terminal and opens the application in your browser.

</details>

<details>
<summary><strong>Static preview · HTML</strong></summary>

Open `index.html` in a modern browser. It runs as a standalone JavaScript preview and does not require the Python environment.

</details>

### 4. Run the tests

```bash
python -m unittest discover -v
```

The unit tests cover eight required matrix cases, selected consistent and inconsistent systems, input validation, the meaning helper, and selected verification results. They test the Python backend; they do **not** automate desktop/browser navigation or visual plot rendering.

## ◈ Architecture

The two Python interfaces share the same calculation engine. The static preview is a separate JavaScript implementation.

<div align="center">
  <img src="docs/architecture.svg" alt="Vector Space Explorer architecture diagram" width="92%">
</div>

## ◫ Project structure

```text
Vector-Space-Explorer/
├── .github/
│   └── workflows/
│       └── tests.yml
├── docs/
│   ├── architecture.svg
│   ├── IMPLEMENTATION_NOTES.md
│   ├── PROJECT_REPORT.md
│   └── readme-banner.svg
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

## ▤ Documentation

| Resource | Description |
|:--|:--|
| [Project report](docs/PROJECT_REPORT.md) | Mathematical background, algorithms, worked example, testing and limitations |
| [Implementation notes](docs/IMPLEMENTATION_NOTES.md) | Verification scope and differences between interfaces |
| [Architecture diagram](docs/architecture.svg) | Visual overview of the application structure |

## ☁ Deployment

**Static preview — GitHub Pages**

The repository includes a GitHub Actions deployment workflow. To enable it for the first time:

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Keep `index.html` in the repository root.
4. Push a commit to `main`, or run **Project checks** manually from the Actions tab.

The workflow runs the Python tests and static-preview syntax check first. If both pass, it publishes the static HTML preview to:

[`https://mrcheeku.github.io/Vector-Space-Explorer/`](https://mrcheeku.github.io/Vector-Space-Explorer/)

GitHub Pages serves the static JavaScript preview only; it does not run the Python desktop or Streamlit applications. The first publication may take a short time to become available.

**Browser application — Streamlit Community Cloud**

Deploy `web_app.py` through [Streamlit Community Cloud](https://streamlit.io/cloud), selecting this repository and `requirements.txt` for dependencies. The desktop-only PySide6 package is intentionally kept in `requirements-desktop.txt`.

## ◇ Known limitations

- The Python backend supports (mathbb{R}^2) and (mathbb{R}^3), with a maximum of 8 input vectors.
- The static preview supports up to 6 vectors and does not implement the optional (Ac=b) check.
- The verification status covers only the checks implemented in `verification.py`; it does not independently verify every displayed result.
- “Understand the Mathematics” notes appear on selected desktop views, not every module requested in the original prompt.
- Automated tests cover backend behaviour, not full interface workflows or visual plot rendering.
- Python 3.12 is the version recorded as tested. Python 3.11 is the intended minimum but has not yet been confirmed by a test run.

See [Implementation Notes](docs/IMPLEMENTATION_NOTES.md) for the detailed verification scope and interface differences.

## Team

<div align="center">

**Group 6 · Linear Algebra**

Anus Faisal&nbsp; · &nbsp;Akmal&nbsp; · &nbsp;Amna

</div>

## License

No open-source license has been added yet. The repository is public for viewing and academic review; public visibility alone does not grant permission to reuse, modify, or redistribute the code. Confirm the team's preferred license before adding one.

---

<div align="center">

**Vector Space Explorer** · An academic project by Group 6

<sub>Built to make Linear Algebra more understandable, one vector at a time.</sub>

</div>
