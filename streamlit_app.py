""""Streamlit entry point: run with `streamlit run streamlit_app.py`."""

import streamlit as st

from backend import analyse, parse_vector, fmt, meaning
from verification import verify
from streamlit_plotting import build_span_figure


EXAMPLES = {
    "Dependent pair in R2": (2, "1, 2\\n2, 4", "1, 1"),
    "Plane in R3": (3, "1, 0, 0\\n0, 1, 0", "2, 3, 0"),
    "Standard basis of R3": (3, "1, 0, 0\\n0, 1, 0\\n0, 0, 1", ""),
    "Three vectors in R2": (2, "1, 0\\n0, 1\\n1, 1", ""),
}


def format_vector(vector):
    """Return a readable representation of an exact-rational vector."""
    return "(" + ", ".join(map(str, vector)) + ")"


st.set_page_config(page_title="Vector Space Explorer", layout="wide")
st.title("Vector Space Explorer")
st.caption(
    "Span | Linear Independence | Basis | Dimension. "
    "Group 6: Anus Faisal, Akmal, Amna"
)

example_name = st.sidebar.selectbox("Load an example", list(EXAMPLES))
dimension, default_vectors, default_target = EXAMPLES[example_name]
st.sidebar.write(f"Space: R{dimension}")

vectors_text = st.text_area(
    "Vectors, one per line",
    default_vectors,
    key="vectors_" + example_name,
    height=140,
)
target_text = st.text_input(
    "Optional vector b (is b in the span?)",
    default_target,
    key="target_" + example_name,
)

try:
    vectors = [
        parse_vector(line, dimension)
        for line in vectors_text.splitlines()
        if line.strip()
    ]
    target = parse_vector(target_text, dimension) if target_text.strip() else None
    result = analyse(vectors, dimension, target)
except ValueError as error:
    st.error(str(error))
    st.stop()

tabs = st.tabs(
    [
        "Span",
        "Independence",
        "Basis",
        "Dimension",
        "Visualization",
        "Steps",
        "Verification",
        "About",
    ]
)

with tabs[0]:
    st.subheader(result["span"])
    st.write(f"Rank and dimension: {result['rank']}. {meaning(result)}")

with tabs[1]:
    if result["independent"]:
        st.success("Independent")
        st.write("Every vector contributes a distinct direction.")
        st.write("Dependence relations: none")
    else:
        st.warning("Dependent")
        st.write("At least one vector is a combination of the others.")
        st.write("Dependence relations: " + "; ".join(result["relations"]))

with tabs[2]:
    st.write("Basis (original vectors at pivot columns):")
    basis_text = ", ".join(
        f"v{pivot + 1} = {format_vector(result['vectors'][pivot])}"
        for pivot in result["pivots"]
    )
    st.write(basis_text or "Empty set")

with tabs[3]:
    st.code(
        f"Matrix:\\n{fmt(result['A'])}\\n\\n"
        f"RREF:\\n{fmt(result['R'])}"
    )
    pivot_columns = [pivot + 1 for pivot in result["pivots"]]
    st.write(
        f"Pivot columns: {pivot_columns}. "
        f"Rank = dimension = {result['rank']} (maximum {dimension})."
    )

with tabs[4]:
    st.caption(
        "Interactive vector-space view. Drag to rotate in 3D, scroll to zoom, "
        "and use the plot controls to pan or reset the camera."
    )
    st.plotly_chart(
        build_span_figure(result),
        use_container_width=True,
        theme="streamlit",
        config={"displaylogo": False, "scrollZoom": True, "responsive": True},
    )

with tabs[5]:
    st.code("Initial matrix:\\n" + fmt(result["A"]))
    for operation, matrix in result["steps"]:
        st.code(operation + "\\n" + fmt(matrix))
    if result["det"] is not None:
        st.code(
            "Cofactor expansion\\n"
            + "\\n".join(result["cofactors"])
            + f"\\ndeterminant = {result['det']}"
        )
    system = result["system"]
    if system:
        st.write("Is b in the span? Solve Ac = b:")
        for operation, matrix in system["steps"]:
            st.code(operation + "\\n" + fmt(matrix))
        if system["consistent"]:
            st.success(
                f"b is in the span: c = {format_vector(system['solution'])}"
            )
        else:
            st.error("Inconsistent: b is not in the span.")

with tabs[6]:
    rows, verified = verify(result)
    st.table(
        {
            "Check": [row[0] for row in rows],
            "Ours": [str(row[1]) for row in rows],
            "NumPy": [str(row[2]) for row in rows],
            "SymPy": [str(row[3]) for row in rows],
        }
    )
    if verified:
        st.success("VERIFIED")
    else:
        st.warning(
            "Results differ. NumPy uses floating-point tolerance, while "
            "the project backend uses exact rational arithmetic."
        )

with tabs[7]:
    st.write(
        "Vector Space Explorer is a Linear Algebra academic project. "
        "It explores span, linear independence, basis, dimension, "
        "exact-rational calculations, and vector visualizations."
    )
    st.write("Group 6: Anus Faisal, Akmal, Amna.")
