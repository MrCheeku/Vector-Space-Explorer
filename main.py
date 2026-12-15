import sys
from PySide6.QtWidgets import *
from PySide6.QtGui import QFont
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from backend import analyse, parse_vector, fmt, meaning
from verification import verify
from plotting import draw_span

PAGES = ["Dashboard", "Vector Input", "Span", "Linear Independence", "Basis", "Dimension",
         "Visualization", "Step-by-Step", "Verification", "Project Information"]
LEARN = {"Span": "The span is the set of all linear combinations of the vectors.",
         "Linear Independence": "Independent means only c1=...=cn=0 solves c1v1+...+cnvn=0.",
         "Basis": "A basis is an independent set that spans the space.",
         "Dimension": "Dimension is the number of vectors in a basis; here it equals the rank."}
EXAMPLES = [(2, "1, 2\n2, 4", "1, 1"), (3, "1, 0, 0\n0, 1, 0", "2, 3, 0"),
            (3, "1, 0, 0\n0, 1, 0\n0, 0, 1", ""), (2, "1, 0\n0, 1\n1, 1", "")]
STYLE = """QWidget{background:#081226;color:white;font-size:14px}
QListWidget,QTextEdit,QPlainTextEdit,QLineEdit,QComboBox{background:#102247;border:1px solid #27447a;border-radius:8px;padding:6px}
QListWidget::item{padding:9px}QListWidget::item:selected{background:#1b3a70;color:#38e1ff}
QPushButton{background:#1b3a70;border:1px solid #38e1ff;border-radius:8px;padding:8px}"""


