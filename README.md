<div align="center">

<img src="docs/readme-banner.svg" alt="Vector Space Explorer" width="100%">

<h3>Explore the mathematics behind vectors, one calculation at a time.</h3>

<p>
  <strong>Span</strong> · <strong>Linear Independence</strong> · <strong>Basis</strong> · <strong>Dimension</strong>
</p>

<p>
  <a href="https://github.com/MrCheeku/Vector-Space-Explorer/actions/workflows/tests.yml">
    <img src="https://github.com/MrCheeku/Vector-Space-Explorer/actions/workflows/tests.yml/badge.svg" alt="Project checks">
  </a>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Spaces-R%C2%B2%20%7C%20R%C2%B3-2563EB" alt="R2 and R3">
  <img src="https://img.shields.io/badge/Arithmetic-Exact%20Fractions-0F766E" alt="Exact rational arithmetic">
  <img src="https://img.shields.io/badge/Interfaces-Desktop%20%7C%20Streamlit%20%7C%20Web-475569" alt="Three interfaces">
</p>

<p>
  <a href="#overview">Overview</a> ·
  <a href="#what-you-can-explore">Features</a> ·
  <a href="#under-the-hood">Architecture</a> ·
  <a href="#run-the-project">Get started</a> ·
  <a href="#project-documentation">Documentation</a>
</p>

</div>

<p align="center">
  <a href="https://mrcheeku.github.io/Vector-Space-Explorer/">
    <img src="https://img.shields.io/badge/LIVE%20PREVIEW-OPEN%20WEBSITE-2563EB?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Open Vector Space Explorer Live Preview">
  </a>
</p>

---

## Overview

**Vector Space Explorer** is an interactive Linear Algebra project for studying vector spaces in $\mathbb{R}^2$ and $\mathbb{R}^3$. It turns core mathematical operations into visible results through exact calculations, row-reduction steps, and 2D/3D visualizations.

Rather than relying on a library to produce its primary answers, the Python calculation engine implements its own parsing, Gaussian elimination, reduced row echelon form (RREF), rank analysis, basis selection, and determinant calculation using Python's <code>Fraction</code> type.

### The four questions it helps answer

| Concept | The question |
|:--|:--|
| **Span** | What set of points can these vectors generate? |
| **Linear independence** | Does every vector contribute a new direction? |
| **Basis** | Which original vectors form an independent spanning set? |
| **Dimension** | How many independent directions does the span contain? |

## What you can explore

- **Exact rational arithmetic** — work with integers, decimals, and fractions such as <code>3/4</code> without floating-point rounding in the Python backend.
- **Gaussian elimination and RREF** — follow the row operations and inspect the resulting matrix.
- **Rank and pivot analysis** — identify pivot columns and determine the dimension of the span.
- **Linear independence** — classify vector sets and display dependence relations.
- **Basis selection** — identify a basis using the original input vectors at pivot columns.
- **Span classification** — distinguish the origin, a line, a plane, and the full space.
- **Determinants** — calculate determinants by cofactor expansion when the input matrix is square.
- **Span membership** — optionally solve $Ac=b$ to determine whether a target vector belongs to the span.
- **2D and 3D visualization** — view input vectors and their generated span.
- **Selected independent checks** — compare implemented results with NumPy and SymPy in the Python interfaces.

## Choose your interface

| Interface | Built with | Start here | Notes |
|:--|:--|:--|:--|
| **Desktop application** | Python · PySide6 · Matplotlib | <code>main.py</code> | Full desktop interface with navigation and step controls |
| **Browser application** | Python · Streamlit · Matplotlib | <code>web_app.py</code> | Shares the Python calculation engine |
| **Static web preview** | HTML · JavaScript | <code>index.html</code> | Standalone implementation; does not require Python |

> [!IMPORTANT]
> The interfaces are not feature-identical. The desktop and Streamlit applications share the Python backend, which accepts up to **8 vectors** and supports the optional $Ac=b$ membership calculation. The standalone JavaScript preview accepts up to **6 vectors** and does not include that optional calculation.

