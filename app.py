```
import streamlit as st
import streamlit.components.v1 as components

# 1. Pengaturan Halaman Streamlit (Judul &amp; Mode Layar Lebar)
st.set_page_config(
    page_title="Game Obby 3D",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS Kustom untuk Menghilangkan Margin dan Membuat Layar Penuh (Fullscreen)
st.markdown("""
    
""", unsafe_allow_html=True)

# 3. Membaca Berkas 'index.html' dan Menampikkannya di Streamlit
try:
    with open("index.html", "r", encoding="utf-8") as f:
        html_code = f.read()

    # Menampilkan game HTML
    components.html(html_code, height=900, scrolling=False)
except FileNotFoundError:
    st.error("Berkas 'index.html' tidak ditemukan! Pastikan Anda sudah menyimpan berkas game HTML dengan nama 'index.html' di folder yang sama.")

```

### Penjelasan Singkat Isinya:

1. **st.set\_page\_config**: Mengatur tab browser agar menggunakan judul *"Game Obby 3D"* dan menggunakan tata letak *wide* (lebar).
2. **st.markdown** **(CSS)**: Menghapus spasi/jarak kosong di pinggir halaman Streamlit agar game berjalan dalam mode **full screen** tanpa terpotong.
3. **components.html**: Membaca berkas `index.html` tempat skrip game Obby disimpan dan menjalankannya secara langsung di dalam aplikasi Streamlit.

---

💻 Apakah Anda ingin saya buatkan juga berkas `app.py` ini sebagai file unduhan di panel Studio agar Anda tidak perlu menyalinnya manual?

Obby\_Development\_Guide.html namanya ini

Jika nama berkas HTML game Anda adalah **Obby\_Development\_Guide.html**, maka pada berkas **app.py** Anda cukup mengubah nama panggilannya dari `index.html` menjadi `Obby_Development_Guide.html`.

Berikut adalah kode **app.py** yang sudah disesuaikan dengan nama berkas Anda:

```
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
```
