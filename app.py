import streamlit as st
from pathlib import Path
st.set_page_config(page_title='WordFlow',layout='centered')
st.components.v1.html(Path(__file__).with_name('index.html').read_text(),height=1100,scrolling=True)
