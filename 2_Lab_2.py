import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from theme import apply_theme
st.set_page_config(page_title="DV Lab 2",page_icon="🍵",layout="wide")
apply_theme("Lab 2: Interactive Tea Sales Dashboard")
df=pd.DataFrame({"Tea Type":["Milk Tea","Green Tea","Lemon Tea","Peach Tea","Chamomile","Earl Grey"],"Category":["Milk","Herbal","Fruit","Fruit","Herbal","Black"],"Sales":[620,480,390,430,260,350]})
category=st.sidebar.selectbox("Product category",["All"]+sorted(df.Category.unique().tolist()))
minimum=st.sidebar.slider("Minimum sales",0,700,200,50)
view=df[(df.Sales>=minimum)&((df.Category==category) if category!="All" else True)]
st.metric("Total filtered sales",f"{view.Sales.sum():,} units")
st.dataframe(view,use_container_width=True,hide_index=True)
if view.empty: st.warning("No products match the filters.")
else:
 c1,c2=st.columns(2)
 with c1:
  fig,ax=plt.subplots(); colors=['#eb6a5b' if x==view.Sales.min() else '#f0a43c' if x==view.Sales.max() else '#0f9d8a' for x in view.Sales]
  bars=ax.bar(view['Tea Type'],view.Sales,color=colors); ax.bar_label(bars,padding=3); ax.tick_params(axis='x',rotation=30); ax.set(title="Tea Sales Comparison",ylabel="Sales (units)"); plt.tight_layout(); st.pyplot(fig)
 with c2:
  fig,ax=plt.subplots(); ax.pie(view.Sales,labels=view['Tea Type'],autopct='%1.1f%%',startangle=90,colors=plt.cm.GnBu([.35,.45,.55,.65,.75,.85][:len(view)])); ax.set_title("Share of Filtered Sales"); st.pyplot(fig)
