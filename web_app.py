"""Browser version: streamlit run web_app.py (reuses the same backend)."""
import streamlit as st
from matplotlib.figure import Figure
from backend import analyse, parse_vector, fmt, meaning
from verification import verify
from plotting import draw_span

EX = {"Dependent pair in R2": (2, "1, 2\n2, 4", "1, 1"), "Plane in R3": (3, "1, 0, 0\n0, 1, 0", "2, 3, 0"),
      "Standard basis of R3": (3, "1, 0, 0\n0, 1, 0\n0, 0, 1", ""), "Three vectors in R2": (2, "1, 0\n0, 1\n1, 1", "")}
st.set_page_config(page_title="Vector Space Explorer", layout="wide")
st.title("Vector Space Explorer")
st.caption("Span | Linear Independence | Basis | Dimension. Group 6: Anus Faisal, Akmal, Amna")
name = st.sidebar.selectbox("Load an example", list(EX))
dim, text, b_text = EX[name]
st.sidebar.write(f"Space: R{dim}")
vectors_text = st.text_area("Vectors, one per line", text, key="v" + name, height=140)
b_input = st.text_input("Optional vector b (is b in the span?)", b_text, key="b" + name)
try:
    vs = [parse_vector(s, dim) for s in vectors_text.splitlines() if s.strip()]
    r = analyse(vs, dim, parse_vector(b_input, dim) if b_input.strip() else None)
except ValueError as error:
    st.error(str(error))
    st.stop()
vec = lambda v: "(" + ", ".join(map(str, v)) + ")"
tabs = st.tabs(["Span", "Independence", "Basis", "Dimension", "Visualization", "Steps", "Verification", "About"])
with tabs[0]:
    st.subheader(r["span"]); st.write(f"Rank and dimension: {r['rank']}. {meaning(r)}")
with tabs[1]:
    (st.success if r["independent"] else st.warning)("Independent" if r["independent"] else "Dependent")
    st.write("Dependence relations: " + ("none" if r["independent"] else "; ".join(r["relations"])))
with tabs[2]:
    st.write("Basis (original vectors at pivot columns):")
    st.write(", ".join(f"v{p+1} = {vec(r['vectors'][p])}" for p in r["pivots"]) or "Empty set")
with tabs[3]:
    st.code(f"Matrix:\n{fmt(r['A'])}\n\nRREF:\n{fmt(r['R'])}")
    st.write(f"Pivot columns: {[p+1 for p in r['pivots']]}. Rank = dimension = {r['rank']} (maximum {dim}).")
with tabs[4]:
    fig = Figure(); draw_span(fig, r); st.pyplot(fig)
with tabs[5]:
    st.code("Initial matrix:\n" + fmt(r["A"]))
    for op, M in r["steps"]:
        st.code(op + "\n" + fmt(M))
    if r["det"] is not None:
        st.code("Cofactor expansion\n" + "\n".join(r["cofactors"]) + f"\ndeterminant = {r['det']}")
    s = r["system"]
    if s:
        st.write("Is b in the span? Solve Ac = b:")
        for op, M in s["steps"]:
            st.code(op + "\n" + fmt(M))
        st.error("Inconsistent: b is not in the span.") if not s["consistent"] else st.success(f"b is in the span: c = {vec(s['solution'])}")
with tabs[6]:
    rows, ok = verify(r)
    st.table({"Check": [x[0] for x in rows], "Ours": [str(x[1]) for x in rows],
              "NumPy": [str(x[2]) for x in rows], "SymPy": [str(x[3]) for x in rows]})
    st.success("VERIFIED") if ok else st.warning("Results differ: NumPy uses a floating-point tolerance.")
with tabs[7]:
    st.write("Vector Space Explorer. Group 6: Anus Faisal, Akmal, Amna. Linear Algebra academic project.")
