# 📧 Smart Email Spam Detector using Machine Learning & NLP

A professional **Machine Learning** web application that classifies email messages as **Spam** or **Ham (Not Spam)** using **Natural Language Processing (NLP)** and a trained **Scikit-learn** model. The application features a modern **Streamlit** interface with interactive visualizations, providing users with prediction confidence and spam probability in real time.

---

---

## 📌 Internship Project Details

| Category | Details |
|----------|---------|
| Intern ID | CITS1534 |
| Full Name | LIJINAVIJAYAN K |
| No. of Weeks | 8 Weeks |
| Project Name | Smart Email Spam Detector |
| Domain | Artificial Intelligence & Data Science |
| Technology | Machine Learning, NLP, Streamlit |

---

## 🚀 Features

- 📧 Detects whether an email is **Spam** or **Ham**
- 🤖 Machine Learning-based email classification
- 📝 Text preprocessing and feature extraction using **TF-IDF**
- 📊 Spam probability visualization
- 🎯 Interactive confidence gauge
- ⚡ Real-time prediction
- 💻 Clean, responsive, and user-friendly interface
- 📈 Interactive charts powered by Plotly

---

---

## 🎯 Project Scope

The objective of this project is to develop an intelligent email spam detection system using Machine Learning and Natural Language Processing techniques.

The system analyzes email text, extracts meaningful features using TF-IDF Vectorization, and classifies messages into:

- 📧 Spam Emails
- ✅ Ham (Legitimate) Emails

The application provides real-time predictions with confidence scores and probability visualization through an interactive Streamlit dashboard.

The project demonstrates the practical implementation of NLP, text classification, machine learning model deployment, and user-friendly AI application development.

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Natural Language Processing | TF-IDF Vectorizer |
| Web Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly |
| Model Serialization | Joblib |

---

## 📂 Project Structure

```text
EMAIL_SPAM_CLASSIFIER/
│
├── assets/
│   └── style.css
│
├── dataset/
│   └── spam.csv
│
├── models/
│   ├── spam_model.pkl
│   └── vectorizer.pkl
│
├── utils/
│   ├── charts.py
│   └── predictor.py
│
├── app.py
├── train_model.py
├── requirements.txt
├── .gitignore
<img width="1826" height="902" alt="homepage1" src="https://github.com/user-attachments/assets/b3785458-6c61-4f17-aac3-27787fe7f02e" />
```

---

## 🧠 Project Workflow

```text
Email Message
      │
      ▼
Text Preprocessing
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Machine Learning Model
      │
      ▼
Spam / Ham Prediction
      │
      ▼
Probability & Confidence Visualization
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/lijinavijayan2004-sudo/Email_Spam_Classifier.git
```

### 2️⃣ Navigate to the Project Folder

```bash
cd Email_Spam_Classifier
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the Application

```bash
streamlit run app.py
```

---

## 📊 Dataset

This project is trained using the **SMS Spam Collection Dataset**, containing labeled spam and legitimate (ham) messages. The dataset is preprocessed and transformed into numerical features using **TF-IDF Vectorization** before model training.

---

## 📈 Model Overview

- **Algorithm:** Multinomial Naive Bayes
- **Feature Extraction:** TF-IDF Vectorizer
- **Language:** Python
- **Framework:** Scikit-learn

The trained model predicts whether an email is spam and provides a confidence score along with probability-based visualizations for better interpretability.

---

## 📸 Application Preview

### 🏠 Home Page

<img width="1826" height="902" alt="homepage1" src="https://github.com/user-attachments/assets/df821101-efa0-4b6e-b228-7ced08444f4f" />

<img width="1827" height="917" alt="homepge2" src="https://github.com/user-attachments/assets/9b74a224-3be4-4ef2-8e2b-418cf3fa68dd" />

### 📊 Prediction Result


<img width="1832" height="907" alt="pred1" src="https://github.com/user-attachments/assets/a920195d-d6b5-4c67-8077-f7b7fdae9f81" />
<img width="1821" height="911" alt="pred2" src="https://github.com/user-attachments/assets/ca383791-67c6-43aa-8c38-1ac3ec053c2f" />
<img width="1762" height="862" alt="pred3" src="https://github.com/user-attachments/assets/3b4a58ce-2aca-48e7-be0a-350644972209" />

---

## 🎯 Future Enhancements

- 📩 Email attachment analysis
- 🌐 Gmail API integration
- 🤖 Deep Learning models (LSTM/BERT)
- 🔍 Explainable AI (SHAP/LIME)
- ☁️ Streamlit Cloud deployment
- 🌙 Dark mode support
- 📱 Mobile-friendly interface

---

## 👩‍💻 Developed By

**LIJINAVIJAYAN K**

**M.Sc. Artificial Intelligence & Data Science**

### Internship Details

- **Project:** Smart Email Spam Detector
- **Intern ID:** **CITS1534**

---

## 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

1. Fork this repository
2. Create a new feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub.

Your support motivates me to build more Machine Learning and AI projects.

---
