from PySide6.QtWidgets import QFileDialog, QMessageBox, QMdiSubWindow
from entities.navigation_ent import NavigationNode
from views.qmdisubwindow_compounds import CompoundsView
from views.qmdisubwindow_properties import PropertiesView
from views.qmdisubwindow_test import TestView


navigation_nodes = [
    NavigationNode(
        id="A1",
        title="Properties",
        icon=":/ui-icons/assets/icons/open.svg",
        view=PropertiesView,
    ),
    NavigationNode(
        id="A2",
        title="Compounds",
        icon=":/ui-icons/assets/icons/open.svg",
        view=CompoundsView,
        children=[
            NavigationNode(
                id="B1",
                title="Test View",
                view=TestView
            )
        ]
    ),
]


class MainController:
    """Handles syncing between the Pydantic model and the UI view."""

    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Set up navigation tree
        self.view.populate_tree(navigation_nodes)
        
        # Connect tree selection to open views
        self.view.tree.itemClicked.connect(self.on_tree_item_clicked)

        # Connect menu actions for save/load
        self.view.save_action.triggered.connect(self.save_data)
        self.view.open_action.triggered.connect(self.load_data)

    def on_tree_item_clicked(self, item, column):
        """Handle tree item clicks to open corresponding views"""
        # Find the navigation node for this item
        node = self.find_node_by_title(item.text(0), navigation_nodes)
        if node and node.view:
            self.open_view(node)

    def find_node_by_title(self, title, nodes):
        """Recursively find a navigation node by title"""
        for node in nodes:
            if node.title == title:
                return node
            found = self.find_node_by_title(title, node.children)
            if found:
                return found
        return None

    def open_view(self, node):
        """Open a view based on the navigation node"""
        try:
            # Prevent opening duplicate tabs: check for existing subwindows with objectName == node.id
            for sw in self.view.mdi_area.subWindowList():
                try:
                    if sw.objectName() == node.id:
                        # bring to front
                        self.view.mdi_area.setActiveSubWindow(sw)
                        return
                except Exception:
                    continue

            if node.view == PropertiesView:
                # Load sample property definitions
                from views.qmdisubwindow_properties import sample_properties
                properties = sample_properties()
                view_instance = PropertiesView(properties)
                # For regular widgets, wrap in a subwindow
                subwindow = self.view.mdi_area.addSubWindow(view_instance)
                subwindow.setObjectName(node.id)
                view_instance.show()
                
            elif node.view == CompoundsView:
                # Load compounds from database
                compounds = self.model.get_compounds()
                view_instance = CompoundsView(compounds, self.model.context, self.model)
                # CompoundsView is already a QMdiSubWindow, so we add it directly
                view_instance.setObjectName(node.id)
                self.view.mdi_area.addSubWindow(view_instance)
                view_instance.show()
                
                # Connect signals
                try:
                    if hasattr(view_instance, "compound_selected"):
                        view_instance.compound_selected.connect(self.on_compound_selected)
                except Exception:
                    pass
                    
            elif node.view == TestView:
                view_instance = TestView()
                # For regular widgets, wrap in a subwindow
                subwindow = self.view.mdi_area.addSubWindow(view_instance)
                subwindow.setObjectName(node.id)
                view_instance.show()
            else:
                return
                
        except Exception as e:
            QMessageBox.critical(self.view, "Error", f"Failed to open view: {e}")

    def save_data(self):
        try:
            # Ask file name
            file_path, _ = QFileDialog.getSaveFileName(
                self.view, "Save Context", "context.json", "JSON Files (*.json)"
            )
            if file_path:
                self.model.to_json(file_path)
                QMessageBox.information(self.view, "Success", f"Context saved to {file_path}")

        except Exception as e:
            QMessageBox.critical(self.view, "Error", f"Failed to save: {e}")

    def on_compound_selected(self, compound):
        """Handle compound selection signals from subviews."""
        try:
            # Ensure model context has the selection (views already append to context, this is a safeguard)
            ctx = getattr(self.model, "context", None)
            if ctx is not None:
                found = False
                for sel in ctx.compound_selection:
                    if sel.compound.id == compound.id:
                        found = True
                        break
                if not found:
                    # Lazy import to create CompoundSelection if needed
                    from entities.context_ent import CompoundSelection
                    ctx.compound_selection.append(CompoundSelection(compound=compound))
        except Exception:
            # non-fatal
            pass

    def load_data(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self.view, "Load Context", "", "JSON Files (*.json)"
        )
        if not file_path:
            return

        try:
            context = self.model.from_json(file_path)
            QMessageBox.information(self.view, "Success", f"Context loaded from {file_path}")
            
            # Update any open compound views with new context
            subwindows = self.view.mdi_area.subWindowList()
            
            for subwindow in subwindows:
                # Check if the subwindow itself is a CompoundsView (since CompoundsView inherits from QMdiSubWindow)
                if isinstance(subwindow, CompoundsView):
                    # Update the context reference
                    subwindow.context = self.model.context
                    # Refresh both the selected table and status
                    subwindow.refresh_selected_table()
                    subwindow.update_status()
                else:
                    # Try getting the widget for other subwindow types
                    widget = subwindow.widget()
                    # Check if this is a CompoundsView (has the specific attributes we need)
                    if hasattr(widget, 'context') and hasattr(widget, 'refresh_selected_table'):
                        # Update the context reference
                        widget.context = self.model.context
                        # Refresh both the selected table and status
                        widget.refresh_selected_table()
                        widget.update_status()
                    
        except Exception as e:
            QMessageBox.critical(self.view, "Error", f"Failed to load: {e}")


