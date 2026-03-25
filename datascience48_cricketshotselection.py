import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("cricket_shot_selection_best_model.pkl")

st.set_page_config(page_title="Cricket Shot Selection Predictor", layout="centered")

st.title("🏏 Cricket Shot Selection Predictor (ML App)")
st.write("Fill in the details below to predict the shot type using a trained Machine Learning model.")

# Side-by-side UI layout
col1, col2 = st.columns(2)

with col1:
    bowler_type = st.selectbox("Bowler Type", [
        "Fast", "Medium", "Off Spin", "Leg Spin", "Left Arm Spin", "Left Arm Fast"
    ])

    ball_length = st.selectbox("Ball Length", [
        "Short", "Good", "Full", "Yorker", "Full Toss", "Back of Length"
    ])

    ball_line = st.selectbox("Ball Line", [
        "Off", "Middle", "Leg", "Wide Off", "Wide Leg"
    ])

    speed = st.slider("Speed (km/h)", 80, 160, 135)

    runs = st.number_input("Runs Scored on Previous Ball", 0, 6)

with col2:
    wicket = st.selectbox("Wicket Fallen?", [0, 1])

    field_placement = st.selectbox("Field Placement", [
        "Aggressive", "Defensive", "Balanced"
    ])

    angle = st.slider("Bat Angle (°)", 0.0, 90.0, 35.0)

    bounce = st.slider("Bounce (cm)", 20, 150, 70)

    field_positions = st.selectbox("Field Positions", [
        "Cover", "Mid On", "Mid Off", "Deep Point", "Slip", "Gully",
        "Third Man", "Fine Leg", "Square Leg", "Long On", "Long Off"
    ])

st.markdown("---")

if st.button("Predict Shot Type"):
    input_data = {
        "Bowler Type": bowler_type,
        "Ball Length": ball_length,
        "Ball Line": ball_line,
        "Speed (km/h)": int(speed),
        "Runs Scored": int(runs),
        "Wicket": int(wicket),
        "Field Placement": field_placement,
        "Angle": float(angle),
        "Bounce (cm)": int(bounce),
        "Field Positions": field_positions
    }

    df_input = pd.DataFrame([input_data])

    prediction = model.predict(df_input)[0]

    st.success(f"🏏 **Predicted Shot Type:** {prediction}")
