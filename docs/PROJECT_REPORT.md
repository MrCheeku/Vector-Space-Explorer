# Linear Algebra Project Report

## Vector Space Explorer

**Span, Linear Independence, Basis and Dimension in \(\mathbb{R}^2\) and \(\mathbb{R}^3\)**

**Course:** Linear Algebra  
**Group:** Group 6  
**Members:** Anus Faisal, Akmal, Amna  
**Language:** Python 3.12 (recorded as tested); Python 3.11 intended but not tested  
**Interfaces:** Desktop (PySide6), browser (Streamlit), and static web preview (HTML/JavaScript)  
**Date:** December 2026

---

## Contents

1. Introduction and objectives
2. Technology stack
3. Project structure
4. How the application works
5. Mathematical background
6. Algorithms and functions
7. Worked example
8. Special cases and error handling
9. Verification with NumPy and SymPy
10. Testing
11. Running the project and viewing it online
12. Limitations and future work
13. Conclusion

## 1. Introduction

Vector Space Explorer is a mathematical software tool that answers four core questions about a set of vectors in \(\mathbb{R}^2\) or \(\mathbb{R}^3\): what space do they span, are they linearly independent, which of them form a basis, and what is the dimension of the space they generate.

The tool does more than print answers: the Python interfaces show recorded row operations, explain key results and cross-check selected calculations with NumPy and SymPy. The project separates its own exact-arithmetic algorithms from the verification libraries and includes source code, unit tests and this report. The static HTML preview is a smaller, independent JavaScript implementation.

### 1.1 Objectives

- Implement Gaussian elimination, rank, pivot detection and cofactor determinants manually.
- Classify the span as the origin, a line, a plane or the whole space.
- Show intermediate row-reduction steps, not only the final answer.
- Cross-check selected results (rank, pivots, independence and square-matrix determinant) with NumPy and SymPy.
- Visualise the span in 2D and 3D.

## 2. Technology stack

| Technology | Used for | Role |
|---|---|---|
| Python 3.12 | Backend and application logic | Primary algorithms; Python 3.11 has not yet been tested |
| `fractions.Fraction` | Exact rational numbers | Avoids rounding during elimination |
| PySide6 | Desktop graphical interface | Displays results and controls |
| Streamlit | Browser version | Calls the same Python backend |
| Matplotlib | 2D and 3D plots | Draws computed vectors and spans |
| NumPy | Verification | Independent numerical check |
| SymPy | Verification | Independent exact check |
| `unittest` | Automated tests | Exercises required cases and selected edge cases |

## 3. Project structure

The mathematics is kept separate from the interface, so the same backend serves the desktop application, Streamlit browser app and test code.

| File | Responsibility |
|---|---|
| `backend.py` | Parsing, row reduction, determinant and mathematical analysis |
| `verification.py` | NumPy and SymPy cross-checks |
| `plotting.py` | Matplotlib drawing of vectors and spans |
| `main.py` | Desktop application with 10 sidebar sections |
| `web_app.py` | Streamlit browser application |
| `index.html` | Independent static JavaScript preview |
| `test_app.py` | Automated Python backend tests |
| `requirements.txt` | Browser and mathematical dependencies |
| `requirements-desktop.txt` | Browser dependencies plus PySide6 |
| `README.md`, `PROMPT.md` | Usage documentation and original project brief |

## 4. How the application works

The user enters one vector per line, chooses \(\mathbb{R}^2\) or \(\mathbb{R}^3\), and can optionally enter a vector \(b\). When Calculate is pressed, the program:

1. Parses and validates each line with `parse_vector`. Invalid input produces a clear message.
2. Builds a matrix whose columns are the input vectors.
3. Reduces the matrix with `rref`, recording each row operation.
4. Analyses the result: pivot columns, rank, span type, basis, dependence relations, determinant and optional system \(Ac=b\).
5. Displays the results in the selected interface and, in the Python applications, provides the selected NumPy/SymPy checks.

The desktop interface has ten sections. The Streamlit interface has eight tabs. Both Python interfaces use the separate verification module.

## 5. Mathematical background

The span is the set of all linear combinations of the input vectors. The rank of the matrix gives the dimension of this span.

For \(\mathbb{R}^3\):

| Rank | Span |
|---:|---|
| 0 | Only the origin |
| 1 | A line through the origin |
| 2 | A plane through the origin |
| 3 | All of \(\mathbb{R}^3\) |

For \(\mathbb{R}^2\), rank 2 means the whole plane. The rank cannot exceed the ambient dimension, so more vectors than the dimension are always linearly dependent.

A set of vectors is linearly independent exactly when every column is a pivot column. The basis is selected from the original input vectors at those pivot columns. The dimension of the span equals the rank.

## 6. Algorithms and functions

### 6.1 Gaussian elimination and RREF

For each column, the algorithm searches downward for a nonzero entry. If none exists, the column is free and the algorithm moves to the next column. Otherwise it:

1. Swaps rows when the nonzero entry is not already in the pivot row.
2. Scales the pivot row so the pivot equals 1.
3. Clears every other entry in the pivot column.
4. Records the matrix after each row operation.

Because values are represented as `Fraction` objects, elimination uses exact rational arithmetic rather than floating-point rounding.

### 6.2 Rank, basis and dependence relations

The pivot columns returned by RREF give the rank. The basis is taken from the original vectors at those columns, not the row-transformed matrix. Each free column gives a linear relation in terms of the pivot columns. This also identifies scalar-multiple and duplicate vectors.

### 6.3 Cofactor determinant and singular matrices

When the number of input vectors equals the selected dimension, the matrix is square and the determinant is calculated by cofactor expansion along the first row:

\[
\det(A)=\sum_j a_{1j}C_{1j}.
\]

