# SuperKart Sales Forecast - Flask backend
from flask import Flask, request, jsonify
import pandas as pd
import joblib

superkart_api = Flask("superkart_sales_forecast")

# load the serialized preprocessing + model pipeline once at startup
model = joblib.load("superkart_model.joblib")

# the exact columns the model was trained on
FEATURES = [
    "Product_Weight", "Product_Allocated_Area", "Product_MRP", "Store_Age_Years",
    "Product_Sugar_Content", "Product_Id_char", "Product_Type_Category",
    "Store_Size", "Store_Location_City_Type", "Store_Type",
]

@superkart_api.get("/")
def home():
    return "SuperKart Sales Forecast API is running. POST to /v1/predict or /v1/predictbatch."

@superkart_api.post("/v1/predict")
def predict():
    # single record sent as JSON
    data = request.get_json()
    X = pd.DataFrame([data])[FEATURES]
    prediction = float(model.predict(X)[0])
    return jsonify({"prediction": round(prediction, 2)})

@superkart_api.post("/v1/predictbatch")
def predict_batch():
    # a CSV file uploaded under the key "file"
    uploaded = request.files["file"]
    X = pd.read_csv(uploaded)[FEATURES]
    preds = model.predict(X)
    return jsonify({str(i): round(float(p), 2) for i, p in enumerate(preds)})

if __name__ == "__main__":
    superkart_api.run(host="0.0.0.0", port=7860)
