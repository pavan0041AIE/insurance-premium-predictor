# 🛡️ Insurance Premium Predictor

A full-stack Machine Learning web application that predicts insurance premium categories based on user inputs.

## 🚀 Live Demo

https://insurance-premium-predictor-8qif.onrender.com/

---

## 🧠 Project Overview

This project uses a trained ML model to predict insurance premium categories (Low, Medium, High) based on user data like age, BMI, lifestyle risk, and income.

---

## ⚙️ Tech Stack

* 🐍 Python
* ⚡ FastAPI (Backend)
* 🎨 Streamlit (Frontend)
* 🤖 Scikit-learn (ML Model)
* 🐳 Docker (Containerization)
* ☁️ Render (Deployment)

---

## 📊 Features

* User-friendly input form
* Real-time prediction
* REST API integration
* Fully containerized app

---

## 🏗️ Project Structure

```
project/
│
├── app.py          # Streamlit frontend
├── api.py          # FastAPI backend
├── requirements.txt
├── Dockerfile
│
├── model/
├── schema/
├── config/
```

---

## ▶️ Run Locally

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run backend

```
uvicorn api:app --reload
```

### 3. Run frontend

```
streamlit run app.py
```

---

## 🐳 Docker Run

```
docker build -t insurance-app .
docker run -p 8501:10000 insurance-app
```

---

## 🌐 Deployment

Deployed on Render using Docker.

---

## 👨‍💻 Author
Pavan Kumar


