# from operator import gt, imod
import sklearn
from schema.userinput import UserInput
from model.predict import model
from schema.predictionResponse import PredictionResponse
from model.predict import predict_output,model,MODEL_VERSION

from fastapi import FastAPI
from fastapi.responses import JSONResponse

import pandas as pd


app = FastAPI()

# we make api home Page humane Readable
@app.get('/')
def home():
    return{'message':'Insurance Premium Prediction API'}

# Machine Readable
@app.get('/health')
def health_check():
    return {
        'status':'OK',
        'version':MODEL_VERSION,
        'model_loaded':model is not None
    }


# We now make Predicting end point
@app.post('/predict',response_model=PredictionResponse)

def predict_premium(data:UserInput):
    user_input = {
        'bmi':data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.lifestyle_risk,
        'city_tier':data.city_tier,
        'income_lpa':data.income_lpa,
        'occupation':data.occupation
    }

    try:
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200,content={'response':prediction})
    except Exception as e:
        return JSONResponse(status_code=500,content={'error':str(e)})
