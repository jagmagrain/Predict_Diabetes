import streamlit as st
import numpy as np
import joblib

from predict import predict_diabetes

st.title('Diabetes Prediction App')
st.write('Input your data check your diabetes:')

glucose = st.number_input('Enter Glucose Lavel:', 0, 400, 100)
dfp = st.number_input('Enter DFP:', 0, 10, 0)
age = st.number_input('Enter Age:', 20, 80, 50)


if st.button('Predict'):
    input_data = [[glucose, dfp, age]]

    prediction = predict_diabetes(input_data)
    print(prediction)

    if prediction[0] ==0:
        st.success('No Diabetes, Yahooo')
        st.balloons()
    else:
        st.warning('Chance of Diabetes, See your doctor!')