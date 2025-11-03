from db import DatabaseManager
import sys
import random
from PySide6.QtWidgets import QApplication, QMainWindow, QTableView, QWidget, QVBoxLayout
from PySide6.QtSql import QSqlDatabase, QSqlTableModel

# handle large dataset to display efficiently without hang using QSqlTableModel

db_manager = DatabaseManager('data.db')
DB_NAME = 'data.db'
TABLE_NAME = 'fake_data'

def create_table(db_manager):
	query = f"""
	CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		name TEXT,
		value INTEGER
	)
	"""
	db_manager.execute_query(query)

def generate_fake_data(num_rows):
	data = []
	for i in range(num_rows):
		name = f"Name_{i}"
		value = random.randint(1, 1000000)
		data.append((name, value))
	return data

def insert_fake_data(db_manager, data):
	query = f"INSERT INTO {TABLE_NAME} (name, value) VALUES (?, ?)"
	db_manager.executemany_query(query, data)

def setup_database():
	db_manager = DatabaseManager(DB_NAME)
	create_table(db_manager)
	# Check if table already has enough data
	count_query = f"SELECT COUNT(*) FROM {TABLE_NAME}"
	result = db_manager.execute_query(count_query, fetch=True)
	count = result[0][0] if result else 0
	if count < 1000000:
		print("Generating and inserting fake data...")
		data = generate_fake_data(1000000 - count)
		insert_fake_data(db_manager, data)
		print("Fake data inserted.")
	else:
		print("Table already has >= 1,000,000 rows.")

def main():
	setup_database()

	app = QApplication(sys.argv)
	# Set up Qt SQL connection
	db = QSqlDatabase.addDatabase("QSQLITE")
	db.setDatabaseName(DB_NAME)
	if not db.open():
		print("Unable to open database")
		sys.exit(1)

	model = QSqlTableModel()
	model.setTable(TABLE_NAME)
	model.select()

	window = QMainWindow()
	central_widget = QWidget()
	layout = QVBoxLayout()
	table_view = QTableView()
	table_view.setModel(model)
	table_view.setSortingEnabled(True)
	
	layout.addWidget(table_view)
	central_widget.setLayout(layout)
	window.setCentralWidget(central_widget)
	window.setWindowTitle("Fake Data Table Grid Viewer")
	window.resize(800, 600)
	window.show()
	sys.exit(app.exec())

if __name__ == "__main__":
	main()

