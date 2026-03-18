import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import pickle

# Load dataset
df = pd.read_csv("job_dataset.csv")

# Encode categorical columns
le_degree = LabelEncoder()
le_specialization = LabelEncoder()
le_jobrole = LabelEncoder()

df['Degree_enc'] = le_degree.fit_transform(df['Degree'])
df['Specialization_enc'] = le_specialization.fit_transform(df['Specialization'])
df['JobRole_enc'] = le_jobrole.fit_transform(df['JobRole'])

# Features & labels
X = df[['Degree_enc', 'Specialization_enc', 'CGPA']]
y = df['JobRole_enc']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train Decision Tree
model = DecisionTreeClassifier(max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Prediction function
def predict_job(degree, specialization, cgpa):
    degree_enc = le_degree.transform([degree])[0]
    specialization_enc = le_specialization.transform([specialization])[0]
    input_data = [[degree_enc, specialization_enc, cgpa]]
    pred = model.predict(input_data)[0]
    return le_jobrole.inverse_transform([pred])[0]


# -----------------------------
# Save Model Using Pickle
# -----------------------------
pickle.dump(model, open("job_model.pkl", "wb"))
pickle.dump(le_degree, open("le_degree.pkl", "wb"))
pickle.dump(le_specialization, open("le_specialization.pkl", "wb"))
pickle.dump(le_jobrole, open("le_jobrole.pkl", "wb"))

print("Model and encoders saved successfully.")