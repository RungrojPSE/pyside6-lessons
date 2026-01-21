import sys
import numpy as np
import pyqtgraph as pg
from PySide6.QtWidgets import QApplication, QMainWindow, QToolBar, QVBoxLayout, QWidget
from PySide6.QtGui import QFont, QAction
from PySide6.QtCore import Qt

pg.setConfigOptions(antialias=True)

# -----------------------------
# Math Helpers
# -----------------------------
def ternary_to_xy(a, b, c):
    s = a + b + c
    if s == 0: return 0, 0
    a, b, c = a / s, b / s, c / s
    x = b + 0.5 * c
    y = (np.sqrt(3) / 2) * c
    return x, y

def xy_to_ternary(x, y):
    """Converts Cartesian back to Ternary"""
    c = y / (np.sqrt(3) / 2)
    b = x - 0.5 * c
    a = 1 - b - c
    return a, b, c

# -----------------------------
# Main Application Class
# -----------------------------
class TernaryWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ternary Chart with Drawing Tools")
        self.resize(800, 700)

        # State variables
        self.draw_mode = False
        self.snap_mode = False
        self.current_line = None
        self.start_point = None
        self.grid_step = 0.1

        # UI Setup
        self.init_ui()
        self.setup_plot()
        self.draw_base_elements()

    def init_ui(self):
        # Toolbar
        toolbar = QToolBar("Tools")
        self.addToolBar(toolbar)

        # Draw Line Toggle
        self.action_draw = QAction("Draw Line", self)
        self.action_draw.setCheckable(True)
        self.action_draw.triggered.connect(self.toggle_draw_mode)
        toolbar.addAction(self.action_draw)

        # Snap Grid Toggle
        self.action_snap = QAction("Snap to Grid", self)
        self.action_snap.setCheckable(True)
        self.action_snap.triggered.connect(self.toggle_snap_mode)
        toolbar.addAction(self.action_snap)

        # Clear Lines
        action_clear = QAction("Clear Lines", self)
        action_clear.triggered.connect(self.clear_lines)
        toolbar.addAction(action_clear)

        # Plot Widget
        self.plot_widget = pg.PlotWidget()
        self.setCentralWidget(self.plot_widget)

    def setup_plot(self):
        self.plot_widget.setAspectLocked(True)
        self.plot_widget.hideAxis('bottom')
        self.plot_widget.hideAxis('left')
        self.plot_widget.setBackground("w")
        self.plot_widget.setXRange(-0.05, 1.05)
        self.plot_widget.setYRange(-0.05, np.sqrt(3)/2 + 0.05)
        
        # Connect mouse events
        self.plot_widget.scene().sigMouseClicked.connect(self.on_mouse_click)
        self.plot_widget.scene().sigMouseMoved.connect(self.on_mouse_move)

    def draw_base_elements(self):
        # 1. Outer Triangle
        A = ternary_to_xy(1, 0, 0)
        B = ternary_to_xy(0, 1, 0)
        C = ternary_to_xy(0, 0, 1)
        x_tri = [A[0], B[0], C[0], A[0]]
        y_tri = [A[1], B[1], C[1], A[1]]
        self.plot_widget.plot(x_tri, y_tri, pen=pg.mkPen('k', width=2))

        # 2. Grid Lines
        pen = pg.mkPen((200, 200, 200), width=1, style=Qt.DashLine)
        vals = np.arange(self.grid_step, 1, self.grid_step)
        for v in vals:
            # A=const, B=const, C=const
            pts = [
                (ternary_to_xy(v, 0, 1-v), ternary_to_xy(v, 1-v, 0)),
                (ternary_to_xy(0, v, 1-v), ternary_to_xy(1-v, v, 0)),
                (ternary_to_xy(0, 1-v, v), ternary_to_xy(1-v, 0, v))
            ]
            for p1, p2 in pts:
                self.plot_widget.plot([p1[0], p2[0]], [p1[1], p2[1]], pen=pen)

        # 3. Labels
        font = QFont()
        font.setPointSize(12)
        labels = [("A", A, (0.5, 1.2)), ("B", B, (0.5, -0.2)), ("C", C, (0.5, -0.2))]
        for text, pos, anchor in labels:
            ti = pg.TextItem(text, color='k', anchor=anchor)
            ti.setFont(font)
            ti.setPos(pos[0], pos[1])
            self.plot_widget.addItem(ti)

    # -----------------------------
    # Tool Logic
    # -----------------------------
    def toggle_draw_mode(self, checked):
        self.draw_mode = checked
        if not checked:
            self.start_point = None
            if self.current_line:
                self.plot_widget.removeItem(self.current_line)
                self.current_line = None

    def toggle_snap_mode(self, checked):
        self.snap_mode = checked

    def clear_lines(self):
        # Remove all items that are PlotCurveItems but not the triangle/grid
        # Simple way: track lines in a list
        for item in self.plot_widget.listDataItems():
            # Keep the triangle and grid (we check if they are the lines we drew)
            if hasattr(item, 'is_user_line'):
                self.plot_widget.removeItem(item)

    def get_snapped_pos(self, scene_pos):
        # Convert scene to plot coords
        mouse_point = self.plot_widget.plotItem.vb.mapSceneToView(scene_pos)
        x, y = mouse_point.x(), mouse_point.y()

        if self.snap_mode:
            a, b, c = xy_to_ternary(x, y)
            # Round ternary components to nearest step
            a = round(a / self.grid_step) * self.grid_step
            b = round(b / self.grid_step) * self.grid_step
            c = 1.0 - a - b # Ensure sum is 1
            x, y = ternary_to_xy(a, b, c)
        
        return x, y

    def on_mouse_click(self, event):
        if not self.draw_mode or event.button() != Qt.LeftButton:
            return

        pos = self.get_snapped_pos(event.scenePos())

        if self.start_point is None:
            # Start a new line
            self.start_point = pos
            self.current_line = pg.PlotCurveItem([pos[0], pos[0]], [pos[1], pos[1]], 
                                                pen=pg.mkPen('r', width=2))
            self.current_line.is_user_line = True
            self.plot_widget.addItem(self.current_line)
        else:
            # Finish the line
            self.start_point = None
            self.current_line.setPen(pg.mkPen('b', width=2)) # Change color to blue when done
            self.current_line = None

    def on_mouse_move(self, scene_pos):
        if self.draw_mode and self.start_point is not None and self.current_line is not None:
            pos = self.get_snapped_pos(scene_pos)
            self.current_line.setData([self.start_point[0], pos[0]], 
                                      [self.start_point[1], pos[1]])

# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TernaryWindow()
    window.show()
    sys.exit(app.exec())