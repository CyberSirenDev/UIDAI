# Aadhaar Enrolment Trends & Market Analysis 📊
> **Hackathon Submission**: Advanced Societal Trends & Anomaly Detection

## 🏆 Project Overview
This project goes beyond basic data visualization to uncover deep **market dynamics** and **operational anomalies** in the Aadhaar ecosystem. By integrating **Enrolment Data** with **Demographic Update Data**, we provide a holistic view of the "Identity Lifecycle"—from acquisition (growth) to maintenance (updates).

## ✨ Key Features
- **🌍 Market Saturation Analysis**: Comparative analysis of New Enrolments vs. Updates to identify if the market is in a "Growth" or "Service" phase.
- **🚨 Anomaly Detection**: Unsupervised learning (`IsolationForest`) to automatically flag unusual spikes in daily enrolments (potential fraud/errors).
- **🔮 Demand Forecasting**: Rolling-average trend signals to aid in infrastructure and capacity planning.
- **👶 Growth Engine Identification**: Quantifying the contribution of the **0-5 age group** to new user acquisition.
- **🗺️ Demographic Heatmaps**: State-wise age distribution for targeted resource allocation.

## 📂 Project Structure
- `comprehensive_analysis.ipynb`: **Start Here!** A narrative Jupyter Notebook containing the full end-to-end analysis, methodology, and code.
- `Aadhaar_Analysis_Report.pdf`: A professional PDF report summarizing high-level insights for policymakers.
- `app_dashboard.py` (Optional): Interactive Streamlit dashboard code.
- `analysis.py`: Modular Python script for batch processing and chart generation.
- `fetch_data.py`: Script to securely fetch the latest datasets from the OGD API.
- `datasets/`: Directory containing `api_data.csv` (Enrolments) and `update_data.csv` (Updates).

## 🚀 How to Run
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Fetch Latest Data** (Optional, data already included):
   ```bash
   python fetch_data.py
   ```
3. **Run Analysis & Generate Report**:
   ```bash
   python analysis.py
   python generate_pdf.py
   ```
   ```
4. **Run Interactive Dashboard (Bonus)**:
   Launch the web app to explore data dynamically:
   ```bash
   streamlit run app_dashboard.py
   ```
5. **Explore the Notebook**:
   Open `comprehensive_analysis.ipynb` in Jupyter/VS Code to walk through the detailed methodology.

## 🛠️ Tech Stack
- **Python**: Core logic
- **Pandas**: Data manipulation
- **Scikit-Learn**: Anomaly detection logic
- **Matplotlib/Seaborn**: Static visualizations
- **FPDF**: Automated report generation

## 💡 Impact
Measurements from this tool can directly influence:
- **Budget Allocation**: Shifting funds from Enrolment Camps to Update Centers in saturated states.
- **Fraud Prevention**: Real-time flagging of anomalous enrolment dates.

## ☁️ Deployment (Optional)
To share this dashboard with the world (or judges):
1. Push this code to **GitHub**.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Connect your repo and click **Deploy**. 
4. *Voila!* You have a live link to share.
