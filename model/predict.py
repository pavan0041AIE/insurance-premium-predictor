import pandas as pd
import pickle
# import the ML modle
with open('model/model.pkl','rb') as f:
    model = pickle.load(f)

# ML Flow
MODEL_VERSION ='1.0.0'

# Get class labls from model (important for matching probalities to class names)
class_labels = model.classes_.tolist()

def predict_output(user_input:dict):

    df = pd.DataFrame([user_input])
    # predict class
    predicted_class = model.predict(df)[0]

    # get Probabilities for all class
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    # create mapping {class mname : probability}
    class_probs = dict(zip(class_labels,map(lambda p: round(p,4),probabilities)))
    return {
        "response": predicted_class,
        "confidance":round(confidence,4),
        "class_prbabities":class_probs
    }






