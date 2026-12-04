import datetime

import joblib
import numpy as np
import pandas as pd
import streamlit as st


LOCATIONS = [
    "Adelaide", "Albany", "Albury", "AliceSprings", "BadgerysCreek", "Ballarat",
    "Bendigo", "Brisbane", "Cairns", "Canberra", "Cobar", "CoffsHarbour",
    "Dartmoor", "Darwin", "GoldCoast", "Hobart", "Katherine", "Launceston",
    "Melbourne", "MelbourneAirport", "Mildura", "Moree", "MountGambier",
    "MountGinini", "Newcastle", "Nhil", "NorahHead", "NorfolkIsland",
    "Nuriootpa", "PearceRAAF", "Penrith", "Perth", "PerthAirport", "Portland",
    "Richmond", "Sale", "SalmonGums", "Sydney", "SydneyAirport", "Townsville",
    "Tuggeranong", "Uluru", "WaggaWagga", "Walpole", "Watsonia", "Williamtown",
    "Witchcliffe", "Wollongong", "Woomera",
]

WIND_DIRS = [
    "E", "ENE", "ESE", "N", "NE", "NNE", "NNW", "NW",
    "S", "SE", "SSE", "SSW", "SW", "W", "WNW", "WSW",
]


def prepare_features(data: pd.DataFrame) -> pd.DataFrame:
    features = data.copy()
    if "Date" in features.columns:
        date_values = pd.to_datetime(features["Date"], errors="coerce")
        features["Month"] = date_values.dt.month.fillna(1).astype(int)
        features["Season"] = features["Month"].map({
            12: "Summer", 1: "Summer", 2: "Summer",
            3: "Autumn", 4: "Autumn", 5: "Autumn",
            6: "Winter", 7: "Winter", 8: "Winter",
            9: "Spring", 10: "Spring", 11: "Spring",
        }).fillna("Unknown")
        features = features.drop(columns=["Date"])

    if {"MaxTemp", "MinTemp"}.issubset(features.columns):
        features["TempRange"] = features["MaxTemp"] - features["MinTemp"]
    if {"Humidity3pm", "Humidity9am"}.issubset(features.columns):
        features["HumidityDiff"] = features["Humidity3pm"] - features["Humidity9am"]
    if {"Pressure3pm", "Pressure9am"}.issubset(features.columns):
        features["PressureDiff"] = features["Pressure3pm"] - features["Pressure9am"]
    return features


@st.cache_resource
def load_model_artifact(path: str = "best_weather_model.pkl"):
    return joblib.load(path)


artifact = load_model_artifact()
model = artifact["model"]
feature_columns = artifact["feature_columns"]

st.title("Prediksi Cuaca")
st.write(
    "Perkirakan kemungkinan hujan esok hari berdasarkan pengamatan cuaca "
    "hari ini di Australia."
)

