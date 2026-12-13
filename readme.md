# ♻️ AI-Based Household Waste Reuse Recommendation System

### EcoWise – Smart Waste Detection and Reuse Recommendation Platform

An AI-powered web application that identifies household waste from uploaded images and provides intelligent suggestions for reuse, recycling, and responsible disposal.

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-green)](https://www.djangoproject.com/)
[![React](https://img.shields.io/badge/React-Frontend-61DAFB)](https://react.dev/)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791)](https://www.postgresql.org/)
[![YOLO](https://img.shields.io/badge/AI-YOLO11n-purple)](https://docs.ultralytics.com/)

---

## 📌 Project Overview

The **AI-Based Household Waste Reuse Recommendation System** is designed to promote sustainable waste management by helping users identify different types of household waste and discover useful ways to reuse, recycle, or dispose of them.

The system uses a trained YOLO11n object detection model to recognize waste objects from uploaded images. Based on the detected waste category, the application provides relevant reuse ideas, recycling suggestions, and disposal guidelines.

EcoWise provides an interactive web interface where users can upload waste images, view AI detection results, explore recommendations, and access their previous detection history.

## ✨ Features

- **User Registration and Login:** Secure authentication using JWT.
- **AI-Based Waste Detection:** Detect waste objects from uploaded images.
- **Six Waste Categories:** Glass, E-Waste, Metal, Organic, Paper, and Plastic.
- **Confidence Score:** Display the model's detection confidence.
- **Multiple Object Detection:** Display detected objects and their confidence scores.
- **Reuse Recommendations:** Suggest practical ways to reuse waste.
- **Recycling Guidance:** Provide recycling suggestions for each category.
- **Disposal Guidelines:** Display responsible waste disposal information.
- **Detection History:** Save and view previous waste detection records.
- **User Dashboard:** Access application features through a centralized dashboard.
- **User Profile:** View registered user information.

## 🛠️ Technology Stack

### Frontend

| Technology | Purpose |
|---|---|
| React.js | Building the user interface |
| Vite | Frontend development and build tool |
| JavaScript | Application logic |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive layouts |
| React Router DOM | Navigation and routing |
| Axios | API communication |
| Lucide React | Icons |

### Backend

| Technology | Purpose |
|---|---|
| Python 3.10 | Backend programming |
| Django 5.2 | Backend web framework |
| Django REST Framework | REST API development |
| Django CORS Headers | Cross-origin communication |
| Simple JWT | Authentication |
| Pillow | Image processing |
| Python-dotenv | Environment configuration |

### AI and Machine Learning

| Technology | Purpose |
|---|---|
| YOLO11n | Waste object detection |
| Ultralytics | YOLO model implementation |
| PyTorch | Deep learning framework |
| Torchvision | Computer vision utilities |

### Database

| Technology | Purpose |
|---|---|
| PostgreSQL | Relational database |
| Psycopg | PostgreSQL database connectivity |

## ♻️ Supported Waste Categories

| Category | Examples |
|---|---|
| Glass | Glass bottles and containers |
| E-Waste | Keyboards, mobile phones, electronic components |
| Metal | Metal objects and scrap |
| Organic | Organic household waste |
| Paper | Paper and cardboard |
| Plastic | Plastic bottles and containers |

## 🏗️ System Architecture

The application follows a frontend-backend architecture.

1. The user registers or logs into the application.
2. The user uploads a household waste image through the React frontend.
3. The frontend sends the image to the Django REST API.
4. The backend processes the image using the trained YOLO11n model.
5. The AI model detects waste objects and identifies their categories.
6. The backend generates detection results and confidence scores.
7. The recommendation module retrieves suggestions based on the detected category.
8. The frontend displays the detection results, reuse recommendations, recycling guidance, and disposal information.
9. Detection records are saved in PostgreSQL and displayed in the user's history.

## 📁 Project Structure

```text
ecowise/
│
├── backend/
│   ├── config/
│   ├── accounts/
│   ├── detection/
│   │   └── ml_models/
│   │       └── waste_detector.pt
│   ├── recommendations/
│   ├── waste/
│   ├── media/
│   ├── manage.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── README.md
└── .gitignore
```

*Note: Additional files and Django applications may be present in the actual project.*

---

# 🚀 Installation and Setup

Follow these instructions to clone and run EcoWise on a new Windows device.

## 1. Prerequisites

Install the following software:

| Software | Recommended Version |
|---|---|
| Git | Latest stable |
| Python | 3.10.x |
| Node.js | 22.x LTS or compatible |
| npm | Bundled with Node.js |
| PostgreSQL | 18.x or compatible |
| Visual Studio Code | Latest stable |

Verify the installations:

```powershell
git --version
python --version
node --version
npm --version
psql --version
```

## 2. Clone the GitHub Repository

Open PowerShell and navigate to your preferred directory.

```powershell
cd D:\
```

Clone the project:

```powershell
git clone https://github.com/bharatsalunke07/ecowise.git
```

Navigate into the project:

```powershell
cd ecowise
```

Open the project in Visual Studio Code:

```powershell
code .
```

## 3. Backend Setup

Open a terminal in VS Code.

Navigate to the backend directory:

```powershell
cd backend
```

Create a virtual environment:

```powershell
python -m venv venv
```

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Activate the environment again:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. PostgreSQL Database Configuration

Make sure PostgreSQL is installed and running.

Open pgAdmin or the PostgreSQL command-line interface.

Create the project database:

```sql
CREATE DATABASE ecowise_db;
```

Configure your database connection using the project's Django settings and environment variables.

Example local configuration:

```env
DB_NAME=ecowise_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

**Important:** Use the exact environment variable names expected by your backend settings. The example above must be adjusted if your existing configuration uses different names.

Never upload real database passwords or secret keys to GitHub.

## 5. AI Model Setup

EcoWise requires the trained YOLO11n model to perform waste detection.

Ensure the trained model is available at:

```text
backend/detection/ml_models/waste_detector.pt
```

If the model is not included in the GitHub repository, transfer it separately and place it in the above directory.

The model must be the trained project checkpoint, not an unrelated pretrained model.

## 6. Apply Database Migrations

From the backend directory, with the virtual environment activated, execute:

```powershell
python manage.py migrate
```

Create an administrator account if required:

```powershell
python manage.py createsuperuser
```

Check the Django configuration:

```powershell
python manage.py check
```

## 7. Run the Backend Server

Start the Django development server:

```powershell
python manage.py runserver
```

Backend URL:

```text
http://127.0.0.1:8000/
```

Keep this terminal running.

## 8. Frontend Setup

Open a second VS Code terminal.

Navigate to the frontend directory:

```powershell
cd frontend
```

Install frontend dependencies:

```powershell
npm install
```

Start the Vite development server:

```powershell
npm run dev
```

Frontend URL:

```text
http://localhost:5173/
```

Open the URL displayed in your terminal to access EcoWise.

---

# ▶️ Running the Project

Every time you want to run the application, use two terminals.

### Terminal 1 – Django Backend

```powershell
cd ecowise\backend
.\venv\Scripts\Activate.ps1
python manage.py runserver
```

### Terminal 2 – React Frontend

```powershell
cd ecowise\frontend
npm run dev
```

Open the frontend URL in your browser.

---

## 🔄 Application Workflow

1. Register a new user account.
2. Log in using your registered credentials.
3. Access the EcoWise dashboard.
4. Open the Waste Detection section.
5. Upload a household waste image.
6. View the detected waste category and confidence score.
7. Explore reuse, recycling, and disposal recommendations.
8. Visit Detection History to view previous uploads.

## 🔐 Important Configuration Notes

- The backend and frontend must both be running.
- PostgreSQL must be running and the database must be configured correctly.
- The trained YOLO model must be available at the expected path.
- The frontend API base URL must point to the running backend.
- Create the required local `.env` file using the project's actual settings.
- Never commit `.env`, passwords, JWT secrets, or virtual environments.
- Uploaded images and database records are stored locally unless external storage is configured.
- The AI model is experimental. Its predictions may vary depending on image quality, object visibility, and training data.

## 🔮 Future Enhancements

- Improve detection performance using larger and more balanced datasets.
- Support additional household waste categories.
- Implement automatic JWT token refresh.
- Add waste analytics and visual reports.
- Improve recommendation personalization.
- Deploy the application to a cloud platform.
- Introduce more advanced waste management features.



Project Repository: [EcoWise](https://github.com/bharatsalunke07/ecowise)

---

### 🌱 Building a Smarter and More Sustainable Future

**AI-Based Household Waste Reuse Recommendation System – EcoWise**