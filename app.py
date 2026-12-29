import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Game Obby 3D",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .main, .block-container {
            overflow: hidden !important;
            margin: 0 !important;
            padding: 0 !important;
            width: 100vw !important;
            height: 100vh !important;
            max-width: 100% !important;
            max-height: 100% !important;
            touch-action: none !important;
        }

        header, footer, #MainMenu {
            display: none !important;
        }

        iframe {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
            overflow: hidden !important;
            z-index: 999999 !important;
        }
    </style>
""", unsafe_allow_html=True)

try:
    with open("Obby_Development_Guide.html", "r", encoding="utf-8") as f:
        html_code = f.read()

    components.html(html_code, height=1000, scrolling=False)
except FileNotFoundError:
    st.error("Berkas 'Obby_Development_Guide.html' tidak ditemukan!")
