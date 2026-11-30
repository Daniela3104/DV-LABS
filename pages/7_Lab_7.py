import streamlit as st
import numpy as np
import plotly.express as px
from theme import apply_theme
st.set_page_config(page_title="DV Lab 7",page_icon="🌍",layout="wide")
apply_theme("Lab 7: Interactive Map Visualization Examples")
df=px.data.gapminder().query("year == 2007").copy()
projections={"Natural Earth":"natural earth","Mercator":"mercator","Orthographic":"orthographic","Equirectangular":"equirectangular"}
kind=st.sidebar.radio("Choose a Map Type",["Map Cosmetics","Map Visual Hierarchy","Choropleth Map","Geo Projection"])
if kind=="Map Cosmetics":
 st.subheader("1. Applying Map Cosmetics")
 fig=px.choropleth(df,locations="iso_alpha",hover_name="country",projection="natural earth",color_discrete_sequence=["skyblue"]);fig.update_traces(marker_line_color="black",marker_line_width=.5);fig.update_geos(showocean=True,oceancolor="lightgrey",showland=True,landcolor="skyblue");fig.update_layout(title="Styled Map Example",height=600,margin=dict(l=0,r=0,t=55,b=0));st.plotly_chart(fig,use_container_width=True)
elif kind=="Map Visual Hierarchy":
 st.subheader("2. Map Visual Hierarchy"); defaults=["Brazil","India","China","Australia","South Africa"]
 selected=st.multiselect("Select countries to highlight in red",sorted(df.country.unique()),default=defaults);p=df.copy();p["Highlight"]=np.where(p.country.isin(selected),"Highlighted","Other countries")
 fig=px.choropleth(p,locations="iso_alpha",color="Highlight",hover_name="country",color_discrete_map={"Highlighted":"#b22222","Other countries":"skyblue"},projection="natural earth");fig.update_traces(marker_line_color="black",marker_line_width=.4);fig.update_layout(title="Selected Countries Highlighted in Red",height=600,margin=dict(l=0,r=0,t=55,b=0));st.plotly_chart(fig,use_container_width=True)
elif kind=="Choropleth Map":
 st.subheader("3. Interactive Choropleth Map"); cmap=st.selectbox("Choose Color Scheme",["OrRd","YlGn","Blues","Purples","Greens"]);log=st.checkbox("Use Log Transformation",True);p=df.copy();p["Map value"]=np.log1p(p["pop"]) if log else p["pop"]
 fig=px.choropleth(p,locations="iso_alpha",color="Map value",hover_name="country",hover_data={"pop":":,","gdpPercap":":,.2f","Map value":False},color_continuous_scale=cmap,projection="natural earth");fig.update_traces(marker_line_color="black",marker_line_width=.35);fig.update_layout(title=f"Population by Country ({cmap})",height=600,margin=dict(l=0,r=0,t=55,b=0));st.plotly_chart(fig,use_container_width=True)
else:
 st.subheader("4. Geographic Projection Comparison");name=st.selectbox("Select a Projection",list(projections));cmap=st.selectbox("Choose Color Scheme",["OrRd","YlGn","Blues","Purples","Greens"]);log=st.checkbox("Use Log Transformation for Population",True);p=df.copy();p["Map value"]=np.log1p(p["pop"]) if log else p["pop"]
 fig=px.choropleth(p,locations="iso_alpha",color="Map value",hover_name="country",color_continuous_scale=cmap,projection=projections[name]);fig.update_traces(marker_line_color="black",marker_line_width=.35);fig.update_layout(title=f"Map in {name} Projection",height=620,margin=dict(l=0,r=0,t=55,b=0));st.plotly_chart(fig,use_container_width=True)
st.caption("Practice country data: Plotly Gapminder sample, 2007. This page demonstrates map cosmetics, hierarchy, choropleth encoding and projections.")
