import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Superstore Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
    }
    .main {
        background: #0e1117;
    }
    h1 {
        color: #00ADB5;
        font-family: 'Helvetica Neue', sans-serif;
    }
    h2, h3 {
        color: #EEEEEE;
    }
    .stMetric {
        background-color: #222831;
        padding: 10px;
        border-radius: 10px;
        border: 1px solid #393E46;
    }
    .stMetric-value {
        color: #00ADB5 !important;
    }
    .css-1d391kg {
        background-color: #222831;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    file_path = 'DataSets/Sample - Superstore.csv'
    try:
        df = pd.read_csv(file_path, encoding='windows-1252')
    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding='utf-8')
    
    df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True, errors='coerce')
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True, errors='coerce')
    
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month_name()
    return df

df = load_data()

st.sidebar.title("🚀 Filters")
st.sidebar.markdown("Slice and dice your data!")

if not df.empty:
    min_date = df['Order Date'].min().date()
    max_date = df['Order Date'].max().date()
    
    col1, col2 = st.sidebar.columns(2)
    start_date = col1.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)
    end_date = col2.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

    available_regions = sorted(df['Region'].dropna().unique().tolist())
    regions = st.sidebar.multiselect("Select Region", available_regions, default=available_regions)

    available_categories = sorted(df['Category'].dropna().unique().tolist())
    categories = st.sidebar.multiselect("Select Category", available_categories, default=available_categories)

    filtered_df = df[
        (df['Order Date'].dt.date >= start_date) & 
        (df['Order Date'].dt.date <= end_date) &
        (df['Region'].isin(regions)) &
        (df['Category'].isin(categories))
    ]
else:
    st.error("Data could not be loaded. Please check the file path.")
    filtered_df = pd.DataFrame()

if not filtered_df.empty:
    st.title("📊 Epic Superstore Analytics")
    st.markdown("### Deep dive into sales performance with interactive visuals.")
    st.markdown("---")

    total_sales = filtered_df['Sales'].sum()
    total_profit = filtered_df['Profit'].sum()
    total_orders = filtered_df['Order ID'].nunique()
    profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("💰 Total Sales", f"${total_sales:,.2f}")
    m2.metric("📈 Total Profit", f"${total_profit:,.2f}")
    m3.metric("📦 Total Orders", f"{total_orders}")
    m4.metric("⚡ Profit Margin", f"{profit_margin:.2f}%")

    st.markdown("---")

    c1, c2 = st.columns([1.5, 1])

    with c1:
        st.subheader("📅 Sales Trend Over Time")
        sales_over_time = filtered_df.resample('M', on='Order Date')['Sales'].sum().reset_index()
        fig_line = px.line(sales_over_time, x='Order Date', y='Sales', template="plotly_dark", markers=True)
        fig_line.update_traces(line_color='#00ADB5', line_width=3)
        fig_line.update_layout(xaxis_title="", yaxis_title="Sales ($)")
        st.plotly_chart(fig_line, use_container_width=True)

    with c2:
        st.subheader("🗺️ Sales by State")
        state_sales = filtered_df.groupby('State')['Sales'].sum().reset_index()
        fig_map = px.choropleth(
            state_sales, 
            locations='State', 
            locationmode="USA-states", 
            color='Sales',
            scope="usa",
            template="plotly_dark",
            color_continuous_scale="Viridis"
        )
        fig_map.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig_map, use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        st.subheader("🌈 Category Breakdown")
        fig_sunburst = px.sunburst(
            filtered_df, 
            path=['Category', 'Sub-Category'], 
            values='Sales',
            color='Sales',
            color_continuous_scale='RdBu',
            template="plotly_dark"
        )
        st.plotly_chart(fig_sunburst, use_container_width=True)

    with c4:
        st.subheader("🔍 Profit vs. Sales")
        fig_scatter = px.scatter(
            filtered_df, 
            x='Sales', 
            y='Profit', 
            color='Category',
            size='Quantity',
            hover_data=['Product Name'],
            template="plotly_dark",
            opacity=0.7
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    c5, c6 = st.columns(2)
    
    with c5:
        st.subheader("🏆 Top 10 Products by Sales")
        top_products = filtered_df.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index().sort_values('Sales', ascending=True)
        fig_bar = px.bar(top_products, x='Sales', y='Product Name', orientation='h', template="plotly_dark", color='Sales')
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with c6:
        st.subheader("👥 Segment Performance")
        segment_perf = filtered_df.groupby('Segment')[['Sales', 'Profit']].sum().reset_index()
        fig_seg = px.bar(segment_perf, x='Segment', y=['Sales', 'Profit'], barmode='group', template="plotly_dark")
        st.plotly_chart(fig_seg, use_container_width=True)

else:
    st.warning("No data available for the selected filters.")

st.markdown("---")
st.markdown("Designed with ❤️ for Data Visualization Project")
