from PySide6.QtWidgets import (
    QWidget, QFormLayout, QLineEdit, QPushButton, QComboBox, 
    QSpinBox, QDateEdit, QTextEdit, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QSlider
)
from PySide6.QtCore import Qt, QDate, Signal
from PySide6.QtGui import QFont


class Page2Widget(QWidget):
    """Project Settings Form Widget"""
    
    # Signals for form events
    project_created = Signal(dict)
    draft_saved = Signal(dict)
    form_cancelled = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.setup_connections()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Title
        title = QLabel("Project Settings")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Separator line
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)
        
        # Form layout
        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setFormAlignment(Qt.AlignHCenter)
        form_layout.setVerticalSpacing(12)
        
        # Project name field
        self.project_name = QLineEdit()
        self.project_name.setPlaceholderText("Enter project name")
        self.project_name.setMinimumWidth(300)
        form_layout.addRow("Project Name:", self.project_name)
        
        # Project type field
        self.project_type = QComboBox()
        self.project_type.addItems([
            "Select Project Type...",
            "Web Application",
            "Desktop Application", 
            "Mobile App",
            "API Service",
            "Library/Package",
            "Data Analysis",
            "Machine Learning",
            "DevOps/Infrastructure"
        ])
        self.project_type.setCurrentIndex(0)
        form_layout.addRow("Project Type:", self.project_type)
        
        # Priority level
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Low", "Medium", "High", "Critical"])
        self.priority_combo.setCurrentText("Medium")
        form_layout.addRow("Priority:", self.priority_combo)
        
        # Budget field with slider
        budget_widget = QWidget()
        budget_layout = QHBoxLayout(budget_widget)
        budget_layout.setContentsMargins(0, 0, 0, 0)
        
        self.budget_spin = QSpinBox()
        self.budget_spin.setRange(1000, 10000000)
        self.budget_spin.setValue(50000)
        self.budget_spin.setSuffix(" USD")
        self.budget_spin.setMinimumWidth(120)
        
        self.budget_slider = QSlider(Qt.Horizontal)
        self.budget_slider.setRange(1000, 1000000)
        self.budget_slider.setValue(50000)
        
        budget_layout.addWidget(self.budget_spin)
        budget_layout.addWidget(self.budget_slider)
        form_layout.addRow("Budget:", budget_widget)
        
        # Start date field
        self.start_date = QDateEdit()
        self.start_date.setDate(QDate.currentDate())
        self.start_date.setCalendarPopup(True)
        self.start_date.setDisplayFormat("yyyy-MM-dd")
        form_layout.addRow("Start Date:", self.start_date)
        
        # End date field
        self.end_date = QDateEdit()
        self.end_date.setDate(QDate.currentDate().addMonths(6))
        self.end_date.setCalendarPopup(True)
        self.end_date.setDisplayFormat("yyyy-MM-dd")
        form_layout.addRow("End Date:", self.end_date)
        
        # Team size
        self.team_size = QSpinBox()
        self.team_size.setRange(1, 100)
        self.team_size.setValue(5)
        self.team_size.setSuffix(" members")
        form_layout.addRow("Team Size:", self.team_size)
        
        # Technology stack
        self.tech_stack = QLineEdit()
        self.tech_stack.setPlaceholderText("e.g., Python, React, PostgreSQL")
        form_layout.addRow("Tech Stack:", self.tech_stack)
        
        # Project description
        self.description = QTextEdit()
        self.description.setMaximumHeight(120)
        self.description.setPlaceholderText("Enter detailed project description, goals, and requirements...")
        form_layout.addRow("Description:", self.description)
        
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.create_btn = QPushButton("Create Project")
        self.create_btn.setMinimumWidth(130)
        self.create_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 10px 20px;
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
                color: #605e5c;
            }
        """)
        
        self.draft_btn = QPushButton("Save as Draft")
        self.draft_btn.setMinimumWidth(130)
        self.draft_btn.setStyleSheet("""
            QPushButton {
                background-color: #f3f2f1;
                color: #323130;
                border: 1px solid #8a8886;
                padding: 10px 20px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #edebe9;
            }
            QPushButton:pressed {
                background-color: #e1dfdd;
            }
        """)
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.setMinimumWidth(100)
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #323130;
                border: 1px solid #8a8886;
                padding: 10px 20px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #f3f2f1;
            }
            QPushButton:pressed {
                background-color: #edebe9;
            }
        """)
        
        button_layout.addWidget(self.create_btn)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.draft_btn)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.cancel_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
    
    def setup_connections(self):
        """Setup signal connections"""
        self.create_btn.clicked.connect(self.create_project)
        self.draft_btn.clicked.connect(self.save_draft)
        self.cancel_btn.clicked.connect(self.cancel_form)
        
        # Budget slider and spinbox sync
        self.budget_slider.valueChanged.connect(self.budget_spin.setValue)
        self.budget_spin.valueChanged.connect(self.budget_slider.setValue)
        
        # Form validation
        self.project_name.textChanged.connect(self.validate_form)
        self.project_type.currentTextChanged.connect(self.validate_form)
        self.start_date.dateChanged.connect(self.validate_dates)
        self.end_date.dateChanged.connect(self.validate_dates)
        
        # Initial validation
        self.validate_form()
    
    def validate_form(self):
        """Validate form fields and enable/disable create button"""
        is_valid = (
            len(self.project_name.text().strip()) > 0 and
            self.project_type.currentIndex() > 0 and
            self.end_date.date() > self.start_date.date()
        )
        self.create_btn.setEnabled(is_valid)
    
    def validate_dates(self):
        """Validate that end date is after start date"""
        if self.end_date.date() <= self.start_date.date():
            self.end_date.setDate(self.start_date.date().addMonths(1))
        self.validate_form()
    
    def create_project(self):
        """Create project and emit signal"""
        project_data = self.get_form_data()
        project_data['status'] = 'active'
        self.project_created.emit(project_data)
    
    def save_draft(self):
        """Save project as draft and emit signal"""
        project_data = self.get_form_data()
        project_data['status'] = 'draft'
        self.draft_saved.emit(project_data)
    
    def cancel_form(self):
        """Cancel form and emit signal"""
        self.form_cancelled.emit()
    
    def get_form_data(self):
        """Get all form data as dictionary"""
        return {
            'project_name': self.project_name.text().strip(),
            'project_type': self.project_type.currentText(),
            'priority': self.priority_combo.currentText(),
            'budget': self.budget_spin.value(),
            'start_date': self.start_date.date().toString(Qt.ISODate),
            'end_date': self.end_date.date().toString(Qt.ISODate),
            'team_size': self.team_size.value(),
            'tech_stack': self.tech_stack.text().strip(),
            'description': self.description.toPlainText().strip()
        }
    
    def clear_form(self):
        """Clear all form fields"""
        self.project_name.clear()
        self.project_type.setCurrentIndex(0)
        self.priority_combo.setCurrentText("Medium")
        self.budget_spin.setValue(50000)
        self.budget_slider.setValue(50000)
        self.start_date.setDate(QDate.currentDate())
        self.end_date.setDate(QDate.currentDate().addMonths(6))
        self.team_size.setValue(5)
        self.tech_stack.clear()
        self.description.clear()
