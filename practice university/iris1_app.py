import streamlit as st
import joblib
import numpy as np
from sklearn.preprocessing import LabelEncoder

le= LabelEncoder()

# load the model
model= joblib.load('iris_model.pkl')
le= joblib.load('label_encoder.pkl')

# title
st.title("🌸 Iris Flower Species Predictor")
st.write("Enter the flower measurements below to predict the species.")

# input fields
sepal_length= st.number_input("Sepal Length (cm)", min_value= 0.0, max_value= 10.0, value= 5.5)
sepal_width= st.number_input("Sepal Width (cm)", min_value= 0.0, max_value= 10.0, value= 3.22)
petal_length= st.number_input("Petal Length (cm)", min_value= 0.0, max_value= 10.0, value= 4.5)
petal_width= st.number_input("Petal Width (cm)", min_value= 0.0, max_value= 10.0, value= 1.5)

# prediction
if st.button ("🔍 Predict Species"):
    new_input= np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction= model.predict(new_input)
    predict_label= le.inverse_transform(prediction)
    st.success(f"🌼 Predicted Iris Species: **{predict_label[0]}**")