A determinant of zero indicates a singular square matrix; its columns are linearly dependent.

### 6.4 Is \(b\) in the span?

The Python application row-reduces the augmented matrix \([A\mid b]\). If a pivot lands in the last column, the reduced system contains a row of the form \(0=\text{nonzero}\). The system is inconsistent and \(b\) is not in the span. Otherwise, \(b\) is a linear combination of the input vectors and the coefficients are displayed.

## 7. Worked example

Consider:

\[
v_1=(1,2),\qquad v_2=(2,4)
\]

in \(\mathbb{R}^2\), with \(b=(1,1)\).

The initial matrix and one row operation are:

\[
\begin{bmatrix}1&2\\2&4\end{bmatrix}
\xrightarrow{R_2\to R_2-2R_1}
\begin{bmatrix}1&2\\0&0\end{bmatrix}.
\]

The pivot column is 1. Therefore, the rank is 1 and the dimension of the span is 1. Column 2 is free, giving \(v_2=2v_1\), so the vectors are dependent. Their span is a line through the origin, and a basis is \(\{v_1\}\).

For \(b=(1,1)\), the augmented matrix reduces to a row \([0\;0\mid1]\), meaning \(0=1\). The system is inconsistent, so \((1,1)\) is not on the line.

## 8. Special cases and error handling

| Case | Expected behaviour |
|---|---|
| Zero vector(s) | A zero column has no pivot and is excluded from the basis; all-zero inputs give rank 0 and span \(\{0\}\) |
| Duplicate or scalar multiples | Free columns yield a dependence relation such as \(v_2=2v_1\) |
| More vectors than the dimension | Always dependent |
| Fewer vectors than the dimension | Cannot span the whole ambient space; the span may be \(\{0\}\), a line or a plane depending on rank |
| Singular square matrix | Determinant 0 |
| Inconsistent augmented system | Reported as \(b\) not being in the span |
| Empty or invalid input | A clear validation message is shown |
| Nearly dependent decimal values | The Python backend treats decimal inputs as exact fractions; NumPy may differ because its rank calculation uses floating-point tolerance |

## 9. Verification with NumPy and SymPy

`verification.py` is separate from the main algorithms and does not replace them. It displays comparisons for rank, dimension, independence, pivot columns and, for square matrices, determinant.

The returned `VERIFIED` flag checks that NumPy and SymPy ranks match the backend rank, that SymPy pivot columns match the backend pivots, and that the SymPy determinant matches the backend determinant for a square matrix. The displayed NumPy determinant is **not** included in that Boolean flag. Basis vectors, dependence relations, span wording, plots and the optional \(Ac=b\) solution are not independently verified by this module.

Therefore, `VERIFIED` means that the implemented cross-checks agree; it does not mean that every displayed result has been independently checked. NumPy uses floating-point arithmetic, so nearly dependent decimal inputs can produce a different numerical rank from exact fraction-based arithmetic.

## 10. Testing

The test suite is run with:

```bash
python -m unittest discover -v
```

It contains four unittest methods covering eight required matrix cases, selected consistent and inconsistent augmented systems, the plain-English meaning helper, invalid input, empty input and selected verification results.

The tests exercise Python functions. They do not automate desktop navigation, Streamlit page interaction, browser JavaScript behaviour or visual plot rendering. Those interface behaviours should be checked manually before a formal demonstration.

## 11. Running the project and viewing it online

### 11.1 Run locally

Desktop application:

```bash
pip install -r requirements-desktop.txt
python main.py
```

Streamlit browser application:

```bash
pip install -r requirements.txt
streamlit run web_app.py
```

Run tests:

```bash
python -m unittest discover -v
```

### 11.2 View the project online

Repository: [MrCheeku/Vector-Space-Explorer](https://github.com/MrCheeku/Vector-Space-Explorer).

For GitHub Pages, the repository root must contain `index.html`. In **Settings → Pages → Build and deployment**, set the source to **GitHub Actions**. The repository workflow runs the Python tests and static-preview syntax check, then deploys the static preview after both checks pass. The published URL is [https://mrcheeku.github.io/Vector-Space-Explorer/](https://mrcheeku.github.io/Vector-Space-Explorer/). GitHub Pages hosts the static JavaScript preview only; it does not run the Python desktop or Streamlit applications.

If starting from the supplied ZIP, upload the contents of its inner `vector_space_explorer` folder to the repository root, not the enclosing folder.

For the Python browser app, deploy `web_app.py` with Streamlit Community Cloud or another compatible Streamlit host and use `requirements.txt`. This file intentionally excludes PySide6.

## 12. Limitations and future work

- The Python backend supports \(\mathbb{R}^2\) and \(\mathbb{R}^3\), with at most 8 vectors. The static HTML preview currently accepts up to 6 vectors.
- The static HTML preview is a separate JavaScript implementation. It cross-checks rank using a determinant-of-minors method, not NumPy or SymPy, and does not include the optional \(b\)-in-the-span calculation available in the Python interfaces.
- The desktop application includes “Understand the Mathematics” notes on the Span, Linear Independence, Basis and Dimension views. The original prompt requested a note on every module; that full coverage is not currently implemented.
- Automated tests cover backend functions, not full desktop/browser UI workflows or visual plot rendering.
- Python 3.12 is the version recorded as tested. Python 3.11 is the intended minimum in the project instructions, but has not been tested in this submission.
- No open-source license has been selected or added.

Possible extensions include eigenvalues and diagonalisation, null-space and column-space views, and exporting solutions to PDF.

## 13. Conclusion

Vector Space Explorer demonstrates exact-arithmetic algorithms, row-reduction steps, plots and selected independent checks. Its documented limitations point to clear next steps.

**Group 6:** Anus Faisal, Akmal and Amna.
