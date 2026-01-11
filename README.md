# 📰 Fake News Detection System

The **Fake News Detection System** is a Machine Learning–based application that classifies news text as **Fake** or **Real**.  
The project uses a **frontend–backend architecture** with **Streamlit** as the frontend and **FastAPI** as the backend API.

This project demonstrates the **complete ML lifecycle**:
data → training → model saving → API deployment → frontend integration.

---

## ✨ Key Features

- Classifies news as **Fake News** or **Real News**
- Shows **confidence percentage** with prediction
- Machine Learning model trained using **Logistic Regression**
- **FastAPI** backend for prediction service
- **Streamlit** frontend for user interaction
- Clean separation of **training**, **backend**, and **frontend**
- Beginner-friendly and industry-style design

---

## 🧠 Project Architecture

User
↓
Streamlit (Frontend)
↓ HTTP POST Request
FastAPI (Backend API)
↓
ML Model + Vectorizer
↓
Prediction + Confidence
↓
Streamlit displays result


---

## 📁 Project Structure

FAKE_NEWS_DETECTION/
│
├── backend/
│ ├── api.py # FastAPI backend
│ ├── model.pkl # Trained ML model
│ └── vectorizer.pkl # TF-IDF vectorizer
│
├── frontend/
│ └── app.py # Streamlit frontend
│
├── training/
│ ├── fake_news_classifier.ipynb
│ ├── Fake.csv
│ └── True.csv
│
├── requirements.txt
├── README.md
└── venv/


---

## 🛠️ Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- TF-IDF Vectorizer
- Logistic Regression
- FastAPI
- Uvicorn
- Streamlit
- Requests

---

## 📊 Dataset

- **Fake.csv** → Contains fake news articles  
- **True.csv** → Contains real news articles  

These datasets are used **only during the training phase**.

---

## 🧠 Model Training

Model training is done in:


Training steps:
1. Load datasets
2. Clean and preprocess text
3. Convert text to numerical form using TF-IDF
4. Train Logistic Regression model
5. Evaluate model performance
6. Save trained model and vectorizer as `.pkl` files

Generated files:
- `backend/model.pkl`
- `backend/vectorizer.pkl`

---

## ⚙️ Installation & Setup

### 1️⃣ Clone or Download Project
```bash
git clone <repository-url>
cd FAKE_NEWS_DETECTION

2️⃣ Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

▶️ How to Run the Project
🔹 Step 1: Start Backend (FastAPI)

Open terminal and run:

cd backend
uvicorn api:app --reload


Backend runs at:

http://127.0.0.1:8000


Swagger API documentation:

http://127.0.0.1:8000/docs

🔹 Step 2: Start Frontend (Streamlit)

Open new terminal and run:

cd frontend
streamlit run app.py
ubat


Frontend runs at:

http://localhost:8501

🔌 API Details
Endpoint
POST /predict

Request Body (JSON)
{
  "text": "The government announced new education reforms today."
}

Response
{
  "prediction": "Real News",
  "confidence": 92.15
}