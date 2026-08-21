import streamlit as st
import pandas as pd
import joblib
from pathlib import Path


st.set_page_config(
    page_title="Concrete Strength Predictor",
    page_icon="🏗️",
    layout="wide"
)


model = joblib.load(
    "C:/Users/hamid/OneDrive/Desktop/Concrete_Compressive_Strength_ML_Project/models/concrete_strength_model.pkl"
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🏗️ Concrete Compressive Strength Predictor")

st.markdown(
    """
    ### AI-Driven Concrete Strength Prediction

    This application uses a machine-learning regression model to
    estimate concrete compressive strength from mixture composition
    and curing age.
    """
)

st.caption("Developed by Hamid Kofi Abdul")

st.divider()


# --------------------------------------------------
# INPUT PARAMETERS
# --------------------------------------------------

st.header("Concrete Mix Parameters")

st.write(
    "Enter values within the range represented in the training dataset."
)

col1, col2 = st.columns(2)


with col1:

    cement = st.number_input(
        "Cement (kg/m³)",
        min_value=102.0,
        max_value=540.0,
        value=300.0
    )

    slag = st.number_input(
        "Blast Furnace Slag (kg/m³)",
        min_value=0.0,
        max_value=359.4,
        value=100.0
    )

    fly_ash = st.number_input(
        "Fly Ash (kg/m³)",
        min_value=0.0,
        max_value=200.1,
        value=0.0
    )

    water = st.number_input(
        "Water (kg/m³)",
        min_value=121.75,
        max_value=247.0,
        value=180.0
    )


with col2:

    superplasticizer = st.number_input(
        "Superplasticizer (kg/m³)",
        min_value=0.0,
        max_value=32.2,
        value=5.0
    )

    coarse_aggregate = st.number_input(
        "Coarse Aggregate (kg/m³)",
        min_value=801.0,
        max_value=1145.0,
        value=1000.0
    )

    fine_aggregate = st.number_input(
        "Fine Aggregate (kg/m³)",
        min_value=594.0,
        max_value=992.6,
        value=750.0
    )

    age = st.number_input(
        "Age (days)",
        min_value=1.0,
        max_value=365.0,
        value=28.0
    )


st.divider()


# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if st.button(
    "🔍 Predict Compressive Strength",
    use_container_width=True
):

    new_concrete = pd.DataFrame({

        "Cement (component 1)(kg in a m^3 mixture)": [cement],

        "Blast Furnace Slag (component 2)(kg in a m^3 mixture)": [slag],

        "Fly Ash (component 3)(kg in a m^3 mixture)": [fly_ash],

        "Water  (component 4)(kg in a m^3 mixture)": [water],

        "Superplasticizer (component 5)(kg in a m^3 mixture)": [
            superplasticizer
        ],

        "Coarse Aggregate  (component 6)(kg in a m^3 mixture)": [
            coarse_aggregate
        ],

        "Fine Aggregate (component 7)(kg in a m^3 mixture)": [
            fine_aggregate
        ],

        "Age (day)": [age]
    })

    prediction = model.predict(new_concrete)

    st.subheader("Prediction Result")

    st.metric(
        label="Estimated Compressive Strength",
        value=f"{prediction[0]:.2f} MPa"
    )

    st.success(
        "Prediction generated successfully."
    )


st.divider()

st.caption(
    "Concrete Compressive Strength ML Project | Hamid Kofi Abdul"
)