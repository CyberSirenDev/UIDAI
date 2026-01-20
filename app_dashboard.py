import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Page Config
st.set_page_config(page_title="Aadhaar Analytics Dashboard", layout="wide")
st.title("📊 Aadhaar Enrolment & Market Dynamics Dashboard")

# Data Loading
@st.cache_data
def load_data():
    data_dir = 'datasets'
    if not os.path.exists(data_dir):
        return pd.DataFrame(), pd.DataFrame()
        
    def read_clean(f):
        if not os.path.exists(f): return pd.DataFrame()
        df = pd.read_csv(f)
        df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y', errors='coerce')
        df.fillna(0, inplace=True)
        cols = ['age_0_5', 'age_5_17', 'age_18_greater']
        for c in cols:
            if c in df.columns:
                df[c] = pd.to_numeric(df[c], errors='coerce').fillna(0)
        df['total'] = df[cols].sum(axis=1) if set(cols).issubset(df.columns) else 0
        return df

    e_df = read_clean(os.path.join(data_dir, 'api_data.csv'))
    u_df = read_clean(os.path.join(data_dir, 'update_data.csv'))
    return e_df, u_df

e_df, u_df = load_data()

if e_df.empty:
    st.error("No data found. Please run `fetch_data.py` first.")
    st.stop()

# Sidebar
st.sidebar.header("Filter Options")
all_states = sorted(list(set(e_df['state'].unique()) | set(u_df['state'].unique()))) if 'state' in e_df.columns else []
selected_state = st.sidebar.selectbox("Select State", ["All India"] + all_states)

# Filter Data
if selected_state != "All India":
    e_df_filtered = e_df[e_df['state'] == selected_state]
    u_df_filtered = u_df[u_df['state'] == selected_state]
else:
    e_df_filtered = e_df
    u_df_filtered = u_df

# Sidebar - Download Report
report_path = "Aadhaar_Analysis_Report.pdf"
if os.path.exists(report_path):
    with open(report_path, "rb") as pdf_file:
        st.sidebar.download_button(
            label="📄 Download Full PDF Report",
            data=pdf_file,
            file_name="Aadhaar_Analysis_Report.pdf",
            mime="application/pdf"
        )
else:
    st.sidebar.warning("XXX PDF Report not found. Run generate_pdf.py first.")

# KPI Row
c1, c2, c3 = st.columns(3)
c1.metric("Total New Enrolments", f"{e_df_filtered['total'].sum():,.0f}")
c2.metric("Total Updates", f"{u_df_filtered['total'].sum():,.0f}")
saturation = (u_df_filtered['total'].sum() / e_df_filtered['total'].sum()) * 100 if e_df_filtered['total'].sum() > 0 else 0
c3.metric("Saturation Index (Updates/Enrolments)", f"{saturation:.1f}%")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📈 Market Trends", "🗺️ Demographics", "🚨 Anomalies", "📄 Data"])

with tab1:
    st.subheader("Acquisition (Enrolments) vs Maintenance (Updates)")
    
    e_daily = e_df_filtered.groupby('date')['total'].sum().reset_index()
    u_daily = u_df_filtered.groupby('date')['total'].sum().reset_index()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=e_daily['date'], y=e_daily['total'], mode='lines', name='New Enrolments'))
    fig.add_trace(go.Scatter(x=u_daily['date'], y=u_daily['total'], mode='lines', name='Updates'))
    fig.update_layout(title="Daily Volume Comparison", xaxis_title="Date", yaxis_title="Volume")
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("💡 **Insight**: If Updates (Orange) line is consistently higher than Enrolments (Blue), the market is saturated and shifting to usage/maintenance phase.")

with tab2:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Age Group Distribution")
        age_cols = ['age_0_5', 'age_5_17', 'age_18_greater']
        age_sums = e_df_filtered[age_cols].sum()
        fig_pie = px.pie(values=age_sums.values, names=age_sums.index, title="Enrolment Share by Age")
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.subheader("Geographic Heatmap (All India)")
        if selected_state == "All India":
            state_sums = e_df.groupby('state')['total'].sum().reset_index().sort_values('total', ascending=False).head(10)
            fig_bar = px.bar(state_sums, x='total', y='state', orientation='h', title="Top 10 States by Volume")
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.write("Select 'All India' to compare states.")

with tab3:
    st.subheader("Operational Anomaly Detection")
    st.write("Using Isolation Forest to detect unusual spikes in data.")
    
    daily_total = e_df_filtered.groupby('date')['total'].sum().reset_index()
    if len(daily_total) > 10:
        scaler = StandardScaler()
        X = scaler.fit_transform(daily_total[['total']])
        iso = IsolationForest(contamination=0.05, random_state=42)
        daily_total['anomaly'] = iso.fit_predict(X)
        
        anomalies = daily_total[daily_total['anomaly'] == -1]
        
        fig_anom = px.scatter(daily_total, x='date', y='total', color=daily_total['anomaly'].astype(str),
                             color_discrete_map={'-1': 'red', '1': 'blue'},
                             title="Detected Anomalies (Red dots)")
        st.plotly_chart(fig_anom, use_container_width=True)
    else:
        st.warning("Not enough data points for anomaly detection.")

with tab4:
    st.dataframe(e_df_filtered.head(100))