with st.form("weather_prediction_form"):
    st.subheader("Data Pengamatan Cuaca Hari Ini")
    col1, col2, col3 = st.columns(3)

    with col1:
        date_val = st.date_input("Tanggal Pengamatan", value=datetime.date(2026, 6, 15))
        location = st.selectbox(
            "Lokasi Stasiun (Location)",
            options=LOCATIONS,
            index=LOCATIONS.index("Sydney"),
        )
        rain_today = st.selectbox(
            "Apakah Hari Ini Hujan? (RainToday)", options=["No", "Yes"], index=0
        )
        rainfall = st.number_input(
            "Curah Hujan Hari Ini (mm)",
            min_value=0.0,
            max_value=400.0,
            value=0.0,
            step=0.2,
        )
        min_temp = st.number_input(
            "Suhu Minimum (°C)",
            min_value=-15.0,
            max_value=45.0,
            value=12.0,
            step=0.5,
        )
        max_temp = st.number_input(
            "Suhu Maksimum (°C)",
            min_value=-10.0,
            max_value=55.0,
            value=22.0,
            step=0.5,
        )

    with col2:
        temp_9am = st.number_input(
            "Suhu Jam 09:00 (°C)",
            min_value=-15.0,
            max_value=45.0,
            value=16.5,
            step=0.5,
        )
        temp_3pm = st.number_input(
            "Suhu Jam 15:00 (°C)",
            min_value=-15.0,
            max_value=50.0,
            value=21.0,
            step=0.5,
        )
        humidity_9am = st.slider("Kelembapan Jam 09:00 (%)", 0, 100, 68)
        humidity_3pm = st.slider("Kelembapan Jam 15:00 (%)", 0, 100, 52)
        pressure_9am = st.number_input(
            "Tekanan Udara Jam 09:00 (hPa)",
            min_value=970.0,
            max_value=1050.0,
            value=1017.5,
            step=0.5,
        )
        pressure_3pm = st.number_input(
            "Tekanan Udara Jam 15:00 (hPa)",
            min_value=970.0,
            max_value=1050.0,
            value=1015.0,
            step=0.5,
        )

    with col3:
        wind_gust_dir = st.selectbox(
            "Arah Hembusan Angin Terkuat",
            options=WIND_DIRS,
            index=WIND_DIRS.index("W"),
        )
        wind_gust_speed = st.number_input(
            "Kecepatan Hembusan Angin (km/h)",
            min_value=0.0,
            max_value=150.0,
            value=39.0,
            step=1.0,
        )
        wind_dir_9am = st.selectbox(
            "Arah Angin Jam 09:00",
            options=WIND_DIRS,
            index=WIND_DIRS.index("N"),
        )
        wind_speed_9am = st.number_input(
            "Kecepatan Angin Jam 09:00 (km/h)",
            min_value=0.0,
            max_value=130.0,
            value=14.0,
            step=1.0,
        )
        wind_dir_3pm = st.selectbox(
            "Arah Angin Jam 15:00",
            options=WIND_DIRS,
            index=WIND_DIRS.index("WNW"),
        )
        wind_speed_3pm = st.number_input(
            "Kecepatan Angin Jam 15:00 (km/h)",
            min_value=0.0,
            max_value=130.0,
            value=19.0,
            step=1.0,
        )

    submitted = st.form_submit_button(
        "🔍 Prediksi Cuaca Besok", use_container_width=True
    )

if submitted:
    raw_data = pd.DataFrame([{
        "Date": str(date_val),
        "Location": location,
        "MinTemp": min_temp,
        "MaxTemp": max_temp,
        "Rainfall": rainfall,
        "WindGustDir": wind_gust_dir,
        "WindGustSpeed": wind_gust_speed,
        "WindDir9am": wind_dir_9am,
        "WindDir3pm": wind_dir_3pm,
        "WindSpeed9am": wind_speed_9am,
        "WindSpeed3pm": wind_speed_3pm,
        "Humidity9am": humidity_9am,
        "Humidity3pm": humidity_3pm,
        "Pressure9am": pressure_9am,
        "Pressure3pm": pressure_3pm,
        "Temp9am": temp_9am,
        "Temp3pm": temp_3pm,
        "RainToday": rain_today,
    }])

    feature_data = prepare_features(raw_data)
    for column in feature_columns:
        if column not in feature_data.columns:
            feature_data[column] = np.nan
    feature_data = feature_data[feature_columns]

    prediction = model.predict(feature_data)[0]
    rain_probability = float(model.predict_proba(feature_data)[0][1])

    st.divider()
    if prediction == 1:
        st.error(
            f"☔ **Besok Diprediksi HUJAN (Yes)** — "
            f"Probabilitas hujan: **{rain_probability:.1%}**"
        )
    else:
        st.success(
            f"☀️ **Besok Diprediksi TIDAK HUJAN (No)** — "
            f"Probabilitas hujan: **{rain_probability:.1%}**"
        )