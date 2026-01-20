import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import glob

# Create output directory
if not os.path.exists('output'):
    os.makedirs('output')

def load_file(filepath):
    try:
        df = pd.read_csv(filepath)
        df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y', errors='coerce')
        df.fillna(0, inplace=True)
        # Calculate total if columns exist
        cols = ['age_0_5', 'age_5_17', 'age_18_greater']
        existing_cols = [c for c in cols if c in df.columns]
        if existing_cols:
            for c in existing_cols:
                df[c] = pd.to_numeric(df[c], errors='coerce').fillna(0)
            df['total_enrolment'] = df[existing_cols].sum(axis=1)
        return df
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return pd.DataFrame()

def load_and_clean_data(directory):
    # This function now aggregates EVERYTHING for general stats, 
    # but we will need separate loads for market trends.
    print(f"Loading data from {directory}...")
    all_files = glob.glob(os.path.join(directory, "*.csv"))
    df_list = []
    
    for filename in all_files:
        df_list.append(load_file(filename))
            
    if not df_list:
        return pd.DataFrame()
        
    return pd.concat(df_list, ignore_index=True)

def plot_trends_over_time(df):
    plt.figure(figsize=(12, 6))
    daily_stats = df.groupby('date')[['age_0_5', 'age_5_17', 'age_18_greater']].sum()
    
    # Plotting
    plt.plot(daily_stats.index, daily_stats['age_0_5'], label='Age 0-5')
    plt.plot(daily_stats.index, daily_stats['age_5_17'], label='Age 5-17')
    plt.plot(daily_stats.index, daily_stats['age_18_greater'], label='Age 18+')
    
    plt.title('Daily Aadhaar Enrolment Trends by Age Group')
    plt.xlabel('Date')
    plt.ylabel('Count')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('output/trend_over_time.png')
    plt.close()
    print("Saved trend_over_time.png")

def plot_age_distribution(df):
    plt.figure(figsize=(8, 6))
    total_stats = df[['age_0_5', 'age_5_17', 'age_18_greater']].sum()
    total_stats.plot(kind='bar', color=['skyblue', 'orange', 'green'])
    plt.title('Total Enrolment Distribution by Age Group')
    plt.ylabel('Total Count')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('output/age_distribution.png')
    plt.close()
    print("Saved age_distribution.png")

def plot_top_pincodes(df):
    plt.figure(figsize=(12, 6))
    # Top 10 pincodes by total enrolment
    # Ensure pincode is treated as string/categorical but clean it first if needed
    if 'pincode' in df.columns:
        top_pincodes = df.groupby('pincode')['total_enrolment'].sum().nlargest(10)
        sns.barplot(x=top_pincodes.index.astype(str), y=top_pincodes.values, palette='viridis')
        plt.title('Top 10 Pincodes by Enrolment Count')
        plt.xlabel('Pincode')
        plt.ylabel('Total Enrolment')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('output/top_pincodes.png')
        plt.close()
        print("Saved top_pincodes.png")
    else:
        print("Pincode column missing, skipping plot.")

def plot_state_distribution(df):
    if 'state' not in df.columns:
        print("State column missing, skipping state plot.")
        return

    plt.figure(figsize=(14, 8))
    state_stats = df.groupby('state')['total_enrolment'].sum().sort_values(ascending=False).head(15)
    sns.barplot(x=state_stats.values, y=state_stats.index, palette='magma')
    plt.title('Top 15 States by Total Enrolment')
    plt.xlabel('Total Enrolment')
    plt.ylabel('State')
    plt.tight_layout()
    plt.savefig('output/state_distribution.png')
    plt.close()
    print("Saved state_distribution.png")

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def plot_heatmap(df):
    if 'state' not in df.columns:
        return
        
    plt.figure(figsize=(12, 10))
    # Aggregate age groups by state
    state_age = df.groupby('state')[['age_0_5', 'age_5_17', 'age_18_greater']].sum()
    
    # Select top 20 states by volume for readability
    top_states = state_age.sum(axis=1).nlargest(20).index
    subset = state_age.loc[top_states]
    
    # Normalize row-wise to show proportion of age groups per state
    subset_pct = subset.div(subset.sum(axis=1), axis=0) * 100
    
    sns.heatmap(subset_pct, annot=True, fmt='.1f', cmap='YlGnBu')
    plt.title('Age Group Distribution by State (%)')
    plt.xlabel('Age Group')
    plt.ylabel('State')
    plt.tight_layout()
    plt.savefig('output/age_state_heatmap.png')
    plt.close()
    print("Saved age_state_heatmap.png")

