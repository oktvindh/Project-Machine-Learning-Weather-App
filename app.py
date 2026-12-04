import streamlit as st


st.set_page_config(
    page_title="Prediksi Cuaca",
    page_icon="🌦️",
    layout="wide",
)

pages = [
    st.Page(
        "pages/1_Prediksi_Cuaca.py",
        title="Prediksi Cuaca",
        icon="🌦️",
        default=True,
    ),
    st.Page(
        "pages/2_Informasi_Algoritma.py",
        title="Informasi Algoritma",
        icon="🧠",
    ),
    st.Page(
        "pages/3_Tentang_Aplikasi.py",
        title="Tentang Aplikasi",
        icon="ℹ️",
    ),
]
page = st.navigation(pages, position="hidden")

with st.sidebar:
    logo_column, name_column = st.columns([1, 1.4], vertical_alignment="center")
    logo_column.image("assets/logo.png", width=64)
    name_column.markdown(
        '<div style="color: white; font-size: 1.15rem; font-weight: 700; '
        'letter-spacing: 0.14em;">UNINDRA</div>',
        unsafe_allow_html=True,
    )
    st.page_link(pages[0], label="Prediksi Cuaca", icon="🌦️")
    st.page_link(pages[1], label="Informasi Algoritma", icon="🧠")
    st.page_link(pages[2], label="Tentang Aplikasi", icon="ℹ️")


st.markdown(
    """
    <style>
    @import url("https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap");

    .stApp {
        font-family: "Poppins", sans-serif;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background-color: #0D5F8F;
        border-right: 1px solid rgba(255, 255, 255, 0.14);
    }

    [data-testid="stSidebar"] > div:first-child {
        background-color: #0D5F8F;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #FFFFFF;
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        border-radius: 0.7rem;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


page.run()
