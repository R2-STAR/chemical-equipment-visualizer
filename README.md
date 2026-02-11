# Chemical Equipment Parameter Visualizer (Hybrid Web + Desktop App)
https://drive.google.com/file/d/1zK08P36BfILDPNWMzDXaxIQ9wkg9RRrd/view?usp=sharing

A full-stack hybrid application designed for data visualization and analytics of chemical equipment parameters. This project runs as both a **Web Application (React)** and a **Desktop Application (PyQt5)**, sharing a common **Django** backend.

## 🚀 Features

* **Hybrid Architecture:** Seamlessly syncs data between Web and Desktop interfaces via a REST API.
* **Data Analysis:** Parses CSV uploads to calculate flowrate, pressure, and temperature statistics.
* **Visualization:** Interactive charts using **Chart.js** (Web) and **Matplotlib** (Desktop).
* **Reporting:** Auto-generates downloadable **PDF Reports** for analyzed datasets.
* **History Management:** Tracks and displays the last 5 uploaded datasets.
* **Security:** Secured with **JWT Authentication** (JSON Web Tokens).

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | Python Django + DRF | REST API, Business Logic, CSV Parsing |
| **Web Frontend** | React.js + Chart.js | Responsive Web Dashboard |
| **Desktop Frontend** | PyQt5 + Matplotlib | Native Desktop GUI |
| **Database** | SQLite | Lightweight storage for metadata |
| **Auth** | Simple JWT | Secure Token-based Authentication |

---

## ⚙️ Installation & Setup Guide

Follow these steps to run the project locally.

### 1. Backend Setup (Django)
The backend must be running for the frontends to work.

```bash
# Navigate to the backend directory
cd backend

# Install dependencies
pip install django djangorestframework djangorestframework-simplejwt pandas reportlab corsheaders

# Run database migrations
python manage.py migrate

# Create an Admin User (for login)
python manage.py createsuperuser
# Follow the prompts to set a username and password

# Start the Server
python manage.py runserver
```

The API will be available at http://127.0.0.1:8000/

### 2. Web Application Setup (React)
Open a new terminal.Bash# Navigate to the web project directory

```bash
cd chemical-web

# Install Node modules
npm install

# Start the React Dev Server
npm start
```

The Web App will open at http://localhost:3000/

### 3. Desktop Application Setup (PyQt5)
Open a new terminal.

```bash 
# Return to the root directory (or wherever desktop_app.py is located)
# Install Python GUI dependencies
pip install requests PyQt5 matplotlib

# Run the Desktop App
python desktop_app.py
```

## 📖 Usage Instructions

1.  **Login:**
    Use the credentials you created with `createsuperuser` (e.g., username: `admin`, password: `password123`) to log in on both the Web and Desktop apps.

2.  **Upload Data:**
    * Click "Upload CSV" (Web) or "1. Upload CSV" (Desktop).
    * Select the provided `sample_equipment_data.csv` file.

3.  **View Analytics:**
    * **Web:** Pie charts and Bar charts will appear instantly on the dashboard.
    * **Desktop:** A Pie chart popup will appear showing equipment distribution.

4.  **Generate Report:**
    Click "Download PDF Report" to generate and save a summary PDF of the current dataset.

5.  **Check History:**
    Click "Refresh History" (Web) or "View History" (Desktop) to see the last 5 uploads synced from the database.


## 📂 Project Structure

```text
chemical-visualizer/
├── backend/                # Django Project
│   ├── api/                # API App (Views, Models, Serializers)
│   ├── backend/            # Project Settings (urls.py, settings.py)
│   ├── manage.py
│   └── db.sqlite3
├── chemical-web/           # React Project
│   ├── src/
│   │   ├── components/     # Login, Upload, Charts Components
│   │   └── App.js
│   └── package.json
├── desktop_app.py          # PyQt5 Desktop Application Entry Point
└── sample_equipment_data.csv
```


## 🧪 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/token/` | Obtain JWT Access Token |
| `POST` | `/api/upload/` | Upload CSV & Get Analytics |
| `GET` | `/api/history/` | Fetch Last 5 Uploads |
| `GET` | `/api/report/<id>/` | Download PDF Report |

---

## ⚠️ Troubleshooting

* **Error: "Authentication credentials were not provided"**: Ensure you have logged in first. The token is required for all operations.
* **Error: CORS Policy**: If the Web App fails to connect, ensure `django-cors-headers` is installed and `CORS_ALLOW_ALL_ORIGINS = True` is in `settings.py`.
* **Charts not showing (Desktop)**: Check your taskbar; Matplotlib windows sometimes open in the background.
