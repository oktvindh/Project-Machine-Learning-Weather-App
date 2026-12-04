from pathlib import Path

import streamlit as st


st.title("Tentang Aplikasi")
st.write(
    "Aplikasi prediksi hujan esok hari menggunakan data pengamatan cuaca "
    "harian Australia dan model machine learning."
)
readme_path = Path(__file__).resolve().parents[1] / "README.md"
st.markdown(readme_path.read_text(encoding="utf-8"))