# 🌦️ Weather App

A simple and user-friendly Weather Application built using **Python, FastAPI, HTML, and CSS**. This application allows users to check real-time weather information for different cities.

## 🚀 Features

- Search weather information by city name.
- Display temperature.
- Show humidity levels.
- Display wind speed.
- Show current weather conditions.
- Provide upcoming weather forecasts.
- Simple and user-friendly interface.

## 🛠️ Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript (if used)

**Backend**
- Python
- FastAPI
- Uvicorn

**Weather Data**
- Weather API

## 📂 Project Structure

```text
weather-app/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/NithinK/weather-app.git
```

### 2. Navigate to the Project

```bash
cd weather-app
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate the Virtual Environment

For Windows:

```bash
env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 6. Run the Backend

```bash
cd backend
python -m uvicorn main:app --reload --port 8000
```

### 7. Open the Application

Open the frontend `index.html` file in your browser.

Backend API documentation:

http://127.0.0.1:8000/docs

## 📌 Example API Request

```text
http://127.0.0.1:8000/weather?city=Chennai
```

## 🎯 Learning Outcomes

Through this project, I learned:

- Building REST APIs using FastAPI.
- Working with Python backend development.
- Connecting frontend and backend.
- Handling API requests and responses.
- Displaying weather information dynamically.

## 👨‍💻 Developer

**Nithin K**

B.Tech – Computer Science and Engineering

VIT Chennai

---

⭐ If you find this project interesting, feel free to explore the repository!
