import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pandas.plotting import parallel_coordinates
from theme import apply_theme
st.set_page_config(page_title="DV Lab 5",page_icon="🧭",layout="wide")
apply_theme("Lab 5: High-Dimensional Data Visualization")
np.random.seed(7); n=160
df=pd.DataFrame({'total_bill':np.round(np.random.gamma(3,6,n)+5,2),'tip':np.round(np.random.gamma(2,1.3,n)+1,2),'size':np.random.randint(1,7,n),'day':np.random.choice(['Thur','Fri','Sat','Sun'],n,p=[.2,.1,.4,.3]),'time':np.random.choice(['Lunch','Dinner'],n,p=[.3,.7]),'sex':np.random.choice(['Female','Male'],n)})
df['tip']=np.minimum(df.tip,df.total_bill*.35)
view=st.sidebar.selectbox("Visualization",["Mosaic (Marimekko)","Trellis Display","Heatmap","Multivariate Scatter","Parallel Coordinates","Grand Tour (3D)","New: Box Plot"])
if view=="Mosaic (Marimekko)":
 agg=df.groupby(['day','sex'],as_index=False).total_bill.sum(); st.altair_chart(alt.Chart(agg).mark_bar().encode(x='day:N',y='total_bill:Q',color='sex:N',tooltip=['day','sex','total_bill']),use_container_width=True)
elif view=="Trellis Display": st.altair_chart(alt.Chart(df).mark_circle(opacity=.65).encode(x='total_bill:Q',y='tip:Q',color='sex:N').facet(column='day:N'),use_container_width=True)
elif view=="Heatmap":
 pivot=df.pivot_table(values='total_bill',index='day',columns='time',aggfunc='mean'); fig,ax=plt.subplots(); sns.heatmap(pivot,annot=True,fmt='.1f',cmap='GnBu',ax=ax); ax.set_title('Average Total Bill'); st.pyplot(fig)
elif view=="Multivariate Scatter": st.plotly_chart(px.scatter(df,x='total_bill',y='tip',size='size',color='sex',symbol='day',hover_data=['time'],color_discrete_sequence=['#087f73','#f0a43c']),use_container_width=True)
elif view=="Parallel Coordinates":
 p=df[['total_bill','tip','size','day']].copy(); p['day_code']=p.day.map({'Thur':1,'Fri':2,'Sat':3,'Sun':4}); p['group']=p.day
 fig,ax=plt.subplots(figsize=(10,5)); parallel_coordinates(p[['total_bill','tip','size','day_code','group']].sample(45,random_state=1),'group',ax=ax,colormap='viridis',alpha=.45); ax.set_title('Parallel Coordinates Sample'); st.pyplot(fig)
elif view=="Grand Tour (3D)": st.plotly_chart(px.scatter_3d(df,x='total_bill',y='tip',z='size',color='day',hover_data=['sex','time']),use_container_width=True)
else: st.plotly_chart(px.box(df,x='day',y='tip',color='time',points='outliers',color_discrete_sequence=['#087f73','#f0a43c']),use_container_width=True)
