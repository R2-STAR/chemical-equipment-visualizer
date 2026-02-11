import sys
import requests
import matplotlib.pyplot as plt

# 1. THESE IMPORTS ARE CRITICAL
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QPushButton, QFileDialog, QTextEdit, QMessageBox,
    QLabel, QLineEdit
)

# --- CONFIGURATION ---
# Check if your Django server is running on port 8000
BASE_URL = "http://127.0.0.1:8000/api"
LOGIN_URL = f"{BASE_URL}/token/"
UPLOAD_URL = f"{BASE_URL}/upload/"

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login - Chemical Visualizer")
        self.resize(300, 200)

        layout = QVBoxLayout()

        # Username Field
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        layout.addWidget(self.username_input)

        # Password Field
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)  # Hide password
        layout.addWidget(self.password_input)

        # Login Button
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.handle_login)
        layout.addWidget(self.login_btn)

        self.setLayout(layout)

    def handle_login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        try:
            # 1. Get the Token
            response = requests.post(LOGIN_URL, data={
                "username": username,
                "password": password
            })

            if response.status_code == 200:
                # 2. Extract Token
                token = response.json().get("access")
                
                # 3. Open Main App and Pass Token
                self.main_app = DesktopApp(token)
                self.main_app.show()
                self.close() # Close login window
            else:
                QMessageBox.warning(self, "Login Failed", "Invalid Username or Password")

        except Exception as e:
            QMessageBox.critical(self, "Connection Error", f"Could not connect to server: {e}")


class DesktopApp(QWidget):
    def __init__(self, token):
        super().__init__()
        self.token = token
        self.current_file_id = None  # Store ID for PDF generation
        
        self.setWindowTitle("Chemical Equipment Visualizer (Desktop)")
        self.resize(600, 500)

        layout = QVBoxLayout()

        # Upload Button
        self.upload_btn = QPushButton("1. Upload CSV")
        self.upload_btn.clicked.connect(self.upload_csv)
        layout.addWidget(self.upload_btn)

        # PDF Button (Initially Disabled)
        self.pdf_btn = QPushButton("2. Download PDF Report")
        self.pdf_btn.setEnabled(False)  # Only enable after upload
        self.pdf_btn.clicked.connect(self.download_pdf)
        layout.addWidget(self.pdf_btn)

        # Output Area
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)
        
        self.setLayout(layout)

    def upload_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV", "", "CSV Files (*.csv)"
        )
        if not file_path:
            return

        try:
            # Send Token in Header
            headers = {
                "Authorization": f"Bearer {self.token}"
            }

            with open(file_path, "rb") as f:
                res = requests.post(UPLOAD_URL, files={"file": f}, headers=headers)

            if res.status_code == 200 or res.status_code == 201:
                data = res.json()
                self.output.setText(f"Success!\nID: {data.get('id')}\nSummary: {data}")
                
                # Enable PDF button and save ID
                self.current_file_id = data.get('id')
                self.pdf_btn.setEnabled(True)

                self.show_chart(data)
            else:
                QMessageBox.critical(self, "Upload Error", f"Status: {res.status_code}\n{res.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def download_pdf(self):
        if not self.current_file_id:
            return
            
        try:
            # Hit the PDF Endpoint
            url = f"{BASE_URL}/report/{self.current_file_id}/"
            headers = {"Authorization": f"Bearer {self.token}"}
            
            res = requests.get(url, headers=headers)
            
            if res.status_code == 200:
                save_path, _ = QFileDialog.getSaveFileName(self, "Save Report", "report.pdf", "PDF Files (*.pdf)")
                if save_path:
                    with open(save_path, "wb") as f:
                        f.write(res.content)
                    QMessageBox.information(self, "Success", "PDF Saved Successfully!")
            else:
                QMessageBox.warning(self, "Error", "Could not generate PDF")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def show_chart(self, data):
        types = data.get("type_distribution", {})
        if not types:
            return
            
        plt.figure()
        plt.pie(types.values(), labels=types.keys(), autopct="%1.1f%%")
        plt.title("Equipment Type Distribution")
        plt.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Start with Login Window
    login = LoginWindow()
    login.show()
    
    sys.exit(app.exec_())