## Under the hood

### Application architecture

The desktop and Streamlit interfaces use the same Python modules. The static preview is a separate JavaScript implementation and does not call the Python backend.

~~~mermaid
flowchart TB
    subgraph UI["USER INTERFACES"]
        DESKTOP["Desktop application<br/>PySide6 · main.py"]
        STREAMLIT["Browser application<br/>Streamlit · web_app.py"]
        STATIC["Static preview<br/>HTML + JavaScript · index.html"]
    end

    subgraph PY["SHARED PYTHON APPLICATION"]
        CORE["backend.py<br/>Exact-rational calculations"]
        PLOT["plotting.py<br/>Matplotlib visualizations"]
        VERIFY["verification.py<br/>Selected NumPy / SymPy checks"]
    end

    TESTS["test_app.py<br/>Python unit tests"]
    JS["Standalone JavaScript engine"]

    DESKTOP --> CORE
    STREAMLIT --> CORE
    DESKTOP --> PLOT
    STREAMLIT --> PLOT
    DESKTOP --> VERIFY
    STREAMLIT --> VERIFY
    TESTS --> CORE
    STATIC --> JS

    classDef interface fill:#102b50,stroke:#38bdf8,color:#f8fafc,stroke-width:1.5px
    classDef core fill:#123b3b,stroke:#2dd4bf,color:#f8fafc,stroke-width:1.5px
    classDef support fill:#252b47,stroke:#a5b4fc,color:#f8fafc,stroke-width:1.5px
    class DESKTOP,STREAMLIT,STATIC interface
    class CORE,JS core
    class PLOT,VERIFY,TESTS support
~~~

### Calculation pipeline

The Python backend treats each input vector as a matrix column. It then uses exact fractions to reduce the matrix and derive the main results.

~~~mermaid
flowchart TD
    A["Enter vectors in R² or R³"] --> B["Parse and validate input"]
    B --> C["Convert values to Fraction"]
    C --> D["Build matrix A"]
    D --> E["Gaussian elimination / RREF"]
    E --> F["Find pivots and rank"]
    F --> G["Determine independence"]
    F --> H["Select basis from original vectors"]
    F --> I["Classify span and dimension"]
    D --> J{"Is A square?"}
    J -- Yes --> K["Cofactor determinant"]
    J -- No --> L["Skip determinant"]
    D --> M{"Target vector b supplied?"}
    M -- Yes --> N["Reduce augmented matrix [A | b]"]
    M -- No --> O["No membership check"]
    N --> P["Report consistency and coefficients"]

    classDef input fill:#102b50,stroke:#38bdf8,color:#f8fafc
    classDef process fill:#123b3b,stroke:#2dd4bf,color:#f8fafc
    classDef decision fill:#3b2e18,stroke:#fbbf24,color:#fff7ed
    class A,B,C,D input
    class E,F,G,H,I,K,L,N,O,P process
    class J,M decision
~~~

### Project structure

~~~text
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
├── requirements-desktop.txt
├── requirements.txt
├── test_app.py
├── verification.py
└── web_app.py
~~~

## Mathematical example

Consider two vectors in $\mathbb{R}^2$:

$$
v_1=(1,2), \qquad v_2=(2,4)
$$

Since $v_2=2v_1$, both vectors point in the same direction.

| Result | Analysis |
|:--|:--|
| Rank | **1** |
| Independence | **Dependent** |
| Span | A line through the origin |
| Basis | $\{(1,2)\}$ |
| Dimension | **1** |

For a target vector $b=(1,1)$, the Python interfaces reduce the augmented system and identify that $b$ is not in this span.

## Run the project

### 1. Clone the repository

~~~bash
git clone https://github.com/MrCheeku/Vector-Space-Explorer.git
cd Vector-Space-Explorer
~~~

### 2. Create a virtual environment

**Windows PowerShell**

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
~~~

**macOS / Linux**

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
~~~

### 3. Install dependencies and launch

<details>
<summary><strong>Desktop application · PySide6</strong></summary>

