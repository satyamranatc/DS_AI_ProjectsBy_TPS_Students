import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page Config
st.set_page_config(page_title="Crystal Analytics", page_icon="💎", layout="wide")

# CSS for Dark Mode/Glassmorphism feel
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
    }
    .metric-card {
        background-color: #262730;
        border: 1px solid #41444C;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    h1 {
        color: #00ADB5 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("💎 Crystal Crypto Analytics")
st.markdown("Real-time cryptocurrency market insights powered by **CoinGecko API**.")

@st.cache_data(ttl=60)
def fetch_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        'vs_currency': 'usd',
        'order': 'market_cap_desc',
        'per_page': 50,
        'page': 1,
        'sparkline': False
    }
    response = requests.get(url, params=params)
    return pd.DataFrame(response.json())

try:
    with st.spinner('Fetching live market data...'):
        df = fetch_data()

    # Filters
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.subheader("Filters")
        search = st.text_input("Search Coin", "")
        min_market_cap = st.slider("Min Market Cap (Billions)", 0, 100, 0)
        
        filtered_df = df.copy()
        if search:
            filtered_df = filtered_df[filtered_df['name'].str.contains(search, case=False)]
        filtered_df = filtered_df[filtered_df['market_cap'] >= min_market_cap * 1_000_000_000]

    with col2:
        # Top Metrics
        m1, m2, m3, m4 = st.columns(4)
        top_coin = filtered_df.iloc[0]
        
        m1.metric("Top Coin", top_coin['name'], f"{top_coin['price_change_percentage_24h']:.2f}%")
        m2.metric("Current Price", f"${top_coin['current_price']:,}")
        m3.metric("Market Cap", f"${top_coin['market_cap']/1e9:.2f}B")
        m4.metric("Total Volume", f"${top_coin['total_volume']/1e6:.2f}M")

        # Visualizations
        st.subheader("Market Overview")
        
        # 1. Price vs Market Cap Scatter
        fig_scatter = px.scatter(
            filtered_df, 
            x="market_cap", 
            y="current_price", 
            size="total_volume", 
            color="price_change_percentage_24h",
            hover_name="name",
            log_x=True,
            log_y=True,
            title="Market Cap vs Price (Size=Volume, Color=24h Change)",
            color_continuous_scale="RdBu"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

        # 2. Bar Chart of Top 10 by Market Cap
        st.subheader("Top 10 Assets by Market Capitalization")
        top_10 = filtered_df.head(10)
        fig_bar = px.bar(
            top_10, 
            x='name', 
            y='market_cap', 
            color='market_cap', 
            color_continuous_scale='Viridis',
            title='Top 10 Market Cap Leaders'
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    # Data Table
    st.subheader("Detailed Market Data")
    st.dataframe(filtered_df[['name', 'symbol', 'current_price', 'market_cap', 'total_volume', 'price_change_percentage_24h']].style.format({
        'current_price': "${:.2f}",
        'market_cap': "${:.0f}",
        'total_volume': "${:.0f}",
        'price_change_percentage_24h': "{:.2f}%"
    }))

except Exception as e:
    st.error(f"Error fetching data: {e} - API rate limit might be exceeded. Please wait a moment and refresh.")

