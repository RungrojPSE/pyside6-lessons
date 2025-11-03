from PySide6.QtWidgets import (
    QWidget, QFormLayout, QLineEdit, QPushButton, QComboBox, 
    QSpinBox, QDateEdit, QCheckBox, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame
)
from PySide6.QtCore import Qt, QDate, Signal
from PySide6.QtGui import QFont


class Page1Widget(QWidget):
    """User Information Form Widget"""
    
    # Signals for form events
    form_saved = Signal(dict)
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
        title = QLabel("User Information")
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
        
        # Name field
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Enter your full name")
        self.name_edit.setMinimumWidth(250)
        form_layout.addRow("Name:", self.name_edit)
        
        # Email field
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Enter your email address")
        form_layout.addRow("Email:", self.email_edit)
        
        # Age field
        self.age_spin = QSpinBox()
        self.age_spin.setRange(1, 120)
        self.age_spin.setValue(25)
        self.age_spin.setSuffix(" years")
        form_layout.addRow("Age:", self.age_spin)
        
        # Country field
        self.country_combo = QComboBox()
        self.country_combo.addItems([
            "Select Country...", "USA", "Canada", "UK", "Germany", 
            "France", "Japan", "Australia", "Brazil", "India", "China"
        ])
        self.country_combo.setCurrentIndex(0)
        form_layout.addRow("Country:", self.country_combo)
        
        # Birth date field
        self.birth_date = QDateEdit()
        self.birth_date.setDate(QDate.currentDate().addYears(-25))
        self.birth_date.setCalendarPopup(True)
        self.birth_date.setDisplayFormat("yyyy-MM-dd")
        form_layout.addRow("Birth Date:", self.birth_date)
        
        # Phone field
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("Enter your phone number")
        form_layout.addRow("Phone:", self.phone_edit)
        
        # Newsletter checkbox
        self.newsletter_check = QCheckBox("Subscribe to newsletter and updates")
        form_layout.addRow("", self.newsletter_check)
        
        # Privacy checkbox
        self.privacy_check = QCheckBox("I agree to the privacy policy")
        form_layout.addRow("", self.privacy_check)
        
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.save_btn = QPushButton("Save Information")
        self.save_btn.setMinimumWidth(120)
        self.save_btn.setStyleSheet("""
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
        """)
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.setMinimumWidth(120)
        self.cancel_btn.setStyleSheet("""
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
            QPushButton:pressed {
                background-color: #e1dfdd;
            }
        """)
        
        button_layout.addWidget(self.save_btn)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.cancel_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
    
    def setup_connections(self):
        """Setup signal connections"""
        self.save_btn.clicked.connect(self.save_form)
        self.cancel_btn.clicked.connect(self.cancel_form)
        
        # Enable/disable save button based on form validation
        self.name_edit.textChanged.connect(self.validate_form)
        self.email_edit.textChanged.connect(self.validate_form)
        self.country_combo.currentTextChanged.connect(self.validate_form)
        self.privacy_check.toggled.connect(self.validate_form)
        
        # Initial validation
        self.validate_form()
    
    def validate_form(self):
        """Validate form fields and enable/disable save button"""
        is_valid = (
            len(self.name_edit.text().strip()) > 0 and
            len(self.email_edit.text().strip()) > 0 and
            "@" in self.email_edit.text() and
            self.country_combo.currentIndex() > 0 and
            self.privacy_check.isChecked()
        )
        self.save_btn.setEnabled(is_valid)
    
    def save_form(self):
        """Save form data and emit signal"""
        form_data = {
            'name': self.name_edit.text().strip(),
            'email': self.email_edit.text().strip(),
            'age': self.age_spin.value(),
            'country': self.country_combo.currentText(),
            'birth_date': self.birth_date.date().toString(Qt.ISODate),
            'phone': self.phone_edit.text().strip(),
            'newsletter': self.newsletter_check.isChecked(),
            'privacy_agreed': self.privacy_check.isChecked()
        }
        self.form_saved.emit(form_data)
    
    def cancel_form(self):
        """Cancel form and emit signal"""
        self.form_cancelled.emit()
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_edit.clear()
        self.email_edit.clear()
        self.age_spin.setValue(25)
        self.country_combo.setCurrentIndex(0)
        self.birth_date.setDate(QDate.currentDate().addYears(-25))
        self.phone_edit.clear()
        self.newsletter_check.setChecked(False)
        self.privacy_check.setChecked(False)
