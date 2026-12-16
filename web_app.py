""""Browser version: streamlit run web_app.py (shared exact backend)."""
import streamlit as st
from backend import analyse, parse_vector, fmt, meaning
from verification import verify
from streamlit_plotting import build_span_figure

EX = {
    "Dependent pair in R2": (2, "1, 2\\n2, 4", "1, 1"),
    "Plane in R3": (3, "1, 0, 0\\n0, 1, 0", "2, 3, 0"),
    "Standard basis of R3": (3, "1, 0, 0\\n0, 1, 0\\n0, 0, 1", ""),
    "Three vectors in R2": (2, "1, 0\\n0, 1\\n1, 1", ""),
}
st.set_page_config(page_title="Vector Space Explorer", layout="wide")
st.title("Vector Space Explorer")
st.caption("Span | Linear Independence | Basis | Dimension. Group 6: Anus Faisal, Akmal, Amna")
name = st.sidebar.selectbox("Load an example", list(EX))
dim, default_text, default_b = EX[name]
st.sidebar.write(f"Space: R{dim}")
vectors_text = st.text_area("Vectors, one per line", default_text, key="v" + name, height=140)
b_input = st.text_input("Optional vector b (is b in the span?)", default_b, key="b" + name)
try:
    vectors = [parse_vector(line, dim) for line in vectors_text.splitlines() if line.strip()]
    target = parse_vector(b_input, dim) if b_input.strip() else None
    result = analyse(vectors, dim, target)
except ValueError as error:
    st.error(str(error))
    st.stop()

def vector_text(vector):
    return "(" + ", ".join(map(str, vector)) + ")"

tabs = st.tabs(["Span", "Independence", "Basis", "Dimension", "Visualization", "Steps", "Verification", "About"])
with tabs[0]:
    st.subheader(result["span"])
    st.write(f"Rank and dimension: {result['rank']}. {meaning(result)}")
with tabs[1]:
    if result["independent"]:
        st.success("Independent")
    else:
        st.warning("Dependent")
    st.write("Dependence relations: " + ("none" if result["independent"] else "; ".join(result["relations"])))
with tabs[2]:
    st.write("Basis (original vectors at pivot columns):")
    st.write(", ".join(f"v{p+1} = {vector_text(result['vectors'][p])}" for p in result["pivots"]) or "Empty set")
with tabs[3]:
    st.code(f"Matrix:\\n{fmt(result['A'])}\\n\\nRREF:\\n{fmt(result['R'])}")
    st.write(f"Pivot columns: {[p+1 for p in result['pivots']]}. Rank = dimension = {result['rank']} (maximum {dim}).")
with tabs[4]:
    st.caption("Drag to rotate the 3D scene, scroll to zoom, and use the plot toolbar to pan or reset the camera.")
    st.plotly_chart(build_span_figure(result), use_container_width=True, config={"displaylogo": False, "scrollZoom": True, "responsive": True})
with tabs[5]:
    st.code("Initial matrix:\\n" + fmt(result["A"]))
    for operation, matrix in result["steps"]:
        st.code(operation + "\\n" + fmt(matrix))
    if result["det"] is not None:
        st.code("Cofactor expansion\\n" + "\\n".join(result["cofactors"]) + f"\\ndeterminant = {result['det']}")
    system = result["system"]
    if system:
        st.write("Is b in the span? Solve Ac = b:")
        for operation, matrix in system["steps"]:
            st.code(operation + "\\n" + fmt(matrix))
        if system["consistent"]:
            st.success(f"b is in the span: c = {vector_text(system['solution'])}")
        else:
            st.error("Inconsistent: b is not in the span.")
with tabs[6]:
    rows, verified = verify(result)
    st.table({"Check": [x[0] for x in rows], "Ours": [str(x[1]) for x in rows], "NumPy": [str(x[2]) for x in rows], "SymPy": [str(x[3]) for x in rows]})
    if verified:
        st.success("VERIFIED")
    else:
        st.warning("Results differ: NumPy uses floating-point tolerance.")
with tabs[7]:
    st.write("Vector Space Explorer. Group 6: Anus Faisal, Akmal, Amna. Linear Algebra academic project.")
