# Import necessary libraries
from fastapi import FastAPI
import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Get current file directory

# Load the trained models and encoders
with open(os.path.join(BASE_DIR, "lr_model.pkl"), "rb") as f:
    lr_model = pickle.load(f)

with open(os.path.join(BASE_DIR, "rf_bloodstream.pkl"), "rb") as f:
    rf_bloodstream = pickle.load(f)

with open(os.path.join(BASE_DIR, "rf_reaction.pkl"), "rb") as f:
    rf_reaction = pickle.load(f)

with open(os.path.join(BASE_DIR, "le_skin_type.pkl"), "rb") as f:
    le_skin_type = pickle.load(f)

with open(os.path.join(BASE_DIR, "le_bloodstream_mixing.pkl"), "rb") as f:
    le_bloodstream_mixing = pickle.load(f)

with open(os.path.join(BASE_DIR, "le_skin_reaction.pkl"), "rb") as f:
    le_skin_reaction = pickle.load(f)

# Create FastAPI app
app = FastAPI()

# # Define request model
# class PredictionInput(BaseModel):
#     temperature: float
#     density: float
#     age: int
#     skin_type: str  # "dry" or "oily"

# Function to predict depth and time
def predict_depth_time(temp, density):
    prediction = lr_model.predict([[temp, density]])
    depth, time = prediction[0]
    return round(depth, 2), round(time, 2)

# Function to predict bloodstream mixing and skin reaction
def predict_reaction_and_mixing(depth, time, skin_type, age):
    # Encode skin type
    skin_type_encoded = le_skin_type.transform([skin_type])[0]
    input_data = [[depth, time, skin_type_encoded, age]]
    
    # Predict bloodstream mixing
    mixing_pred = rf_bloodstream.predict(input_data)[0]
    mixing_result = le_bloodstream_mixing.inverse_transform([mixing_pred])[0]

    # Predict skin reaction
    reaction_pred = rf_reaction.predict(input_data)[0]
    reaction_result = le_skin_reaction.inverse_transform([reaction_pred])[0]

    return mixing_result, reaction_result

# API endpoint for predictions
@app.get("/predict")
def predict_results(temperature: float, density: float, age: int, skin_type: str):
    # Step 1: Predict depth and time
    depth, time = predict_depth_time(temperature, density)

    # Step 2: Predict bloodstream mixing and skin reaction
    mixing, reaction = predict_reaction_and_mixing(depth, time, skin_type, age)

    return {
        "predictedDepthmm": depth,
        "timeToReach": time,
        "bloodstreamMixing": mixing,
        "skinReaction": reaction
    }
