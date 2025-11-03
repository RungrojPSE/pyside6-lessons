from PySide6.QtWidgets import (
    QApplication, QGraphicsScene, QGraphicsView, QGraphicsRectItem
)
from PySide6.QtGui import QBrush, QPen
from PySide6.QtCore import Qt, QRectF
import sys

class DraggableNode(QGraphicsRectItem):
    def __init__(self, x, y, w=100, h=50, label="Node"):
        super().__init__(QRectF(0, 0, w, h))
        self.setBrush(QBrush(Qt.lightGray))
        self.setPen(QPen(Qt.black, 2))
        self.setFlag(QGraphicsRectItem.ItemIsMovable)   # make draggable
        self.setFlag(QGraphicsRectItem.ItemIsSelectable) # allow selection
        self.setToolTip(label)  # tooltip acts as simple label
        self.setPos(x, y)

app = QApplication(sys.argv)

scene = QGraphicsScene()
view = QGraphicsView(scene)
view.setRenderHint(view.renderHints())

# Add a couple of draggable nodes
scene.addItem(DraggableNode(0, 0, label="Start"))
scene.addItem(DraggableNode(200, 100, label="Process"))
scene.addItem(DraggableNode(400, 200, label="End"))

view.setWindowTitle("Flowchart Demo")
view.resize(600, 400)
view.show()

sys.exit(app.exec())
