# 🌾 SmartFarm AI — Fertilizer Prediction System

> A precision agriculture web application that predicts the best fertilizer for a given crop based on soil properties, nutrient levels, and environmental conditions — powered by Machine Learning.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [ML Models](#ml-models)
- [Dataset](#dataset)
- [Input Parameters](#input-parameters)
- [Fertilizer Labels](#fertilizer-labels)
- [Setup & Installation](#setup--installation)
- [Running the Application](#running-the-application)
- [Usage](#usage)
- [Screenshots](#screenshots)

---

## Overview

**SmartFarm AI** is a full-stack Django web application that uses trained Machine Learning models to recommend the most suitable fertilizer for a farmer's field. The user provides soil and crop information through a web form, selects a prediction algorithm, and receives an instant fertilizer recommendation.

---

## ✨ Features

- 🔐 **Secure Login Portal** — Username/password frontend before accessing the prediction tool
- 🌱 **Multi-algorithm Prediction** — Choose between Random Forest, XGBoost, or SVM
- 🧪 **Soil & Crop Aware** — Takes into account soil color, NPK levels, pH, rainfall, temperature, and crop type
- 📊 **19 Fertilizer Classes** — Covers a wide range of fertilizer types used in Indian agriculture
- 🎨 **Modern UI** — Glassmorphism design with animated backgrounds and a deep forest-green color palette

---

## 🛠️ Tech Stack

| Layer        | Technology                        |
|--------------|-----------------------------------|
| Backend      | Python 3, Django 3.x              |
| ML Framework | scikit-learn, XGBoost, NumPy      |
| Model Format | Pickle (`.pkl`)                   |
| Frontend     | HTML5, CSS3, JavaScript (jQuery)  |
| Database     | SQLite3 (Django default)          |
| Fonts        | Google Fonts — Inter              |

---

## 📁 Project Structure

```
Fertilizer_Prediction/
│
├── BACKEND/
│   └── Fertilizer_Prediction.ipynb   # Jupyter Notebook: model training & evaluation
│
├── DATASET/
│   └── Crop and fertilizer dataset.csv  # Raw training dataset
│
├── FRONTEND/                          # Django project root
│   ├── manage.py                      # Django management script
│   ├── db.sqlite3                     # SQLite database
│   │
│   ├── self/                          # Django core settings package
│   │   ├── settings.py                # Project settings (DB, static files, apps)
│   │   ├── urls.py                    # Root URL configuration
│   │   ├── wsgi.py                    # WSGI entry point
│   │   └── asgi.py                    # ASGI entry point
│   │
│   ├── webapp/                        # Main Django app
│   │   ├── views.py                   # View logic (home, input, output)
│   │   ├── models.py                  # ML model loading & predict() function
│   │   ├── urls.py                    # App-level URL routes
│   │   └── apps.py / admin.py         # Django admin & app config
│   │
│   ├── templates/                     # HTML templates
│   │   ├── index.html                 # Login/landing page
│   │   ├── input.html                 # Prediction input form
│   │   └── output.html                # Prediction result display
│   │
│   ├── static/                        # Static assets (CSS, JS, images)
│   ├── assests/                       # Collected static files (Django STATIC_ROOT)
│   │
│   ├── random_forest_model.pkl        # Trained Random Forest model (~44 MB)
│   ├── XGBoost.pkl                    # Trained XGBoost model (~44 MB)
│   ├── SVM_model.pkl                  # Trained SVM model (~2.5 MB)
│   ├── scaler.pkl                     # Feature scaler (StandardScaler)
│   └── label_encoder.pkl              # Label encoder for fertilizer class names
│
└── README.md
```

---

## 🤖 ML Models

Three machine learning models are available for fertilizer prediction:

| Model             | File                     | Size    | Notes                              |
|-------------------|--------------------------|---------|-------------------------------------|
| **Random Forest** | `random_forest_model.pkl`| ~44 MB  | Default / recommended model        |
| **XGBoost**       | `XGBoost.pkl`            | ~44 MB  | Gradient boosting ensemble         |
| **SVM**           | `SVM_model.pkl`          | ~2.5 MB | Support Vector Machine classifier  |

All models are loaded at application startup from `webapp/models.py`. A `StandardScaler` (`scaler.pkl`) is applied to normalize inputs before prediction, and a `LabelEncoder` (`label_encoder.pkl`) decodes the numeric output into a fertilizer name.

---

## 📊 Dataset

- **File:** `DATASET/Crop and fertilizer dataset.csv`
- **Size:** ~377 KB
- **Content:** Soil nutrient readings, environmental conditions, crop types, and corresponding fertilizer recommendations.

The Jupyter Notebook in `BACKEND/Fertilizer_Prediction.ipynb` contains the complete data preprocessing, exploratory data analysis, model training, and evaluation pipeline.

---

## 📥 Input Parameters

The prediction form (`input.html`) accepts the following features:

| Parameter       | Type   | Description                                      |
|-----------------|--------|--------------------------------------------------|
| **Soil_color**  | String | Soil color (black, dark brown, light brown, medium brown, red, reddish brown) |
| **Nitrogen**    | Float  | Nitrogen content in soil (mg/kg)                 |
| **Phosphorus**  | Float  | Phosphorus content in soil (mg/kg)               |
| **Potassium**   | Float  | Potassium content in soil (mg/kg)                |
| **pH**          | Float  | Soil pH level (0–14)                             |
| **Rainfall**    | Float  | Annual rainfall (mm)                             |
| **Temperature** | Float  | Ambient temperature (°C)                         |
| **Crop**        | String | Target crop being grown                          |
| **Algorithm**   | Select | ML algorithm to use (rf / xgb / svm)            |

### Accepted Soil Colors
`black`, `dark brown`, `light brown`, `medium brown`, `red`, `reddish brown`

### Accepted Crop Types
`cotton`, `ginger`, `gram`, `grapes`, `groundnut`, `jowar`, `maize`, `masoor`, `moong`, `rice`, `soybean`, `sugarcane`, `tur`, `turmeric`, `urad`, `wheat`

---

## 🌿 Fertilizer Labels (Output Classes)

The model predicts one of the following 19 fertilizer types:

| # | Fertilizer             | # | Fertilizer              |
|---|------------------------|---|-------------------------|
| 1 | 10:10:10 NPK           | 11| DAP                     |
| 2 | 10:26:26 NPK           | 12| Ferrous Sulphate        |
| 3 | 12:32:16 NPK           | 13| Hydrated Lime           |
| 4 | 13:32:26 NPK           | 14| MOP                     |
| 5 | 18:46:00 NPK           | 15| Magnesium Sulphate      |
| 6 | 19:19:19 NPK           | 16| SSP                     |
| 7 | 20:20:20 NPK           | 17| Sulphur                 |
| 8 | 50:26:26 NPK           | 18| Urea                    |
| 9 | Ammonium Sulphate      | 19| White Potash            |
|10 | Chilated Micronutrient |   |                         |

---

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### 1. Clone / Navigate to the Project

```bash
cd Fertilizer_Prediction/FRONTEND
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django numpy scikit-learn xgboost
```

### 4. Verify Model Files

Ensure the following `.pkl` files are present in `FRONTEND/`:

- `random_forest_model.pkl`
- `XGBoost.pkl`
- `SVM_model.pkl`
- `scaler.pkl`
- `label_encoder.pkl`

### 5. Apply Migrations

```bash
python manage.py migrate
```

---

## ▶️ Running the Application

```bash
cd FRONTEND
python manage.py runserver
```

Then open your browser and go to:

```
http://127.0.0.1:8000/
```

---

## 🖥️ Usage

1. **Login Page** (`/`) — Enter any username and password to access the prediction form.
2. **Input Page** (`/input`) — Fill in the soil parameters, select your crop and algorithm, then submit.
3. **Output Page** (`/output`) — The recommended fertilizer will be displayed on screen.

---

## 🔗 URL Routes

| URL       | View       | Description                 |
|-----------|------------|-----------------------------|
| `/`       | `home`     | Login page                  |
| `/input`  | `input`    | Prediction input form       |
| `/output` | `output`   | Prediction result display   |

---

## 📝 Notes

- The application runs in **DEBUG mode** by default. Do **not** deploy to production without setting `DEBUG = False` and updating `ALLOWED_HOSTS` in `settings.py`.
- The Django project settings module is named `self` (found in `FRONTEND/self/`).
- The login page is **not authenticated** by a real auth system — it simply redirects to the input form. For production, integrate Django's built-in authentication system.

---

## 👨‍💻 Author

**NubeMatrix** — Smart Farming AI Solutions

---

*Built with 🌱 for precision agriculture.*
