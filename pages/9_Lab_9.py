import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from theme import apply_theme
st.set_page_config(page_title="DV Lab 9",page_icon="🧹",layout="wide")
apply_theme("Lab 9: Design Principles and Chartjunk")
data=pd.DataFrame({'Branch':['North','South','East','West','Central','Coastal'],'Sales':[96,99,98,100,97,95]})
version=st.radio("Choose a chart",['Cluttered','Improved'],horizontal=True)
fig,ax=plt.subplots(figsize=(10,5))
if version=='Cluttered':
 ax.bar(data.Branch,data.Sales,color=['#8FB9A8','#D8B365','#B2ABD2','#5E3C99','#F4A261','#2A9D8F']); ax.set_ylim(94,101); ax.set_facecolor('#E8E8E8'); ax.grid(True,which='both',color='white',linewidth=2); ax.set_title('SALES PERFORMANCE!!!',fontsize=18,fontweight='bold'); ax.spines[:].set_linewidth(2)
else:
 colors=['#4C78A8']*len(data); colors[data.Sales.idxmax()]='#E07A3F'; bars=ax.bar(data.Branch,data.Sales,color=colors); ax.set_ylim(0,105); ax.set_yticks(range(0,101,20)); ax.bar_label(bars,fmt='%.0f',padding=3); ax.set_title('West branch recorded the highest sales'); ax.grid(axis='y',color='#DDDDDD',linewidth=.7); ax.set_axisbelow(True); ax.spines[['top','right']].set_visible(False)
ax.set_ylabel('Sales (units)'); fig.tight_layout(); st.pyplot(fig)
st.caption('Data: fictional practice values (2026) | Chart: Daniela Adlin Binti Razwan')
st.subheader('Design critique')
st.markdown("""- **Scale:** The cluttered chart starts at 94, exaggerating differences of only 1–5 units. The improved bar chart starts at zero.
- **Colour:** The improved chart uses one accent colour only for the highest value.
- **Labels:** Direct value labels reduce lookup effort.
- **Chartjunk:** Heavy background, excessive gridlines, borders, and shouting punctuation are removed.
- **Integrity and readability:** Natural 20-unit ticks preserve proportional bar lengths and create a calmer comparison.""")
