import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load data
@st.cache_data
def load_data():
    df = pd.read_csv('merged_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()

#Sidebar filters
st.sidebar.title("Filters")
sentiment_filter = st.sidebar.multiselect(
    "Select Sentiment",
    options=df['classification'].unique(),
    default=df['classification'].unique()
)
filtered_df = df[df['classification'].isin(sentiment_filter)]

# Header
st.title("Trader Performance vs Market Sentiment")
st.markdown("Analyzing Hyperliquid trader behavior across Fear/Greed cycles")

#KPI Cards
col1, col2, col3 = st.columns(3)
col1.metric("Total Trades",    f"{len(filtered_df):,}")
col2.metric("Avg Closed PnL",  f"${filtered_df['Closed PnL'].mean():.2f}")
col3.metric("Total Accounts",  filtered_df['Account'].nunique())

st.divider()

#Chart 1: PnL by Sentiment
st.subheader("Avg PnL by Sentiment")
pnl_by_sent = filtered_df.groupby('classification')['Closed PnL'].mean().reset_index()
fig, ax = plt.subplots()
sns.barplot(data=pnl_by_sent, x='classification', y='Closed PnL',
            hue='classification', palette='RdYlGn', legend=False, ax=ax)
ax.set_xlabel('')
st.pyplot(fig)

#Chart 2: Trade Frequency
st.subheader("Trade Frequency by Sentiment")
freq = filtered_df.groupby(['date','classification']).size().reset_index(name='trades')
fig2, ax2 = plt.subplots()
sns.boxplot(data=freq, x='classification', y='trades',hue='classification', palette='RdYlGn', legend=False, ax=ax2)
st.pyplot(fig2)

#Raw data explorer
st.subheader(" Raw Data Explorer")
st.dataframe(filtered_df.head(500))