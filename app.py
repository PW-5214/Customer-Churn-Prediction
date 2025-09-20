import streamlit as st
import numpy as np
import pandas as pd
import pickle
from tensorflow.keras.models import load_model


# Load models and preprocessors
model = load_model('churn_model.h5')

with open('scaler.pkl', 'rb') as file:
    scaler = pickle.load(file)

with open('le_gender.pkl', 'rb') as file:
    le_gender = pickle.load(file)

with open('ohe.pkl', 'rb') as file:
    ohe_geo = pickle.load(file)

# Streamlit UI
st.title("Customer Churn Prediction")

geography = st.selectbox('Geography', ohe_geo.categories_[0])
gender = st.selectbox('Gender', le_gender.classes_)
age = st.slider("Age", 18, 92)
balance = st.number_input("Balance")
credit_score = st.number_input("Credit Score")
estimated_salary = st.number_input("Estimated Salary")
tenure = st.slider('Tenure', 0, 10)
num_of_products = st.slider("Number of Products", 1, 4)
has_cr_card = st.selectbox('Has Credit Card', [0, 1])
is_active_member = st.selectbox('Is Active Member', [0, 1])

# Prepare input data

input_data = pd.DataFrame({
    'CreditScore': [credit_score],
    'Gender': [le_gender.transform([gender])[0]],
    'Age': [age],
    'Tenure': [tenure],
    'Balance': [balance],
    'NumOfProducts': [num_of_products],
    'HasCrCard': [has_cr_card],
    'IsActiveMember': [is_active_member],
    'EstimatedSalary': [estimated_salary]
})

# One-Hot Encode Geography properly (pass as DataFrame with correct column name)
geo_encode = ohe_geo.transform(pd.DataFrame([[geography]], columns=["Geography"])).toarray()
geo_df = pd.DataFrame(geo_encode, columns=ohe_geo.get_feature_names_out(["Geography"]))

# Combine all features
input_data = pd.concat([input_data.reset_index(drop=True), geo_df], axis=1)

# Scale data
input_data_scaled = scaler.transform(input_data)

input_array = np.array(input_data_scaled, dtype=np.float32)


# Predict churn
pred = model.predict(input_array)
pred_prob = pred[0][0]

st.write(f"Churn Probability: {pred_prob*100:.2f}%")

if pred_prob > 0.5:
    st.write("The customer is likely to churn")
else:
    st.write("The customer is not likely to churn")
