import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from wordcloud import WordCloud,STOPWORDS
from theme import apply_theme
st.set_page_config(page_title="DV Lab 8",page_icon="💬",layout="wide")
apply_theme("Lab 8: Qualitative Data and Sentiment Analysis")
reviews=["The bottle keeps my water cold all day.","Great size and easy to carry to class.","I love the simple design and sturdy lid.","It leaks in my bag. Very disappointing.","The cap is hard to open and the bottle feels heavy.","Good value, but cleaning the narrow opening is difficult.","Keeps drinks cold, though the paint scratches easily.","The bottle is fine. Nothing special either way.","I expected better insulation for this price.","Lightweight, useful, and easy to wash.","Not bad, but I would prefer a larger capacity.","Excellent bottle. I use it every day.","The lid broke after one week. Poor quality.","It works as described and arrived on time.","Nice color, but it does not keep drinks cold.","Affordable and practical for carrying water.","The bottle is okay; the handle is uncomfortable.","Very happy with the purchase and the quality."]
def topic(t):
 t=t.lower()
 if 'lid' in t or 'cap' in t: return 'Lid/cap'
 if 'cold' in t or 'insulation' in t: return 'Insulation'
 if 'price' in t or 'value' in t or 'affordable' in t: return 'Price/value'
 if 'clean' in t or 'wash' in t: return 'Cleaning'
 return 'General design/use'
a=SentimentIntensityAnalyzer()
def score(t):
 s=a.polarity_scores(t)['compound']; return ('Positive' if s>=.05 else 'Negative' if s<=-.05 else 'Neutral',s)
df=pd.DataFrame({'id':[f'R{i:02}' for i in range(1,19)],'text':reviews}); df[['sentiment','compound']]=df.text.apply(lambda x:pd.Series(score(x))); df['topic']=df.text.apply(topic)
selected=st.sidebar.multiselect("Sentiment",['Positive','Neutral','Negative'],default=['Positive','Neutral','Negative']); shown=df[df.sentiment.isin(selected)]
c1,c2=st.columns(2)
with c1:
 counts=df.sentiment.value_counts().reindex(['Positive','Neutral','Negative'],fill_value=0); fig,ax=plt.subplots(); bars=ax.barh(counts.index,counts.values,color=['#0f9d8a','#8ca6a3','#e76f51']); ax.bar_label(bars); ax.set_title('Comment counts by sentiment'); st.pyplot(fig)
with c2:
 stop=set(STOPWORDS)|{'bottle','drinks','drink'}; cloud=WordCloud(width=900,height=500,background_color='white',colormap='viridis',stopwords=stop,collocations=False).generate(' '.join(df.text)); fig,ax=plt.subplots(); ax.imshow(cloud); ax.axis('off'); st.pyplot(fig); st.caption('Word size shows frequency only; position and colour do not show sentiment.')
st.subheader("Sentiment by topic")
st.dataframe(pd.crosstab(df.topic,df.sentiment),use_container_width=True)
st.subheader("Review original comments")
st.dataframe(shown,use_container_width=True,hide_index=True)
st.info('Automated labels can miss mixed opinions, negation, sarcasm and context. Compound score is not a confidence rating.')
