import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Page config
st.set_page_config(page_title="Insurance Cost Predictor", page_icon="💰", layout="centered")

# Custom CSS for beautiful UI
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #c9d6ff, #e2e2e2);
}
div.stButton > button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
    padding: 0.7em 1.5em;
    font-size: 18px;
}
div.stButton > button:hover {
    background-color: #45a049;
}
.card {
    background-color: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.15);
}
.title {
    text-align: center;
    font-size: 40px;
    color: #2b3a55;
    font-weight: 700;
    margin-bottom: 10px;
}
.subtext {
    text-align: center;
    font-size: 18px;
    color: #555;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>💰 Medical Insurance Cost Predictor</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtext'>Enter the details below to estimate medical insurance charges</p>", unsafe_allow_html=True)

# Card UI
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    age = st.slider("🔹 Age", 0, 100, 30)
    bmi = st.slider("🔹 BMI Value", 10.0, 60.0, 25.0)
    children = st.number_input("🔹 Number of Children", 0, 10, 0)
    smoker = st.radio("🔥 Smoker", ["yes", "no"])
    sex = st.radio("🧍 Sex", ["male", "female"])
    region = st.selectbox("🌎 Region", ["northeast", "northwest", "southeast", "southwest"])


    if st.button("Predict Insurance Charges"):
        # Convert values
        sex_male = 1 if sex == "male" else 0
        smoker_yes = 1 if smoker == "yes" else 0

        region_northwest = 1 if region == "northwest" else 0
        region_southeast = 1 if region == "southeast" else 0
        region_southwest = 1 if region == "southwest" else 0

        input_data = np.array([[age, bmi, children, sex_male, smoker_yes,
                                region_northwest, region_southeast, region_southwest]])

        prediction = model.predict(input_data)[0]
        st.success(f"💡 Estimated Annual Insurance Cost: ₹{prediction:,.2f} / year")

    st.markdown("</div>", unsafe_allow_html=True)
