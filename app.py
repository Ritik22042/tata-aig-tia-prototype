import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Tata AIG - TIA Conversational Prototype", layout="wide")

# Hide default Streamlit header/footer padding for a clean demo look
st.markdown("""
<style>
header[data-testid="stHeader"], footer, .stAppDeployButton { display: none !important; }
.block-container { padding: 0.25rem 0 0 0 !important; max-width: 100% !important; }
iframe { display: block !important; margin: 0 auto !important; border: none !important; }
</style>
""", unsafe_allow_html=True)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=820, scrolling=False)
