import streamlit as st
import pandas as pd

# Load your dataset
df = pd.read_csv("sales_data.csv")  # Make sure this matches your actual file name

# Clean up (optional)
df.dropna(inplace=True)

# Convert date columns using day-first format
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True, errors='coerce')
if 'Ship Date' in df.columns:
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True, errors='coerce')

# Title
st.title("📊 Sales Dashboard")

# 🔹 1. KPIs
st.write("### 📌 Key Metrics")
if 'Sales' in df.columns:
    st.metric("Total Sales", f"${df['Sales'].sum():,.2f}")
if 'Order ID' in df.columns:
    st.metric("Total Orders", df['Order ID'].nunique())

# 🔹 2. Filters
st.write("### 🔍 Filter Data")
if 'Category' in df.columns and 'Region' in df.columns:
    category = st.selectbox("Select Category", df['Category'].unique())
    region = st.selectbox("Select Region", df['Region'].unique())
    filtered_df = df[(df['Category'] == category) & (df['Region'] == region)]
    st.dataframe(filtered_df)

    # 📤 Export Button
    st.download_button(
        label="Download Filtered Data as CSV",
        data=filtered_df.to_csv(index=False).encode('utf-8'),
        file_name='filtered_sales.csv',
        mime='text/csv'
    )
else:
    st.write("Category and Region filters not available.")

# 🔹 3. Charts
if 'Order Date' in df.columns and 'Sales' in df.columns:
    st.write("### 📈 Monthly Sales")
    monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum()
    monthly_sales.index = monthly_sales.index.to_timestamp()
    st.line_chart(monthly_sales)

if 'Product Name' in df.columns and 'Sales' in df.columns:
    st.write("### 🏆 Top 10 Products by Sales")
    top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_products)
