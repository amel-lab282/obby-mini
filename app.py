import streamlit as st
import streamlit.components.v1 as components

# 1. Pengaturan Halaman Streamlit
st.set_page_config(
    page_title="Game Obby 3D",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS Kustom untuk Tampilan Fullscreen Tanpa Spasi/Margin
st.markdown("""
    
""", unsafe_allow_html=True)

# 3. Membaca berkas 'Obby_Development_Guide.html'
try:
    with open("Obby_Development_Guide.html", "r", encoding="utf-8") as f:
        html_code = f.read()

    # Menampilkan game HTML
    components.html(html_code, height=900, scrolling=False)
except FileNotFoundError:
    st.error("Berkas 'Obby_Development_Guide.html' tidak ditemukan! Pastikan berkas HTML diletakkan di folder yang sama dengan app.py.")
