import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Análisis Performance CP - Segmento Mediano",
    page_icon=":bar_chart:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta por completo la barra de Streamlit (antes solo la recoloreaba y tapaba el logo)
st.markdown("""
<style>
    .block-container { padding: 0 !important; max-width: 100% !important; }
    header[data-testid="stHeader"] { display: none !important; height: 0 !important; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    .stApp { background-color: #080B22; }
</style>
""", unsafe_allow_html=True)

html_path = Path(__file__).parent / "preview_dashboard.html"
html_content = html_path.read_text(encoding="utf-8")

components.html(html_content, height=900, scrolling=True)
