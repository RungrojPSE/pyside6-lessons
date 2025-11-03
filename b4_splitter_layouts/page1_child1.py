from PySide6.QtWidgets import (
    QWidget, QFormLayout, QLineEdit, QPushButton, QComboBox, 
    QSpinBox, QDateEdit, QTextEdit, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QTableWidget, QTableWidgetItem, QHeaderView,
    QAbstractItemView, QProgressBar
)
from PySide6.QtCore import Qt, QDate, Signal, QTimer
from PySide6.QtGui import QFont


class Page1Child1Widget(QWidget):
    """Task Management Form Widget"""
    
    # Signals for task events
    task_added = Signal(dict)
    task_updated = Signal(dict)
    task_deleted = Signal(str)
    form_cancelled = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.tasks = []  # Store tasks locally
        self.selected_task_id = None
        self.setup_ui()
        self.setup_connections()
        self.load_sample_tasks()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)
        
        # Title
        title = QLabel("Task Management")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Separator line
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)
        
        # Create horizontal layout for form and table
        content_layout = QHBoxLayout()
        
        # Left side - Form
        form_widget = self.create_form_section()
        content_layout.addWidget(form_widget, 1)
        
        # Right side - Task table
        table_widget = self.create_table_section()
        content_layout.addWidget(table_widget, 2)
        
        main_layout.addLayout(content_layout)
    
    def create_form_section(self):
        """Create the task form section"""
        form_container = QWidget()
        form_layout = QVBoxLayout(form_container)
        
        # Form title
        form_title = QLabel("Task Details")
        form_title.setFont(QFont("Segoe UI", 12, QFont.Bold))
        form_layout.addWidget(form_title)
        
        # Form fields
        fields_layout = QFormLayout()
        fields_layout.setLabelAlignment(Qt.AlignRight)
        fields_layout.setVerticalSpacing(10)
        
        # Task name field
        self.task_name = QLineEdit()
        self.task_name.setPlaceholderText("Enter task name")
        self.task_name.setMinimumWidth(200)
        fields_layout.addRow("Task Name:", self.task_name)
        
        # Priority field
        self.priority = QComboBox()
        self.priority.addItems(["Low", "Medium", "High", "Critical"])
        self.priority.setCurrentText("Medium")
        fields_layout.addRow("Priority:", self.priority)
        
        # Status field
        self.status = QComboBox()
        self.status.addItems(["Not Started", "In Progress", "On Hold", "Completed"])
        fields_layout.addRow("Status:", self.status)
        
        # Assignee field
        self.assignee = QLineEdit()
        self.assignee.setPlaceholderText("Enter assignee name")
        fields_layout.addRow("Assignee:", self.assignee)
        
        # Due date field
        self.due_date = QDateEdit()
        self.due_date.setDate(QDate.currentDate().addDays(7))
        self.due_date.setCalendarPopup(True)
        self.due_date.setDisplayFormat("yyyy-MM-dd")
        fields_layout.addRow("Due Date:", self.due_date)
        
        # Estimated hours field
        self.estimated_hours = QSpinBox()
        self.estimated_hours.setRange(1, 1000)
        self.estimated_hours.setValue(8)
        self.estimated_hours.setSuffix(" hours")
        fields_layout.addRow("Estimated Hours:", self.estimated_hours)
        
        # Progress field
        progress_widget = QWidget()
        progress_layout = QHBoxLayout(progress_widget)
        progress_layout.setContentsMargins(0, 0, 0, 0)
        
        self.progress_spin = QSpinBox()
        self.progress_spin.setRange(0, 100)
        self.progress_spin.setValue(0)
        self.progress_spin.setSuffix("%")
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        
        progress_layout.addWidget(self.progress_spin)
        progress_layout.addWidget(self.progress_bar)
        fields_layout.addRow("Progress:", progress_widget)
        
        # Notes field
        self.notes = QTextEdit()
        self.notes.setMaximumHeight(80)
        self.notes.setPlaceholderText("Add any notes or comments...")
        fields_layout.addRow("Notes:", self.notes)
        
        form_layout.addLayout(fields_layout)
        form_layout.addStretch()
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.add_btn = QPushButton("Add Task")
        self.add_btn.setMinimumWidth(100)
        self.add_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QPushButton:disabled {
                background-color: #a19f9d;
            }
        """)
        
        self.update_btn = QPushButton("Update Task")
        self.update_btn.setMinimumWidth(100)
        self.update_btn.setEnabled(False)
        self.update_btn.setStyleSheet("""
            QPushButton {
                background-color: #107c10;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0e6e0e;
            }
            QPushButton:pressed {
                background-color: #0c5e0c;
            }
            QPushButton:disabled {
                background-color: #a19f9d;
            }
        """)
        
        self.delete_btn = QPushButton("Delete Task")
        self.delete_btn.setMinimumWidth(100)
        self.delete_btn.setEnabled(False)
        self.delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #d13438;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #b52e31;
            }
            QPushButton:pressed {
                background-color: #a2262a;
            }
            QPushButton:disabled {
                background-color: #a19f9d;
            }
        """)
        
        self.clear_btn = QPushButton("Clear Form")
        self.clear_btn.setMinimumWidth(100)
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #f3f2f1;
                color: #323130;
                border: 1px solid #8a8886;
                padding: 8px 16px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #edebe9;
            }
        """)
        
        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.update_btn)
        button_layout.addWidget(self.delete_btn)
        button_layout.addWidget(self.clear_btn)
        
        form_layout.addLayout(button_layout)
        
        return form_container
    
    def create_table_section(self):
        """Create the tasks table section"""
        table_container = QWidget()
        table_layout = QVBoxLayout(table_container)
        
        # Table title
        table_title = QLabel("Task List")
        table_title.setFont(QFont("Segoe UI", 12, QFont.Bold))
        table_layout.addWidget(table_title)
        
        # Tasks table
        self.tasks_table = QTableWidget()
        self.tasks_table.setColumnCount(6)
        self.tasks_table.setHorizontalHeaderLabels([
            "Task Name", "Priority", "Status", "Assignee", "Due Date", "Progress"
        ])
        
        # Table styling
        self.tasks_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tasks_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tasks_table.setAlternatingRowColors(True)
        
        # Set column widths
        header = self.tasks_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)  # Task Name
        header.setSectionResizeMode(1, QHeaderView.Fixed)    # Priority
        header.setSectionResizeMode(2, QHeaderView.Fixed)    # Status
        header.setSectionResizeMode(3, QHeaderView.Fixed)    # Assignee
        header.setSectionResizeMode(4, QHeaderView.Fixed)    # Due Date
        header.setSectionResizeMode(5, QHeaderView.Fixed)    # Progress
        
        self.tasks_table.setColumnWidth(1, 80)   # Priority
        self.tasks_table.setColumnWidth(2, 100)  # Status
        self.tasks_table.setColumnWidth(3, 120)  # Assignee
        self.tasks_table.setColumnWidth(4, 100)  # Due Date
        self.tasks_table.setColumnWidth(5, 80)   # Progress
        
        table_layout.addWidget(self.tasks_table)
        
        return table_container
    
    def setup_connections(self):
        """Setup signal connections"""
        self.add_btn.clicked.connect(self.add_task)
        self.update_btn.clicked.connect(self.update_task)
        self.delete_btn.clicked.connect(self.delete_task)
        self.clear_btn.clicked.connect(self.clear_form)
        
        # Progress sync
        self.progress_spin.valueChanged.connect(self.progress_bar.setValue)
        
        # Table selection
        self.tasks_table.itemSelectionChanged.connect(self.on_task_selected)
        
        # Form validation
        self.task_name.textChanged.connect(self.validate_form)
        self.assignee.textChanged.connect(self.validate_form)
        
        # Initial validation
        self.validate_form()
    
    def validate_form(self):
        """Validate form and enable/disable buttons"""
        is_valid = (
            len(self.task_name.text().strip()) > 0 and
            len(self.assignee.text().strip()) > 0
        )
        self.add_btn.setEnabled(is_valid)
    
    def add_task(self):
        """Add new task"""
        if not self.task_name.text().strip():
            return
        
        task_data = self.get_form_data()
        task_data['id'] = f"task_{len(self.tasks) + 1}"
        
        self.tasks.append(task_data)
        self.refresh_table()
        self.clear_form()
        self.task_added.emit(task_data)
    
    def update_task(self):
        """Update selected task"""
        if not self.selected_task_id:
            return
        
        task_data = self.get_form_data()
        task_data['id'] = self.selected_task_id
        
        # Find and update task
        for i, task in enumerate(self.tasks):
            if task['id'] == self.selected_task_id:
                self.tasks[i] = task_data
                break
        
        self.refresh_table()
        self.clear_form()
        self.task_updated.emit(task_data)
    
    def delete_task(self):
        """Delete selected task"""
        if not self.selected_task_id:
            return
        
        # Remove task
        self.tasks = [task for task in self.tasks if task['id'] != self.selected_task_id]
        
        self.refresh_table()
        self.clear_form()
        self.task_deleted.emit(self.selected_task_id)
        self.selected_task_id = None
    
    def on_task_selected(self):
        """Handle task selection in table"""
        current_row = self.tasks_table.currentRow()
        if current_row >= 0 and current_row < len(self.tasks):
            task = self.tasks[current_row]
            self.selected_task_id = task['id']
            self.load_task_to_form(task)
            self.update_btn.setEnabled(True)
            self.delete_btn.setEnabled(True)
        else:
            self.selected_task_id = None
            self.update_btn.setEnabled(False)
            self.delete_btn.setEnabled(False)
    
    def load_task_to_form(self, task):
        """Load task data to form"""
        self.task_name.setText(task['task_name'])
        self.priority.setCurrentText(task['priority'])
        self.status.setCurrentText(task['status'])
        self.assignee.setText(task['assignee'])
        self.due_date.setDate(QDate.fromString(task['due_date'], Qt.ISODate))
        self.estimated_hours.setValue(task['estimated_hours'])
        self.progress_spin.setValue(task['progress'])
        self.notes.setPlainText(task['notes'])
    
    def get_form_data(self):
        """Get form data as dictionary"""
        return {
            'task_name': self.task_name.text().strip(),
            'priority': self.priority.currentText(),
            'status': self.status.currentText(),
            'assignee': self.assignee.text().strip(),
            'due_date': self.due_date.date().toString(Qt.ISODate),
            'estimated_hours': self.estimated_hours.value(),
            'progress': self.progress_spin.value(),
            'notes': self.notes.toPlainText().strip()
        }
    
    def clear_form(self):
        """Clear form fields"""
        self.task_name.clear()
        self.priority.setCurrentText("Medium")
        self.status.setCurrentText("Not Started")
        self.assignee.clear()
        self.due_date.setDate(QDate.currentDate().addDays(7))
        self.estimated_hours.setValue(8)
        self.progress_spin.setValue(0)
        self.notes.clear()
        
        self.selected_task_id = None
        self.update_btn.setEnabled(False)
        self.delete_btn.setEnabled(False)
    
    def refresh_table(self):
        """Refresh the tasks table"""
        self.tasks_table.setRowCount(len(self.tasks))
        
        for row, task in enumerate(self.tasks):
            self.tasks_table.setItem(row, 0, QTableWidgetItem(task['task_name']))
            self.tasks_table.setItem(row, 1, QTableWidgetItem(task['priority']))
            self.tasks_table.setItem(row, 2, QTableWidgetItem(task['status']))
            self.tasks_table.setItem(row, 3, QTableWidgetItem(task['assignee']))
            self.tasks_table.setItem(row, 4, QTableWidgetItem(task['due_date']))
            self.tasks_table.setItem(row, 5, QTableWidgetItem(f"{task['progress']}%"))
        
        # Clear selection
        self.tasks_table.clearSelection()
    
    def load_sample_tasks(self):
        """Load some sample tasks"""
        sample_tasks = [
            {
                'id': 'task_1',
                'task_name': 'Setup Project Structure',
                'priority': 'High',
                'status': 'Completed',
                'assignee': 'John Doe',
                'due_date': QDate.currentDate().addDays(-2).toString(Qt.ISODate),
                'estimated_hours': 4,
                'progress': 100,
                'notes': 'Initial project setup completed successfully'
            },
            {
                'id': 'task_2',
                'task_name': 'Design User Interface',
                'priority': 'Medium',
                'status': 'In Progress',
                'assignee': 'Jane Smith',
                'due_date': QDate.currentDate().addDays(3).toString(Qt.ISODate),
                'estimated_hours': 16,
                'progress': 65,
                'notes': 'Working on main dashboard layout'
            },
            {
                'id': 'task_3',
                'task_name': 'Database Integration',
                'priority': 'High',
                'status': 'Not Started',
                'assignee': 'Mike Johnson',
                'due_date': QDate.currentDate().addDays(10).toString(Qt.ISODate),
                'estimated_hours': 20,
                'progress': 0,
                'notes': 'Need to finalize database schema first'
            }
        ]
        
        self.tasks.extend(sample_tasks)
        self.refresh_table()
