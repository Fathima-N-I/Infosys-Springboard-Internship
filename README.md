# Job Role Prediction Project Documentation

**Infosys Springboard Internship**  
**Author:** Fathima N I

---

## 📌 Project Overview
The **Job Role Prediction System** is a machine learning and full-stack web application designed to predict suitable career paths based on academic details such as Degree, Specialization, and CGPA. The application features a complete ML pipeline, secure user authentication, an interactive Streamlit dashboard, and a Flask REST API backend.

---

## ✨ Features
- **Machine Learning Workflow:** Automated dataset preprocessing, categorical label encoding, model training, and performance evaluation.
- **Interactive Streamlit Dashboard:** User-friendly interface for real-time predictions and visual job distribution charts.
- **Secure Authentication Framework:** Supports Google OAuth 2.0 (`streamlit_oauth`) and traditional credential-based login with session-based access control and Role-Based Access Control (RBAC).
- **Full-Stack REST API & MLOps:** Decoupled Flask API backend serving predictions, pickle model serialization (`job_model.pkl`), and structured JSON prediction logging (`predictions.json`).

---

## 🛠️ Tech Stack & Dependencies
- **Language:** Python
- **Data Science & ML:** Pandas, Scikit-learn (`DecisionTreeClassifier`, `LabelEncoder`, `train_test_split`)
- **Frontend:** Streamlit
- **Backend API:** Flask
- **Authentication & Security:** `streamlit_oauth` (Google OAuth 2.0), Streamlit Session State
- **Serialization & Storage:** Pickle, JSON

---

## ⚙️ Project Architecture & Pipeline

### 1. Data Engineering & Preprocessing
- **Dataset (`job_dataset.csv`):** Contains 108 records across 18 job roles with attributes `Degree`, `Specialization`, `CGPA`, and `JobRole`.
- **Categorical Encoding:** Converted text fields (`Degree`, `Specialization`, `JobRole`) into numerical values using Scikit-learn `LabelEncoder`.
- **Data Validation & Splitting:** Inputs (`Degree_enc`, `Specialization_enc`, `CGPA`) and target (`JobRole_enc`) split into train and test sets with stratification.

### 2. Model Training & Evaluation
- **Algorithm:** Decision Tree Classifier (`max_depth=5`, `random_state=42`).
- **Performance:** Achieved ~52.3% accuracy across 18 multi-class job roles, evaluated via accuracy score and confusion matrix.
- **Model Serialization:** Trained decision tree and label encoders saved to `job_model.pkl` for API deployment.

### 3. API & Web Dashboard Integration
- **Flask REST API:** Listens at `http://localhost:5000/predict` to encode inputs, execute inference, and return predicted job roles.
- **Streamlit Frontend:** Validates CGPA bounds (0.0 to 10.0), collects dropdown inputs, displays real-time job predictions, and maintains user prediction history tables.

---

## 🚀 Getting Started

### Prerequisites
Ensure Python 3.x is installed along with the required libraries:
```bash
pip install pandas scikit-learn streamlit flask streamlit-oauth
