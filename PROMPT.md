# Original prompt used to build this project

> This file records the original build brief. It is not a claim that every requested detail was implemented. See [the implementation notes](docs/IMPLEMENTATION_NOTES.md) for confirmed differences and current limitations.

Act as a senior Python engineer, mathematician and UI designer. Build "Vector Space Explorer", a
Linear Algebra project (Group 6: Anus Faisal, Akmal, Amna) about span, linear independence, basis
and dimension in R2 and R3.

Requirements
- Implement the core algorithms yourself in Python (exact fractions): matrix construction, Gaussian
  elimination, RREF, pivots, rank, independence, basis (original vectors at pivot columns),
  dimension, span classification (origin, line, plane, whole space), cofactor determinant, and
  "is b in the span?" with inconsistent-system detection.
- Add a separate verification module that checks the results with NumPy and SymPy and shows
  VERIFIED or a warning. Verification must never replace the own algorithms.
- Show every row operation, not only the final answer, with Previous/Next navigation.
- Handle zero vectors, duplicates, scalar multiples, more or fewer vectors than the dimension,
  singular matrices, inconsistent systems, empty and invalid input without crashing.
- GUI with 10 sections (Dashboard, Vector Input, Span, Linear Independence, Basis, Dimension,
  Visualization, Step-by-Step, Verification, Project Information), dark navy and cyan theme,
  with an "Understand the Mathematics" note on each module.
- Correct 2D/3D Matplotlib plots (line, plane or whole space only when it is the real span).
- Provide a browser version, unit tests for 8 required cases, requirements.txt, README.md and a short
  report. Run everything and fix errors before delivering.
