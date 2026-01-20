import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_ENDPOINT = os.getenv('API_ENDPOINT')
API_KEY = os.getenv('API_KEY')

def fetch_resource(resource_id, output_filename):
    url = f"https://api.data.gov.in/resource/{resource_id}"
    params = {
        'api-key': API_KEY,
        'format': 'json',
        'limit': 1000  # Initial limit
    }
    
    try:
        print(f"Fetching data from {url}...")
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            content_type = response.headers.get('Content-Type', '').lower()
            if 'json' in content_type:
                data = response.json()
                records = data.get('records', data.get('data', []))
                
                if not records:
                    print(f"Warning: No records found for {resource_id}.")
                    return
                
                df = pd.DataFrame(records)
                output_file = f'datasets/{output_filename}'
                df.to_csv(output_file, index=False)
                print(f"Data saved to {output_file}")
            else:
                print(f"Response not JSON for {resource_id}")
        else:
            print(f"Failed to fetch {resource_id}. Status: {response.status_code}")
            
    except Exception as e:
        print(f"Error fetching {resource_id}: {e}")

def fetch_data():
    if not API_KEY or 'your_api_key' in API_KEY:
        print("Please set API_KEY in .env")
        return

    # 1. Enrolment Data
    fetch_resource('ecd49b12-3084-4521-8f7e-ca8bf72069ba', 'api_data.csv')
    
    # 2. Update Data
    fetch_resource('19eac040-0b94-49fa-b239-4f2fd8677d53', 'update_data.csv')

if __name__ == "__main__":
    fetch_data()
