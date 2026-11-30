import streamlit as st
from theme import apply_theme
st.set_page_config(page_title="Daniela's DV Labs", page_icon="📊", layout="wide")
apply_theme("TFB3133/TEB3133 Data Visualization Labs")
st.markdown("""<div class="info-card"><h3>Complete Lab Portfolio</h3><p>Select a lab from the sidebar navigation to review the interactive work.</p></div>""", unsafe_allow_html=True)
st.write("")
cols=st.columns(3)
labs=[("Lab 1","Introduction to Data Visualization"),("Lab 2","Interactive Sales Dashboard"),("Lab 3","Linked Views with Altair"),("Lab 4","Exploratory and Presentation Graphics"),("Lab 5","High-Dimensional Visualization"),("Lab 6","Malaysia Geographic Visualization"),("Lab 7","Interactive World Map Visualization"),("Lab 8","Qualitative Data and Sentiment Analysis"),("Lab 9","Design Principles and Chartjunk")]
for i,(lab,title) in enumerate(labs):
 with cols[i%3]: st.markdown(f'<div class="lab-card"><div class="lab-number">{lab}</div><div class="lab-title">{title}</div></div>',unsafe_allow_html=True)
st.info("Use the page navigation in the left sidebar. All nine labs are included in this single Streamlit application.")
