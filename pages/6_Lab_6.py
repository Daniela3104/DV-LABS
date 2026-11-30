import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
from theme import apply_theme
st.set_page_config(page_title="DV Lab 6",page_icon="🇲🇾",layout="wide")
apply_theme("Lab 6: Malaysia Population and GDP Distribution")
states={'Johor':(1.85,103.5),'Kedah':(6.12,100.37),'Kelantan':(5.35,102.2),'Melaka':(2.2,102.25),'Negeri Sembilan':(2.75,102.25),'Pahang':(3.75,102.5),'Penang':(5.41,100.33),'Perak':(4.59,101.09),'Perlis':(6.44,100.2),'Sabah':(5.98,116.07),'Sarawak':(1.55,110.36),'Selangor':(3.07,101.52),'Terengganu':(5.31,103.13),'Kuala Lumpur':(3.14,101.69),'Labuan':(5.28,115.23),'Putrajaya':(2.93,101.69)}
np.random.seed(42); df=pd.DataFrame({'State':list(states),'Population':np.random.randint(1_000_000,10_000_000,len(states)),'GDP':np.random.randint(10_000,100_000,len(states))}); df['Lat']=[states[s][0] for s in df.State]; df['Lon']=[states[s][1] for s in df.State]
metric=st.sidebar.radio("Metric",['Population','GDP']); palette=st.sidebar.selectbox("Colour scheme",['YlGn','BuGn','Blues','Greens']); values=df[metric]; df['Display']=values
st.dataframe(df[['State',metric]],use_container_width=True,hide_index=True)
m=folium.Map(location=[4.2,102.0],zoom_start=5,tiles='CartoDB positron')
colors={'YlGn':'green','BuGn':'darkgreen','Blues':'blue','Greens':'lightgreen'}
for _,r in df.iterrows():
 radius=7+22*(r[metric]-values.min())/(values.max()-values.min())
 folium.CircleMarker([r.Lat,r.Lon],radius=radius,color=colors[palette],fill=True,fill_opacity=.65,tooltip=f"{r.State}: {int(r[metric]):,} {metric}").add_to(m)
st_folium(m,use_container_width=True,height=560)
st.caption("Marker size represents the selected metric. Practice values are reproducible synthetic data; coordinates mark state reference locations.")