~~~bash
pip install -r requirements-desktop.txt
python main.py
~~~

</details>

<details>
<summary><strong>Browser application · Streamlit</strong></summary>

~~~bash
pip install -r requirements.txt
streamlit run web_app.py
~~~

Streamlit will display the local application URL in the terminal and open the browser interface.

</details>

<details>
<summary><strong>Static preview · HTML and JavaScript</strong></summary>

Open <code>index.html</code> in a modern browser. It runs independently and does not require the Python environment or package installation.

</details>

### 4. Run the tests

~~~bash
python -m unittest discover -v
~~~

The test suite contains four <code>unittest</code> methods covering eight required matrix cases, selected augmented systems, invalid input, the meaning helper, and selected verification results.

## Verification and testing

The project keeps its own calculations separate from its verification libraries:

| Component | Responsibility |
|:--|:--|
| <code>backend.py</code> | Primary exact-rational calculation engine |
| <code>verification.py</code> | Selected comparisons against NumPy and SymPy |
| <code>test_app.py</code> | Automated tests for Python backend behaviour |
| GitHub Actions | Runs the configured test and static-preview checks |

> [!NOTE]
> The <code>VERIFIED</code> status covers only the checks implemented in <code>verification.py</code>. It compares rank, independence, pivot columns, and the SymPy determinant for square matrices. The displayed NumPy determinant is not part of that Boolean condition. Basis vectors, dependence-relation text, span wording, plots, and the optional $Ac=b$ solution are not independently verified by this module.

## Deployment

### Static preview · GitHub Pages

The repository includes a GitHub Actions workflow that runs the Python tests and static-preview syntax check before publishing the root <code>index.html</code>.

For the first deployment, enable GitHub Pages in **Settings → Pages → Build and deployment → Source → GitHub Actions**. Once Pages is enabled and the workflow succeeds, the preview is expected at:

**[mrcheeku.github.io/Vector-Space-Explorer](https://mrcheeku.github.io/Vector-Space-Explorer/)**

GitHub Pages hosts the static JavaScript preview only. It does not run the Python desktop or Streamlit applications.

### Browser application · Streamlit Community Cloud

Deploy <code>web_app.py</code> through [Streamlit Community Cloud](https://streamlit.io/cloud), select this repository, and set <code>requirements.txt</code> as the dependency file. PySide6 is intentionally kept in <code>requirements-desktop.txt</code>, separate from the browser dependencies.

## Project documentation

| Document | What you'll find |
|:--|:--|
| [Project report](docs/PROJECT_REPORT.md) | Objectives, mathematical background, algorithms, worked example, testing, and limitations |
| [Implementation notes](docs/IMPLEMENTATION_NOTES.md) | Verification scope, interface differences, and implementation status |
| [Architecture SVG](docs/architecture.svg) | Visual overview of the application structure |
| [Original project brief](PROMPT.md) | The project requirements and initial prompt |

## Current limitations

- The Python backend is designed for $\mathbb{R}^2$ and $\mathbb{R}^3$ and accepts at most 8 input vectors.
- The standalone JavaScript preview accepts at most 6 vectors and does not provide the optional $Ac=b$ membership calculation.
- The verification module checks selected outputs only; it does not independently validate every displayed result.
- Automated tests exercise backend functions, not full desktop/browser navigation, JavaScript interaction, or visual plot rendering.
- The project records Python 3.12 as tested. Python 3.11 is the intended minimum but has not been confirmed by a test run.
- No open-source license has been added yet. Public visibility does not, by itself, grant reuse or redistribution rights.

See [Implementation Notes](docs/IMPLEMENTATION_NOTES.md) for the detailed scope.

---

<div align="center">

**Vector Space Explorer**

*An academic project built to make Linear Algebra easier to explore, understand, and visualize.*

[Repository](https://github.com/MrCheeku/Vector-Space-Explorer) · [Project Report](docs/PROJECT_REPORT.md) · [Issues](https://github.com/MrCheeku/Vector-Space-Explorer/issues)

</div>
