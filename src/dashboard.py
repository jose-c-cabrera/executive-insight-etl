import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# Change from 127.0.0.1 to localhost
engine = create_engine("mysql+pymysql://root:Grandfanatic2024!@localhost:3306/executive_insight")

st.set_page_config(page_title="Executive Insight Dashboard", layout="wide")
st.title("🚀 Executive Sales Insights")

df = pd.read_sql("SELECT * FROM fact_sales", con=engine)

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue (CAD)", f"${df['total_revenue_cad'].sum():,.2f}")
col2.metric("Total Units Sold", int(df['units_sold'].sum()))
col3.metric("Avg Price/Unit", f"${df['unit_price_cad'].mean():,.2f}")

fig_revenue = px.bar(df, x='product', y='total_revenue_cad', color='warehouse', 
                     title="Revenue by Product & Warehouse", barmode='group')
st.plotly_chart(fig_revenue, use_container_width=True)

st.write("### Raw Data Audit")
st.dataframe(df)