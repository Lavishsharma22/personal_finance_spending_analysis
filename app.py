import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------
# Page Config
# -------------------------
st.set_page_config(page_title="Finance Dashboard", layout="wide")

# -------------------------
# PREMIUM CSS
# -------------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Title */
h1 {
    text-align: center;
    font-size: 42px;
    animation: fadeIn 1.5s ease-in;
}

/* Cards */
.card {
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(12px);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    transition: 0.3s;
}

.card:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 20px rgba(255,255,255,0.3);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f2027, #203a43);
    padding: 20px;
}

/* Selectbox */
div[data-baseweb="select"] {
    background-color: rgba(255,255,255,0.1);
    border-radius: 10px;
    padding: 5px;
}

/* Multiselect tags */
div[data-baseweb="tag"] {
    background-color: #00c6ff !important;
    color: black !important;
    border-radius: 8px !important;
}

/* Remove red border */
div[data-baseweb="select"] > div {
    border: none !important;
}

/* Labels */
label {
    color: #ddd !important;
    font-weight: 500;
}

/* Animation */
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Load Data
# -------------------------
df = pd.read_csv("dataset.csv")

df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year

essential = ['Rent','Bills','Food']
df['Type'] = df['Category'].apply(
    lambda x: 'Essential' if x in essential else 'Non-Essential'
)

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.markdown("## 🔎 Smart Filters")

year = st.sidebar.selectbox(
    "📅 Select Year",
    sorted(df['Year'].unique())
)

category = st.sidebar.multiselect(
    "📂 Select Category",
    df['Category'].unique(),
    default=df['Category'].unique()
)

st.sidebar.markdown("---")
st.sidebar.markdown("💡 Tip: Select fewer categories for better insights")

filtered_df = df[(df['Year'] == year) & (df['Category'].isin(category))]

# -------------------------
# Title
# -------------------------
st.title("💎 Personal Finance Dashboard")

# -------------------------
# KPI Cards
# -------------------------
total = filtered_df['Amount'].sum()
avg = filtered_df['Amount'].mean()
max_spend = filtered_df['Amount'].max()

col1, col2, col3 = st.columns(3)

col1.markdown(f"""
<div class="card">
<h3>💸 Total Spending</h3>
<h2>₹ {total:,.0f}</h2>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class="card">
<h3>📊 Avg Transaction</h3>
<h2>₹ {avg:,.0f}</h2>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class="card">
<h3>🔥 Max Expense</h3>
<h2>₹ {max_spend:,.0f}</h2>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# -------------------------
# Charts Row 1
# -------------------------
col4, col5 = st.columns(2)

with col4:
    st.subheader("📊 Category Spending")
    fig1 = px.bar(
        filtered_df.groupby('Category')['Amount'].sum().reset_index(),
        x='Category', y='Amount',
        color='Category',
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col5:
    st.subheader("📈 Monthly Trend")
    fig2 = px.line(
        filtered_df.groupby('Month')['Amount'].sum().reset_index(),
        x='Month', y='Amount',
        markers=True,
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# Charts Row 2
# -------------------------
col6, col7 = st.columns(2)

with col6:
    st.subheader("🥧 Essential vs Non-Essential")
    fig3 = px.pie(
        filtered_df,
        names='Type',
        values='Amount',
        hole=0.5,
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True)

with col7:
    st.subheader("💳 Payment Mode")
    fig4 = px.bar(
        filtered_df.groupby('Payment_Mode')['Amount'].sum().reset_index(),
        x='Payment_Mode',
        y='Amount',
        color='Payment_Mode',
        template="plotly_dark"
    )
    st.plotly_chart(fig4, use_container_width=True)

# -------------------------
# Data Table Button
# -------------------------
st.markdown("### 📄 Explore Data")

if st.button("✨ Show Full Data"):
    st.dataframe(filtered_df)