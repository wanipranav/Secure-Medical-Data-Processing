# Secure Medical Data Processing & Heart Failure Risk Prediction

A privacy-preserving machine learning system for predicting heart failure risk using de-identified clinical data.  
The project follows HIPAA-aligned principles, emphasizes ethical ML evaluation, and includes an interactive web application for real-time risk visualization.

---

## 🔍 Project Overview

This project demonstrates how sensitive healthcare data can be processed, modeled, and visualized responsibly.

Key goals:
- Protect patient privacy through de-identification and encryption
- Train reliable ML models under privacy constraints
- Provide transparent and ethical risk predictions
- Allow users to explore decision thresholds interactively

---

## 🧠 Features

- Privacy-preserving data pipeline (masking + encryption-at-rest)
- Heart failure risk prediction using Scikit-learn
- ROC-AUC based model evaluation
- Interactive Flask web application
- Live probability visualization with adjustable decision threshold
- No storage or logging of patient inputs

---

## 🏗️ Architecture

Raw Clinical Data (CSV)
↓
De-identification & Masking
↓
Encrypted Storage (at rest)
↓
ML Model Training & Evaluation
↓
Interactive Flask Application


## 🔐 Privacy & Security Measures

- Removal of direct identifiers
- Age bucketing to reduce re-identification risk
- Data masking for quasi-identifiers
- Encryption-at-rest using symmetric encryption
- No persistence of user inputs in the web application
- Clear separation of raw, processed, and encrypted data

> This project follows HIPAA Safe Harbor principles for demonstration purposes.

---

## 📊 Model Performance

- **Accuracy:** ~81%
- **ROC-AUC:** ~0.86

Evaluation includes:
- Confusion matrix analysis
- Precision, recall, and F1-score
- Consideration of false negatives due to clinical impact

---

## 🌐 Web Application

The Flask-based app allows users to:
- Enter clinical parameters
- View predicted heart failure risk probability
- Adjust decision thresholds dynamically
- Understand how classification changes with thresholds

> ⚠️ This tool is for educational purposes only and is not medical advice.

---

## 🛠️ Tech Stack

- Python 3
- Pandas, NumPy
- Scikit-learn
- Flask
- Chart.js (for visualization)
- Cryptography library

---

## ▶️ How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/Secure-Medical-Data-Processing.git
cd Secure-Medical-Data-Processing
2. Install dependencies
bash
Copy code
pip install pandas scikit-learn flask joblib cryptography matplotlib
3. Prepare data (privacy pipeline)
bash
Copy code
python src/prepare_data.py
4. Train the model
bash
Copy code
python src/train.py
5. Run the application
bash
Copy code
python src/app.py
Open browser:

cpp
Copy code
http://127.0.0.1:5000/
🚀 Future Improvements
Model comparison (Random Forest, XGBoost)

Threshold optimization based on clinical objectives

PDF export of prediction summaries

Authentication & role-based access

Deployment using production WSGI server

👤 Author
Built by Pranav
Focus: Privacy-aware machine learning, ethical AI, and real-world data systems

📜 License
This project is intended for educational and demonstration purposes.




