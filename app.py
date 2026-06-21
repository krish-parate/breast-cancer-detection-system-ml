import streamlit as st
from predict import predict_cancer

st.set_page_config(
    page_title="Breast Cancer Detection",
    page_icon="",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

/* Main Background */
.main {
    background-color: #f8fafc;
}

/* Page Layout */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Title */
h1 {
    color: #1F4E79;
    text-align: center;
    font-weight: 700;
}

/* Subtitle */
h4 {
    text-align: center;
    color: #6b7280;
}

/* Input Boxes */
[data-testid="stNumberInput"] {
    background-color: #eef5ff;
    border: 1px solid #d0e3ff;
    border-radius: 12px;
    padding: 6px;
    margin-bottom: 8px;
}

/* Input Hover */
[data-testid="stNumberInput"]:hover {
    border: 1px solid #4F8BF9;
}

/* Predict Button */
.stButton > button {
    width: 100%;
    background-color: #4F8BF9;
    color: white;
    font-size: 18px;
    font-weight: bold;
    height: 55px;
    border-radius: 12px;
    border: none;
    transition: 0.3s ease;
}

/* Button Hover */
.stButton > button:hover {
    background-color: #3A73D9;
    color: white;
}

/* Success Message */
.stSuccess {
    border-radius: 12px;
}

/* Error Message */
.stError {
    border-radius: 12px;
}

/* Horizontal Line */
hr {
    border: 1px solid #dfe6ee;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# Header
st.title(" Breast Cancer Detection System")

    


st.markdown("---")

feature_names = [
    "Mean Radius", "Mean Texture", "Mean Perimeter",
    "Mean Area", "Mean Smoothness", "Mean Compactness",
    "Mean Concavity", "Mean Concave Points", "Mean Symmetry",
    "Mean Fractal Dimension", "Radius Error", "Texture Error",
    "Perimeter Error", "Area Error", "Smoothness Error",
    "Compactness Error", "Concavity Error", "Concave Points Error",
    "Symmetry Error", "Fractal Dimension Error", "Worst Radius",
    "Worst Texture", "Worst Perimeter", "Worst Area",
    "Worst Smoothness", "Worst Compactness", "Worst Concavity",
    "Worst Concave Points", "Worst Symmetry", "Worst Fractal Dimension"
]

features = []

col1, col2, col3 = st.columns(3)

for i, feature in enumerate(feature_names):

    if i % 3 == 0:
        with col1:
            value = st.number_input(feature, min_value=0.0, value=0.0)

    elif i % 3 == 1:
        with col2:
            value = st.number_input(feature, min_value=0.0, value=0.0)

    else:
        with col3:
            value = st.number_input(feature, min_value=0.0, value=0.0)

    features.append(value)

st.markdown("<br>", unsafe_allow_html=True)

if st.button("🔍 Predict Cancer"):

    result = predict_cancer(features)

    st.markdown("---")

    if "Benign" in result:
        st.success(f"✅ Prediction Result: {result}")

    else:
        st.error(f"⚠️ Prediction Result: {result}")

st.markdown("---")
