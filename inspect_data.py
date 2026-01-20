import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
try:
    df = pd.read_csv('datasets/pune_aadhar.csv')
    print("Columns List:")
    for col in df.columns:
        print(col)
    print("\nFirst row values:")
    print(df.iloc[0])
except Exception as e:
    print("Error:", e)