def detect_and_plot_anomalies(df):
    if df.empty:
        return

    # Data prep
    data_for_model = df.groupby('date')['total_enrolment'].sum().reset_index()
    if len(data_for_model) < 10:
        print("Not enough data points for anomaly detection.")
        return

    scaler = StandardScaler()
    X = scaler.fit_transform(data_for_model[['total_enrolment']])
    
    # Isolation Forest
    iso = IsolationForest(contamination=0.05, random_state=42)
    data_for_model['anomaly'] = iso.fit_predict(X)
    
    anomalies = data_for_model[data_for_model['anomaly'] == -1]
    
    plt.figure(figsize=(12, 6))
    plt.plot(data_for_model['date'], data_for_model['total_enrolment'], label='Daily Enrolment', alpha=0.7)
    plt.scatter(anomalies['date'], anomalies['total_enrolment'], c='red', s=50, label='Anomaly')
    
    plt.title('Anomaly Detection: Unusual Enrolment Spikes/Drops')
    plt.xlabel('Date')
    plt.ylabel('Enrolment Count')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('output/anomalies.png')
    plt.close()
    print("Saved anomalies.png")

def plot_forecast_signal(df):
    if df.empty:
        return
        
    daily_trend = df.groupby('date')['total_enrolment'].sum()
    if len(daily_trend) < 7:
        return
        
    rolling_mean = daily_trend.rolling(window=7).mean()
    
    plt.figure(figsize=(12, 6))
    plt.plot(daily_trend.index, daily_trend, label='Actual Daily', alpha=0.4)
    plt.plot(rolling_mean.index, rolling_mean, label='7-Day Rolling Trend', color='red', linewidth=2)
    plt.title('Enrolment Demand Forecasting (Trend Signal)')
    plt.xlabel('Date')
    plt.ylabel('Count')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('output/forecast.png')
    plt.close()
    print("Saved forecast.png")

def main():
    data_dir = 'datasets'
    if not os.path.exists(data_dir):
        print(f"Error: {data_dir} not found.")
        return

    # Load specific datasets for comparative analysis
    enrolment_file = os.path.join(data_dir, 'api_data.csv')
    update_file = os.path.join(data_dir, 'update_data.csv')
    
    e_df = load_file(enrolment_file)
    u_df = load_file(update_file)
    
    # Combined df for general stats (legacy support)
    df = pd.concat([e_df, u_df], ignore_index=True) if not e_df.empty and not u_df.empty else e_df

    if df.empty:
        print("DataFrame is empty.")
        return
        
    # General Plots
    plot_trends_over_time(df)
    plot_age_distribution(df)
    plot_top_pincodes(df)
    plot_state_distribution(df)
    
    # Advanced Plots
    try:
        plot_heatmap(df)
        detect_and_plot_anomalies(df)
        plot_forecast_signal(df)
    except Exception as e:
        print(f"Error in advanced plotting: {e}")
        
    # Market Trends Comparison
    try:
        plot_market_trends(e_df, u_df)
    except Exception as e:
        print(f"Error in market trends: {e}")
    
    print("Analysis complete. Charts saved to output/.")

def plot_market_trends(enrolment_df, update_df):
    if enrolment_df.empty or update_df.empty:
        print("Missing data for market trends analysis.")
        return

    # Aggregate by date
    e_trend = enrolment_df.groupby('date')['total_enrolment'].sum()
    u_trend = update_df.groupby('date')['total_enrolment'].sum() # columns are same name in both datasets
    
    # Combine
    market_df = pd.DataFrame({'New Enrolments': e_trend, 'Updates (Maintenance)': u_trend}).fillna(0)
    
    plt.figure(figsize=(14, 7))
    sns.lineplot(data=market_df, linewidth=2.5)
    plt.title('Market Trends: Acquisition (Enrolments) vs Retention (Updates)')
    plt.ylabel('Volume')
    plt.xlabel('Date')
    
    # Add annotations for Market Insights
    if not market_df.empty:
        last_date = market_df.index.max()
        last_e = market_df['New Enrolments'].iloc[-1]
        last_u = market_df['Updates (Maintenance)'].iloc[-1]
        
        status = "SATURATED" if last_u > last_e else "GROWING"
        plt.text(last_date, max(last_e, last_u), f"Market Status: {status}", 
                 bbox=dict(facecolor='yellow', alpha=0.5))
    
    plt.grid(True, linestyle='--')
    plt.tight_layout()
    plt.savefig('output/market_trends.png')
    plt.close()
    print("Saved market_trends.png")

    # Growth Engine Analysis (Is 0-5 the main driver?)
    if 'age_0_5' in enrolment_df.columns:
        total_new = enrolment_df['total_enrolment'].sum()
        child_new = enrolment_df['age_0_5'].sum()
        pct_child = (child_new / total_new) * 100 if total_new > 0 else 0
        
        plt.figure(figsize=(6, 6))
        plt.pie([child_new, total_new - child_new], labels=['Child (0-5)', 'Adults/Others'], 
                autopct='%1.1f%%', colors=['#ff9999','#66b3ff'], startangle=90)
        plt.title(f'Growth Engine Analysis\n(Child Enrolment Share: {pct_child:.1f}%)')
        plt.tight_layout()
        plt.savefig('output/growth_engine.png')
        plt.close()
        print("Saved growth_engine.png")



if __name__ == "__main__":
    main()
