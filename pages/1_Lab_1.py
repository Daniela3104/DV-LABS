import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from theme import apply_theme
st.set_page_config(page_title="DV Lab 1", page_icon="📊", layout="wide")
apply_theme("Lab 1: Introduction to Data Visualization")
page=st.sidebar.selectbox("Choose a page",["Introduction","Picture Display","Data Visualization"])
if page=="Introduction":
 st.markdown("<div class='info-card'><b>Welcome.</b> Use the sidebar to explore an image and an interactive chart.</div>",unsafe_allow_html=True)
 st.write("Data visualization presents information through charts, graphs and maps so patterns, trends and outliers are easier to understand.")
elif page=="Picture Display":
 st.subheader("Picture Display")
 if st.button("Show picture"):
  st.image("https://images.sbs.com.au/drupal/food/public/roti-canai.jpg?imwidth=1280",caption="Roti canai example",use_container_width=True)
else:
 st.subheader("Interactive Fruit Sales")
 scale=st.slider("Adjust quantity multiplier",1,5,1)
 show_values=st.checkbox("Show value labels",True)
 df=pd.DataFrame({"Fruit":["Apples","Oranges","Bananas"],"Quantity":[10*scale,15*scale,7*scale]})
 if st.button("Show bar chart"):
  fig,ax=plt.subplots(figsize=(8,4)); bars=ax.bar(df.Fruit,df.Quantity,color=["#0f9d8a","#48b5a7","#7accc2"])
  ax.set(title="Fruit Quantities",ylabel="Quantity"); ax.spines[['top','right']].set_visible(False)
  if show_values: ax.bar_label(bars,padding=3)
  st.pyplot(fig); st.dataframe(df,use_container_width=True,hide_index=True)
