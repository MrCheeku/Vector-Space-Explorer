# Implementation Notes and Known Limitations

This document distinguishes what the current source code implements from what the original project prompt requested. It is intended to keep the README and academic report accurate.

## Python calculation engine

`backend.py` is the primary calculation engine for the desktop and Streamlit applications. It uses `fractions.Fraction` for exact rational arithmetic and implements parsing, Gauss-Jordan elimination, RREF, pivot detection, rank, basis selection, dependence relations, span classification, cofactor determinants and the optional augmented system `A c = b`.

The Python backend accepts vectors in `R2` or `R3` and rejects more than 8 input vectors. A determinant is calculated only when the number of input vectors equals the selected dimension, making the input matrix square.

## What the verification status means

`verification.py` displays comparisons for rank, dimension, independence, pivot columns and (when the matrix is square) determinant.

The returned `VERIFIED` flag is narrower than the complete list of displayed values. In the current implementation it checks:

1. NumPy rank and SymPy rank agree with the backend rank.
2. SymPy pivot columns agree with the backend pivot columns.
3. For a square matrix, the SymPy determinant agrees with the backend determinant.

The NumPy determinant is displayed for reference but is **not** included in the Boolean `VERIFIED` condition. Basis vectors, dependence-relation strings, span wording, plots and the optional `A c = b` solution are not independently verified by this module. Therefore, `VERIFIED` should be read as “the implemented cross-checks agree,” not “every result has been proven correct.”

## Interface differences

| Interface | Implementation | Current scope difference |
|---|---|---|
| Desktop (`main.py`) | Python + PySide6 | 10 sidebar sections; optional `A c = b`; Previous/Next navigation through recorded operations |
| Browser (`web_app.py`) | Streamlit + shared Python backend | 8 tabs; optional `A c = b`; displays recorded row operations |
| Static (`index.html`) | Standalone JavaScript | Up to 6 vectors; no optional `A c = b` input; checks rank with a determinant-of-minors method rather than calling NumPy/SymPy |

The static preview does not execute the Python modules and should not be described as a full browser deployment of the desktop application.

## Learning notes

The desktop application includes an “Understand the Mathematics” note on the Span, Linear Independence, Basis and Dimension views. The original prompt requested a note on every module; that full coverage is not currently implemented. The Python browser interface also does not reproduce the desktop learning notes on every tab.

## Automated tests

`test_app.py` contains four unittest methods. They cover eight required matrix cases, selected consistent and inconsistent augmented systems, the meaning helper, invalid input, empty input and the verification result for the required cases.

The tests exercise Python functions. They do not automate PySide6 window navigation, Streamlit page interaction, browser JavaScript behaviour or visual plot rendering. Those should be checked manually before a formal demonstration.

## Python version

The project report records Python 3.12 as tested. Python 3.11 is stated as the intended minimum, but a test run on Python 3.11 has not been recorded.

## License status

No license file is included. Until the team chooses and adds a license, the public repository should be treated as available for viewing and review only, not as granting open-source reuse rights.
