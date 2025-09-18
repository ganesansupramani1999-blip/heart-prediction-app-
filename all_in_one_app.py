import streamlit as st
import joblib

# Load models
heart_model = joblib.load("heart_model.pkl")
diabetes_model = joblib.load("diabetes_model.pkl")
kidney_model = joblib.load("kidney_model.pkl")
hypertension_model = joblib.load("hypertension_model.pkl")

# Sidebar navigation
st.sidebar.title("Health AI App")
option = st.sidebar.radio(
    "Choose a Prediction Model:",
    ["Home", "Heart Disease", "Diabetes", "Kidney Disease", "Hypertension"]
)


# Home Page
if option == "Home":
    st.title("🏥 Health Prediction App")
    st.write("""
    Welcome to the **Health Prediction App** 🎉  

    This app helps you predict the **risk** of:  
    - ❤️ Heart Disease  
    - 🍬 Diabetes  
    - 🩺 Kidney Disease  
    - 💓 Hypertension  

    ### 👉 How to use:
    1. Select a disease from the sidebar.  
    2. Enter the required medical values (age, blood pressure, sugar, etc.).  
    3. Click **Predict** to see if you are at **Risk** or **No Risk**.  
    """)
# ---------------- HEART DISEASE ----------------
elif option == "Heart Disease":
    st.title("❤️ Heart Disease Prediction")

    age = st.number_input("Age", 1, 120, 45)
    sex = st.selectbox("Sex (0=Female, 1=Male)", [0, 1])
    cp = st.selectbox("Chest Pain Type (0-3)", [0, 1, 2, 3])
    trestbps = st.number_input("Resting Blood Pressure", 80, 200, 120)
    chol = st.number_input("Cholesterol", 100, 600, 200)
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (1=True, 0=False)", [0, 1])
    restecg = st.selectbox("Resting ECG (0-2)", [0, 1, 2])
    thalach = st.number_input("Max Heart Rate Achieved", 60, 250, 150)
    exang = st.selectbox("Exercise Induced Angina (0=No, 1=Yes)", [0, 1])
    oldpeak = st.number_input("Oldpeak (ST depression)", 0.0, 10.0, 1.0, format="%.1f")
    slope = st.selectbox("ST Slope (0-2)", [0, 1, 2])
    ca = st.selectbox("Number of Major Vessels (0-3)", [0, 1, 2, 3])
    thal = st.selectbox("Thal (0=Normal, 1=Fixed, 2=Reversible)", [0, 1, 2])

    heart_input = [[age, sex, cp, trestbps, chol, fbs, restecg,
                    thalach, exang, oldpeak, slope, ca, thal]]

    if st.button("Predict Heart Disease"):
        pred = heart_model.predict(heart_input)[0]
        st.write("### Result:", "⚠️ High Risk" if pred == 1 else "✅ Low Risk")

# ---------------- DIABETES ----------------
elif option == "Diabetes":
    st.title("🩸 Diabetes Prediction")

    preg = st.number_input("Pregnancies", 0, 20, 1)
    glucose = st.number_input("Glucose", 0, 300, 120)
    bp = st.number_input("Blood Pressure", 0, 200, 70)
    skin = st.number_input("Skin Thickness", 0, 100, 20)
    insulin = st.number_input("Insulin", 0, 900, 80)
    bmi = st.number_input("BMI", 0.0, 70.0, 25.0, format="%.1f")
    dpf = st.number_input("Diabetes Pedigree Function", 0.0, 3.0, 0.5, format="%.2f")
    age_dia = st.number_input("Age", 1, 120, 33)

    diabetes_input = [[preg, glucose, bp, skin, insulin, bmi, dpf, age_dia]]

    if st.button("Predict Diabetes"):
        pred = diabetes_model.predict(diabetes_input)[0]
        st.write("### Result:", "⚠️ High Risk" if pred == 1 else "✅ Low Risk")

# ---------------- KIDNEY DISEASE ----------------
elif option == "Kidney Disease":
    st.title("🧬 Kidney Disease Prediction")

    age_k = st.number_input("Age", 1, 120, 50)
    bp_k = st.number_input("Blood Pressure", 50, 180, 80)
    sg = st.selectbox("Specific Gravity", [1.005, 1.010, 1.015, 1.020, 1.025])
    al = st.number_input("Albumin", 0, 5, 0)
    su = st.number_input("Sugar", 0, 5, 0)
    rbc = st.selectbox("Red Blood Cells (0=Normal, 1=Abnormal)", [0, 1])
    pc = st.selectbox("Pus Cell (0=Normal, 1=Abnormal)", [0, 1])
    pcc = st.selectbox("Pus Cell Clumps (0=No, 1=Yes)", [0, 1])
    ba = st.selectbox("Bacteria (0=No, 1=Yes)", [0, 1])
    bgr = st.number_input("Blood Glucose Random", 50, 500, 120)
    bu = st.number_input("Blood Urea", 1, 300, 40)
    sc = st.number_input("Serum Creatinine", 0.0, 15.0, 1.2, format="%.1f")
    sod = st.number_input("Sodium", 100, 160, 135)
    pot = st.number_input("Potassium", 2.0, 7.0, 4.5, format="%.1f")
    hemo = st.number_input("Hemoglobin", 3.0, 17.0, 13.0, format="%.1f")
    pcv = st.number_input("Packed Cell Volume", 20, 60, 40)
    wc = st.number_input("White Blood Cell Count", 2000, 20000, 8000)
    rc = st.number_input("Red Blood Cell Count", 2.5, 8.0, 5.0, format="%.1f")
    htn = st.selectbox("Hypertension (0=No, 1=Yes)", [0, 1])
    dm = st.selectbox("Diabetes Mellitus (0=No, 1=Yes)", [0, 1])
    cad = st.selectbox("Coronary Artery Disease (0=No, 1=Yes)", [0, 1])
    appet = st.selectbox("Appetite (0=Poor, 1=Good)", [0, 1])
    pe = st.selectbox("Pedal Edema (0=No, 1=Yes)", [0, 1])
    ane = st.selectbox("Anemia (0=No, 1=Yes)", [0, 1])

    kidney_input = [[age_k, bp_k, sg, al, su, rbc, pc, pcc, ba, bgr, bu, sc,
                     sod, pot, hemo, pcv, wc, rc, htn, dm, cad, appet, pe, ane]]

    if st.button("Predict Kidney Disease"):
        pred = kidney_model.predict(kidney_input)[0]
        st.write("### Result:", "⚠️ High Risk" if pred == 1 else "✅ Low Risk")

# ---------------- HYPERTENSION ----------------
elif option == "Hypertension":
    st.title("💓 Hypertension Prediction")

    age_h = st.number_input("Age", 1, 120, 40)
    bmi_h = st.number_input("BMI", 10.0, 60.0, 25.0, format="%.1f")
    smoke = st.selectbox("Smoking (0=No, 1=Yes)", [0, 1])
    alcohol = st.selectbox("Alcohol Intake (0=No, 1=Yes)", [0, 1])
    heartrate = st.number_input("Heart Rate", 40, 200, 80)

    hypertension_input = [[age_h, bmi_h, smoke, alcohol, heartrate]]

    if st.button("Predict Hypertension"):
        pred = hypertension_model.predict(hypertension_input)[0]
        st.write("### Result:", "⚠️ High Risk" if pred == 1 else "✅ Low Risk")
