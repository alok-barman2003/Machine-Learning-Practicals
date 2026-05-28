import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
# from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


# Title
st.title("🌸 Iris Flower Species Predictor")
st.write("Enter the flower measurements below to predict the species.")

# Step 1: Load the data
data= pd.read_csv('iris.csv')

# step 2: Identify X and Y and load
x= data[['sepal length', 'sepal width', 'petal length', 'petal width']]
y= data['target']

# Label encoded the target
le= LabelEncoder()
y_encoded= le.fit_transform(y)

# step 3: train/test split
x_train, x_test, y_train, y_test= train_test_split(x, y_encoded, test_size=0.3, random_state=50)

# step 4: model training
model= LogisticRegression(multi_class='multinomial', solver='lbfgs')
model.fit(x_train, y_train)

# step 5: accuracy of the model
y_pred= model.predict(x_test)
acc= accuracy_score(y_test, y_pred)
st.write("Model accuracy on test data: ", round(acc * 100, 2), "%")

# input fields
sepal_length= st.number_input("Sepal Length (cm)", min_value= 0.0, max_value= 10.0, value= 5.1)
sepal_width= st.number_input("Sepal Width (cm)", min_value= 0.0, max_value= 10.0, value= 3.5)
petal_length= st.number_input("Petal Length (cm)", min_value= 0.0, max_value= 10.0, value= 1.4)
petal_width= st.number_input("Petal Width (cm)", min_value= 0.0, max_value= 10.0, value= 0.2)

# predict button
if st.button ("🔍 Predict Species"):
    new_input= np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction= model.predict(new_input)
    predicted_label= le.inverse_transform(prediction)
    st.success(f"🌼 Predicted Iris Species: **{predicted_label[0]} **")
