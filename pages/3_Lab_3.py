import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
from theme import apply_theme
st.set_page_config(page_title="DV Lab 3",page_icon="🔗",layout="wide")
apply_theme("Lab 3: Linked Views with Streamlit and Altair")
np.random.seed(42); n=200
countries={"Malaysia":(4.21,101.98),"Singapore":(1.35,103.82),"Indonesia":(-2.5,118.0),"Thailand":(15.87,100.99),"Brunei":(4.54,114.73)}
names=np.random.choice(list(countries),n); coords=[countries[x] for x in names]
data=pd.DataFrame({'Index':range(n),'Product Category':np.random.choice(['Appliances','Furniture','Clothing','Games','Phones'],n),'Sales':np.random.randint(50,500,n),'Price':np.random.randint(5,100,n),'Quantity':np.random.randint(1,20,n),'Country':names,'Latitude':[x[0]+np.random.normal(0,.35) for x in coords],'Longitude':[x[1]+np.random.normal(0,.35) for x in coords]})
example=st.sidebar.selectbox("Choose an example",["Bar + Scatter","Line + Histogram","Pie + Bar","Map + Scatter"])
cat_options=sorted(data['Product Category'].unique())
if example=="Bar + Scatter":
 cat=st.selectbox("Filter scatter by category",cat_options); f=data[data['Product Category']==cat]
 bar=alt.Chart(data).mark_bar().encode(x='Product Category:N',y='sum(Sales):Q',color=alt.Color('Product Category:N',scale=alt.Scale(scheme='tealblues')),tooltip=['Product Category:N','sum(Sales):Q'])
 scatter=alt.Chart(f).mark_circle(size=70).encode(x='Price:Q',y='Quantity:Q',color='Product Category:N',tooltip=['Price','Quantity','Sales']).interactive(); st.altair_chart(bar,use_container_width=True); st.altair_chart(scatter,use_container_width=True)
elif example=="Line + Histogram":
 cat=st.selectbox("Category",cat_options); f=data[data['Product Category']==cat]
 st.altair_chart(alt.Chart(f).mark_line(color='#087f73').encode(x='Index:Q',y='Price:Q').interactive(),use_container_width=True)
 st.altair_chart(alt.Chart(f).mark_bar(color='#48b5a7').encode(x=alt.X('Quantity:Q',bin=True),y='count()'),use_container_width=True)
elif example=="Pie + Bar":
 sums=data.groupby('Product Category',as_index=False).Sales.sum(); cat=st.selectbox("Category for country view",cat_options); f=data[data['Product Category']==cat]
 pie=alt.Chart(sums).mark_arc(innerRadius=45).encode(theta='Sales:Q',color='Product Category:N',tooltip=['Product Category','Sales'])
 bar=alt.Chart(f).mark_bar(color='#0f9d8a').encode(x='Country:N',y='sum(Sales):Q',tooltip=['Country:N','sum(Sales):Q']); st.altair_chart(pie,use_container_width=True); st.altair_chart(bar,use_container_width=True)
else:
 country=st.selectbox("Country",sorted(countries)); f=data[data.Country==country]
 points=alt.Chart(data).mark_circle(size=75).encode(longitude='Longitude:Q',latitude='Latitude:Q',color='Product Category:N',tooltip=['Country','Product Category','Sales']).project(type='mercator')
 sc=alt.Chart(f).mark_circle(size=70).encode(x='Sales:Q',y='Quantity:Q',color='Product Category:N',tooltip=['Sales','Quantity']).interactive(); st.altair_chart(points.properties(height=400),use_container_width=True); st.altair_chart(sc,use_container_width=True)
