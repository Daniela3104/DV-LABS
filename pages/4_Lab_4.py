import streamlit as st
import pandas as pd
import altair as alt
from theme import apply_theme
st.set_page_config(page_title="DV Lab 4",page_icon="🔍",layout="wide")
apply_theme("Lab 4: Exploratory and Presentation Graphics")
df=pd.DataFrame({'Age':[23,35,44,55,31,45,36,22,32,27,33,44],'Income':[35000,88000,60000,80000,37000,75000,54000,29000,82000,36000,61000,63000],'Education':['High School','Bachelors','Masters','PhD','High School','Masters','Bachelors','High School','Bachelors','High School','Bachelors','Masters'],'Occupation':['Salesman','Doctor','Artist','Scientist','Teacher','Engineer','Artist','Clerk','Doctor','Teacher','Engineer','Scientist']})
st.header("Exploratory graphic")
scatter=alt.Chart(df).mark_circle(size=90).encode(x='Age:Q',y=alt.Y('Income:Q',title='Income (RM)'),color='Education:N',tooltip=['Age','Income','Education','Occupation']).interactive(); st.altair_chart(scatter,use_container_width=True)
st.header("Presentation graphic")
bar=alt.Chart(df).mark_bar().encode(x=alt.X('Education:N',sort='-y'),y='sum(Income):Q',color=alt.Color('Education:N',legend=None),tooltip=['Education:N','sum(Income):Q']); st.altair_chart(bar,use_container_width=True)
st.header("Linked highlighting")
sel=alt.selection_point(fields=['Education'],on='mouseover',empty=True)
a=alt.Chart(df).mark_circle(size=90).encode(x='Age:Q',y='Income:Q',color=alt.condition(sel,'Education:N',alt.value('#d9d9d9')),tooltip=['Education','Occupation']).add_params(sel)
b=alt.Chart(df).mark_bar().encode(x='Education:N',y='sum(Income):Q',color=alt.condition(sel,'Education:N',alt.value('#d9d9d9'))).add_params(sel)
st.altair_chart(a|b,use_container_width=True)
st.header("Occupation count with education context")
st.altair_chart(alt.Chart(df).mark_bar().encode(x=alt.X('Occupation:N',sort='-y'),y='count():Q',color='Education:N',tooltip=['Occupation:N','Education:N','count():Q']),use_container_width=True)
