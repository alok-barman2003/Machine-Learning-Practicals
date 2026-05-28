import streamlit
import joblib
import numpy

# Model Loading
model= joblib.load('ckd_model.pkl')
le= joblib.load('label_ckd.pkl')

# title
st.title("👨‍⚕️ Chronic Disease Detection 👩‍⚕️")
st.write("Enter the Details")


# input fields
age= st.numbel_input("Age ", min_value= 10, max_value= 85, value= 48)
bp= st.number_input("Blood Pressure (mmHg) ", min_value= 50, max_value= 180, value= 68)
sg= st.number_input("Specific Gravity (urine) ", min_value= 1.005, max_value= 1.025, value= 1.015)
al= st.number_input("Albumin (protein in urine) ", min_value= 0, max_value= 5, value= 3)
su= st.number_input("Sugar (in urine) ", min_value= 0, max_value= 5, value= 0.00)
rbc= st.number_input("Red Blood Cells", min_value= 1, max_value= 2, value= 1)
pc= st.number_input("Pus Cells ", min_value= 1, max_value= 2, value= 0)
pcc= st.number_input("Pus Cells Clumps ", min_value= 1, max_value= 2, value= 0)
ba= st.number_input("Bacteria ", min_value= 1, max_value= 2, value= 0)
bgr= st.number_input("Blood Glucose Random (mg/dL) ", min_value= 70, max_value= 400, value= 122)
bu= st.number_input("Blood Urea (mmg/dL) ", min_value= 50, max_value= 180, value= 68)
sc= st.number_input("Serum Creatinine (mmg/dL) ", min_value= 10, max_value= 250, value= 42)
sod= st.number_input("Sodium (mEq/L) ", min_value= 4, max_value= 163, value= 136)
pot= st.number_input("Potassium (mEq/L) ", min_value= 2.5, max_value= 10, value= 4.7)
hemo= st.number_input("Hemoglobin (g/dL) ", min_value= 3.1, max_value= 17.8, value= 12.6)
pcv= st.number_input("Packed Cell Volume (%) ", min_value= 9, max_value= 54, value= 39)
wbcc= st.number_input("White Blood Cell Count ", min_value= 2200, max_value= 25000, value= 7900)
rbcc= st.number_input("Red Blood Cell Count ", min_value= 2.1, max_value= 8.0, value= 3.9)
htn= st.number_input("Hypertension ", min_value= 1, max_value= 2, value= 0)
dm= st.number_input( "Diabetes Mellitus", min_value= 1, max_value= 2, value= 0)


cad= st.number_input("Blood Pressure (mmHg) ", min_value= 50, max_value= 180, value= 68)
appet= st.number_input("Blood Pressure (mmHg) ", min_value= 50, max_value= 180, value= 68)
pe= st.number_input("Blood Pressure (mmHg) ", min_value= 50, max_value= 180, value= 68)
ane= st.number_input("Blood Pressure (mmHg) ", min_value= 50, max_value= 180, value= 68)

# pediction

