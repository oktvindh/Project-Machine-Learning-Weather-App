import joblib
import pandas as pd
import streamlit as st


@st.cache_resource
def load_model_artifact(path: str = "best_weather_model.pkl"):
    return joblib.load(path)


artifact = load_model_artifact()
best_model_name = artifact.get("best_model_name", "Model Terpilih")
test_metrics = artifact.get("test_metrics", [])

st.title("Informasi Algoritma")
st.write(
    "Aplikasi membandingkan beberapa algoritma klasifikasi untuk memperkirakan "
    "apakah hujan akan turun pada hari berikutnya."
)

st.subheader("Algoritma yang dibandingkan")
st.markdown(
    """
    - **Random Forest** menggabungkan prediksi banyak pohon keputusan untuk
      menghasilkan klasifikasi yang lebih stabil.
    - **Gradient Boosting** membangun model secara bertahap; setiap tahap
      berupaya memperbaiki kesalahan tahap sebelumnya.
    - **Decision Tree** menggunakan serangkaian aturan keputusan yang mudah
      diikuti untuk menentukan kelas prediksi.
    """
)

st.subheader("Model terpilih")
st.success(f"Model terbaik: **{best_model_name}**")
st.write(
    "Pemilihan model mengikuti hasil evaluasi pada data uji. F1-Score dan Recall "
    "membantu menilai keseimbangan performa dan kemampuan model menangkap "
    "kejadian hujan."
)

if test_metrics:
    st.subheader("Perbandingan metrik pada data uji")
    st.dataframe(
        pd.DataFrame(test_metrics),
        use_container_width=True,
        hide_index=True,
    )