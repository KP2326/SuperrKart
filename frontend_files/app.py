# SuperKart Sales Forecast - Streamlit frontend
import os
import io
import requests
import pandas as pd
import streamlit as st

# URL of the deployed Flask backend Space. Set API_URL on the Space to override this default.
API_URL = os.getenv("API_URL", "https://REPLACE-WITH-YOUR-BACKEND-SPACE.hf.space")

st.set_page_config(page_title="SuperKart Sales Forecast", page_icon="cart", layout="centered")
st.title("SuperKart Sales Forecast")
st.write("Predict the total sales revenue of a product at a store.")

tab_single, tab_batch = st.tabs(["Single prediction", "Batch prediction"])

with tab_single:
    c1, c2 = st.columns(2)
    with c1:
        product_weight = st.number_input("Product Weight", 1.0, 50.0, 12.66)
        product_area = st.number_input("Product Allocated Area", 0.0, 1.0, 0.03, format="%.3f")
        product_mrp = st.number_input("Product MRP", 1.0, 500.0, 117.08)
        store_age = st.number_input("Store Age (years)", 0, 60, 16)
        sugar = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
    with c2:
        id_char = st.selectbox("Product Id Category", ["FD", "NC", "DR"])
        type_cat = st.selectbox("Product Type Category", ["Perishables", "Non Perishables"])
        store_size = st.selectbox("Store Size", ["Small", "Medium", "High"])
        city = st.selectbox("Store Location City Type", ["Tier 1", "Tier 2", "Tier 3"])
        store_type = st.selectbox("Store Type",
            ["Departmental Store", "Supermarket Type1", "Supermarket Type2", "Food Mart"])

    if st.button("Predict sales"):
        payload = {
            "Product_Weight": product_weight, "Product_Allocated_Area": product_area,
            "Product_MRP": product_mrp, "Store_Age_Years": store_age,
            "Product_Sugar_Content": sugar, "Product_Id_char": id_char,
            "Product_Type_Category": type_cat, "Store_Size": store_size,
            "Store_Location_City_Type": city, "Store_Type": store_type,
        }
        try:
            r = requests.post(API_URL + "/v1/predict", json=payload, timeout=30)
            st.success("Predicted sales: " + str(r.json()["prediction"]))
        except Exception as e:
            st.error("Could not reach the API at " + API_URL + " -> " + str(e))

with tab_batch:
    up = st.file_uploader("Upload a CSV with the feature columns", type="csv")
    if up is not None and st.button("Run batch prediction"):
        raw = up.getvalue()
        try:
            r = requests.post(API_URL + "/v1/predictbatch", files={"file": raw}, timeout=60)
            preds = r.json()
            out = pd.read_csv(io.BytesIO(raw))
            out["Predicted_Sales"] = list(preds.values())
            st.dataframe(out)
            st.download_button("Download predictions", out.to_csv(index=False), "predictions.csv")
        except Exception as e:
            st.error("Could not reach the API at " + API_URL + " -> " + str(e))
