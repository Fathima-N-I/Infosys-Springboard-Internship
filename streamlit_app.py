import streamlit as st
import pandas as pd
import json
import requests
from streamlit_oauth import OAuth2Component
from dotenv import load_dotenv
import os

load_dotenv()
# -----------------------------
# Google OAuth Credentials
# -----------------------------
CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"

oauth2 = OAuth2Component(
    CLIENT_ID,
    CLIENT_SECRET,
    AUTHORIZE_URL,
    TOKEN_URL
)

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("../model/job_dataset.csv")

# -----------------------------
# File Functions
# -----------------------------
def load_users():
    try:
        with open("../users.json", "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open("../users.json", "w") as f:
        json.dump(users, f, indent=4)

def load_predictions():
    try:
        with open("../predictions.json", "r") as f:
            return json.load(f)
    except:
        return {}

def save_predictions(data):
    with open("../predictions.json", "w") as f:
        json.dump(data, f, indent=4)

users = load_users()
predictions = load_predictions()

# -----------------------------
# Session State
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

# -----------------------------
# LOGIN PAGE
# -----------------------------
elif st.session_state.page == "login":
    st.title("Login / Register Page")
# -----------------------------
# LOGIN / REGISTER PAGE
# -----------------------------
if not st.session_state.logged_in:

    st.title("🎓 Job Role Prediction System")

    option = st.radio("Choose Option", ["Login", "Register"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if option == "Register":

        if st.button("Register"):

            if username in users:
                st.error("User already exists")

            elif username == "" or password == "":
                st.error("Fields cannot be empty")

            else:
                users[username] = password
                save_users(users)
                st.success("Registration successful")

    if option == "Login":

        if st.button("Login"):

            if username in users and users[username] == password:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()

            else:
                st.error("Invalid username or password")

    st.divider()

    # -----------------------------
    # Google Login
    # -----------------------------
    st.subheader("Or Login with Google")

    result = oauth2.authorize_button(
        name="Sign in with Google",
        redirect_uri="http://localhost:8501",
        scope="openid email profile",
        key="google",
    )

    if result:

        user_email = result["token"]["email"]

        # Save Google user
        if user_email not in users:
            users[user_email] = "google_auth"
            save_users(users)

        st.session_state.logged_in = True
        st.session_state.username = user_email
        st.rerun()

# -----------------------------
# MAIN APPLICATION
# -----------------------------
else:

    username = st.session_state.username

    st.sidebar.title(f"👋 {username}")

    if st.sidebar.button("Dashboard"):
        st.session_state.page = "dashboard"

    if st.sidebar.button("Predict Job"):
        st.session_state.page = "predict"

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    # -----------------------------
    # DASHBOARD
    # -----------------------------
    if st.session_state.page == "dashboard":

        st.title("📊 Prediction Dashboard")

        user_history = predictions.get(username, [])

        if not user_history:
            st.info("No predictions yet")

        else:
            history_df = pd.DataFrame(user_history)
            st.table(history_df)

    # -----------------------------
    # PREDICTION PAGE
    # -----------------------------
    if st.session_state.page == "predict":

        st.title("🔮 Predict Job Role")

        degree = st.selectbox(
            "Degree",
            sorted(df["Degree"].unique())
        )

        specialization = st.selectbox(
            "Specialization",
            sorted(df[df["Degree"] == degree]["Specialization"].unique())
        )

        cgpa = st.number_input(
            "CGPA",
            min_value=0.0,
            max_value=10.0,
            step=0.1
        )

        if st.button("Predict"):

            res = requests.post(
                "http://localhost:5000/predict",
                json={
                    "degree": degree,
                    "specialization": specialization,
                    "cgpa": cgpa
                }
            )

            job = res.json()["message"]

            st.success(f"Predicted Job Role: {job}")

            # Save prediction
            record = {
                "Degree": degree,
                "Specialization": specialization,
                "CGPA": cgpa,
                "Prediction": job
            }

            if username not in predictions:
                predictions[username] = []

            predictions[username].append(record)

            save_predictions(predictions)