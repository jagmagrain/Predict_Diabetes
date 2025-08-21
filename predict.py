import numpy as np
import joblib
# dmodel = joblib.load('saved/DT_Diabetes.pkl')
def predict_diabetes(input):
    dmodel = joblib.load('saved/DT_Diabetes.pkl')
    result = dmodel.predict(input)

    return result
    