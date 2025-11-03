import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineWidgets import QWebEngineView

# HTML content with vis-network
html = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Vis-Network Example</title>
  <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
  <style>
        html, body {
        height: 100%;
        margin: 0;
        padding: 0;
        }
        #mynetwork {
        width: 100%;
        height: 100%;
        border: 1px solid lightgray;
        }
  </style>
</head>
<body>
<div id="mynetwork"></div>
<script>
  var nodes = new vis.DataSet([
    { id: 1, label: 'Node 1' },
    { id: 2, label: 'Node 2' },
    { id: 3, label: 'Node 3' },
    { id: 4, label: 'Node 4' },
    { id: 5, label: 'Node 5' }
  ]);

  var edges = new vis.DataSet([
    { from: 1, to: 2 },
    { from: 1, to: 3 },
    { from: 2, to: 4 },
    { from: 2, to: 5 }
  ]);

  var container = document.getElementById('mynetwork');
  var data = { nodes: nodes, edges: edges };
  var options = {
    nodes: {
      shape: 'dot',
      size: 20,
      color: { background: '#97C2FC', border: '#2B7CE9' },
      font: { size: 14, color: '#343434' }
    },
    edges: {
      color: { color: '#848484' },
      width: 2,
      smooth: { type: 'dynamic' }
    },
    physics: {
      enabled: true,
      stabilization: { iterations: 200 }
    }
  };
  var network = new vis.Network(container, data, options);
</script>
</body>
</html>
"""

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vis-Network in PySide6")
        self.resize(800, 600)

        view = QWebEngineView()
        view.setHtml(html)  # Load the HTML content
        self.setCentralWidget(view)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