def vec(v):
    return "(" + ", ".join(map(str, v)) + ")"


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vector Space Explorer")
        self.resize(1000, 680)
        self.result, self.step, self.example, self.recent = None, 0, 0, []
        self.nav, self.stack, self.views = QListWidget(), QStackedWidget(), {}
        self.nav.addItems(PAGES)
        self.nav.setFixedWidth(200)
        for name in PAGES:
            page = QWidget()
            box = QVBoxLayout(page)
            title = QLabel(name)
            title.setStyleSheet("font-size:22px;color:#38e1ff")
            box.addWidget(title)
            if name == "Vector Input":
                self.build_input(box)
            elif name == "Visualization":
                self.figure = Figure(facecolor="white")
                self.canvas = FigureCanvasQTAgg(self.figure)
                box.addWidget(NavigationToolbar2QT(self.canvas, self))
                box.addWidget(self.canvas, 1)
            else:
                view = self.views[name] = QTextEdit(readOnly=True)
                view.setFont(QFont("Consolas", 11))
                box.addWidget(view, 1)
            if name == "Step-by-Step":
                row = QHBoxLayout()
                for text, d in (("Previous", -1), ("Next", 1)):
                    button = QPushButton(text)
                    button.clicked.connect(lambda _, d=d: self.move_step(d))
                    row.addWidget(button)
                box.addLayout(row)
            self.stack.addWidget(page)
        root = QWidget()
        layout = QHBoxLayout(root)
        layout.addWidget(self.nav)
        layout.addWidget(self.stack, 1)
        self.setCentralWidget(root)
        self.nav.currentRowChanged.connect(self.stack.setCurrentIndex)
        self.nav.setCurrentRow(1)
        self.load_example()
        self.calculate(go=False)

    def build_input(self, box):
        self.dim = QComboBox()
        self.dim.addItems(["R2", "R3"])
        self.editor = QPlainTextEdit()
        self.target = QLineEdit(placeholderText="Optional vector b: is b in the span?")
        self.message = QLabel()
        self.message.setWordWrap(True)
        for w in (self.dim, QLabel("One vector per line (add, edit or delete lines):"),
                  self.editor, self.target):
            box.addWidget(w)
        for text, action in (("Calculate", self.calculate), ("Load next example", self.load_example),
                             ("Clear", self.clear)):
            button = QPushButton(text)
            button.clicked.connect(lambda _, a=action: a())
            box.addWidget(button)
        box.addWidget(self.message)

    def load_example(self):
        d, text, b = EXAMPLES[self.example % len(EXAMPLES)]
        self.example += 1
        self.dim.setCurrentIndex(d - 2)
        self.editor.setPlainText(text)
        self.target.setText(b)

    def clear(self):
        self.editor.clear()
        self.target.clear()
        self.result = None
        self.refresh()

    def calculate(self, go=True):
        try:
            d = self.dim.currentIndex() + 2
            vs = [parse_vector(s, d) for s in self.editor.toPlainText().splitlines() if s.strip()]
            b = parse_vector(self.target.text(), d) if self.target.text().strip() else None
            self.result = analyse(vs, d, b)
            self.step = 0
            self.recent = [f"{', '.join(map(vec, vs))}: rank {self.result['rank']}"] + self.recent[:4]
            self.message.setText("Calculated. Open any section on the left.")
            self.refresh()
            if go:
                self.nav.setCurrentRow(7)
        except ValueError as error:
            self.result = None
            self.message.setText(str(error))
            self.refresh()

    def refresh(self):
        for view in self.views.values():
            view.setPlainText("Enter valid vectors on the Vector Input page.")
        self.views["Project Information"].setPlainText(
            "VECTOR SPACE EXPLORER\nSpan | Linear Independence | Basis | Dimension\n\nGroup 6\n"
            "Anus Faisal\nAkmal\nAmna\n\nLinear Algebra academic project.\n"
            "Python, PySide6, NumPy, SymPy, Matplotlib.")
        self.views["Dashboard"].setPlainText(
            "Welcome to Vector Space Explorer\nGroup 6: Anus Faisal, Akmal, Amna\n\n"
            "Start at Vector Input.\n\nRecent calculations:\n" + "\n".join(self.recent))
        self.figure.clear()
        r = self.result
        if r:
            inputs = "\n".join(f"v{i+1} = {vec(v)}" for i, v in enumerate(r["vectors"]))
            basis = "\n".join(f"v{p+1} = {vec(r['vectors'][p])}" for p in r["pivots"]) or "Empty set"
            pivots = ", ".join(str(p+1) for p in r["pivots"]) or "none"
            status = "INDEPENDENT" if r["independent"] else "DEPENDENT"
            why = ("Every column has a pivot: only the trivial solution." if r["independent"] else
                   "Free variables give non-trivial solutions:\n" + "\n".join(r["relations"]))
            echelon = f"Matrix:\n{fmt(r['A'])}\n\nReduced row echelon form:\n{fmt(r['R'])}\nPivot columns: {pivots}"
            body = {"Span": f"{r['span']}\nRank and dimension: {r['rank']}\n{meaning(r)}\n\nBasis of the span:\n{basis}",
                    "Linear Independence": f"{status}\n\n{echelon}\n\n{why}",
                    "Basis": f"{echelon}\n\nBasis (original vectors at pivot columns):\n{basis}",
                    "Dimension": f"{echelon}\n\nRank = dimension = {r['rank']} (maximum {r['dim']})\n{r['span']}\n{meaning(r)}"}
            for name, text in body.items():
                self.views[name].setPlainText(f"{inputs}\n\n{text}\n\nUnderstand the Mathematics:\n{LEARN[name]}")
            self.make_steps(inputs, status, why, pivots)
            self.show_verification()
            self.plot()
        else:
            self.pages = []
        self.canvas.draw_idle()

    def make_steps(self, inputs, status, why, pivots):
        r = self.result
        self.pages = [f"Problem: find span, independence, basis and dimension.\n\n{inputs}\n\n"
                      f"Each vector is a column.\nInitial matrix:\n{fmt(r['A'])}"]
        before = r["A"]
        for op, after in r["steps"]:
            self.pages.append(f"{op}\nAn elementary row operation keeps the solutions unchanged.\n\n"
                              f"Before:\n{fmt(before)}\n\nAfter:\n{fmt(after)}")
            before = after
        if r["det"] is not None:
            self.pages.append("Cofactor expansion\n" + "\n".join(r["cofactors"]) +
                              f"\ndeterminant = {r['det']}" + ("  (singular matrix)" if r["det"] == 0 else ""))
        s = r["system"]
        if s:
            before = s["aug"]
            for op, after in s["steps"]:
                self.pages.append(f"Solving Ac = b\n{op}\n\nBefore:\n{fmt(before)}\n\nAfter:\n{fmt(after)}")
                before = after
            if not s["consistent"]:
                text = "INCONSISTENT system: a row reads 0 = 1, so b is not in the span."
            else:
                kind = "Unique solution" if s["unique"] else "Infinitely many solutions; one is"
                text = f"b is in the span. {kind}: c = {vec(s['solution'])}"
            self.pages.append(text)
        self.pages.append(f"Final answer\nPivot columns: {pivots}\nRank = {r['rank']}\n{status}\n{why}\nSpan: {r['span']}")
        self.move_step(0)

    def move_step(self, d):
        if getattr(self, "pages", None):
            self.step = max(0, min(len(self.pages) - 1, self.step + d))
            self.views["Step-by-Step"].setPlainText(
                f"Step {self.step+1} of {len(self.pages)}\n\n{self.pages[self.step]}")

    def show_verification(self):
        rows, ok = verify(self.result)
        text = "\n".join(f"{a}\n   Ours: {b}   NumPy: {c}   SymPy: {d}" for a, b, c, d in rows)
        text += "\n\nVERIFIED" if ok else ("\n\nWARNING: results differ. NumPy rounds with a tolerance, "
                                           "so nearly dependent vectors can differ from exact arithmetic.")
        self.views["Verification"].setPlainText(text)

    def plot(self):
        draw_span(self.figure, self.result)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    window = Window()
    window.show()
    sys.exit(app.exec())
