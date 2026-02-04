import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Page Config
st.set_page_config(page_title="مقيّم السيارات الذكي", page_icon="🚗", layout="centered")

# Custom CSS for styling
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-size: 20px;
    }
    .big-font {
        font-size:30px !important;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🚗 مقيّم السيارات الذكي")
st.write("أدخل مواصفات سيارتك لنقوم بتوقع سعرها العادل باستخدام الذكاء الاصطناعي.")

# Load Model
@st.cache_resource
def load_model():
    try:
        model = joblib.load(r'\Users\mousa\Desktop\python_labs\CarPricePredictor\CarPricePredictor\car_price_model.pkl')
        return model
    except Exception as e:
        return None

model = load_model()

if model is None:
    st.error("⚠️ لم يتم العثور على ملف الموديل `car_price_model.pkl`. الرجاء تشغيل ملف `train_model.py` أولاً لتدريب الموديل.")
else:
    st.header("بيانات السيارة")
    
    col1, col2 = st.columns(2)
    
    with col1:
        brand = st.selectbox("الشركة المصنعة", ["Toyota", "Ford", "BMW", "Honda"])
        year = st.slider("سنة الصنع", 2010, 2026, 2020)
        
    with col2:
        condition = st.selectbox("حالة السيارة", ["Excellent", "Good", "Fair"])
        mileage = st.number_input("الممشى (كم)", min_value=0, max_value=500000, value=50000, step=1000)

    if st.button("💰 توقّع السعر"):
        # Prepare input data
        input_data = pd.DataFrame([{
            "Brand": brand,
            "Year": year,
            "Mileage": mileage,
            "Condition": condition
        }])
        
        # Predict
        prediction = model.predict(input_data)[0]
        
        st.success(f"السعر المتوقع هو: {int(prediction):,} ريال")
        
        if prediction > 100000:
            st.balloons()
