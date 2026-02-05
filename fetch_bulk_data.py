import requests
import json
from datetime import datetime, timedelta

# API endpoint
API_URL = "http://127.0.0.1:5000/fetch-market-data"

def fetch_historical_data(days=7):
    """Fetch data for multiple days"""
    all_data = []
    
    for i in range(days):
        date = (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d')
        print(f"Fetching data for {date}...")
        
        try:
            response = requests.get(API_URL, params={
                'date': date,
                'limit': 100
            }, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    all_data.append({
                        'date': date,
                        'data': data['data']
                    })
                    print(f"✓ Fetched {len(data['data']['data']['records'])} records for {date}")
            else:
                print(f"✗ Failed for {date}: Status {response.status_code}")
                
        except Exception as e:
            print(f"✗ Error for {date}: {str(e)}")
    
    return all_data

def fetch_multiple_states(states, date=None):
    """Fetch data for multiple states"""
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    
    all_data = []
    
    for state in states:
        print(f"Fetching data for state {state}...")
        
        try:
            response = requests.get(API_URL, params={
                'date': date,
                'state': state,
                'limit': 100
            }, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    all_data.append({
                        'state': state,
                        'date': date,
                        'data': data['data']
                    })
                    print(f"✓ Fetched data for state {state}")
            else:
                print(f"✗ Failed for state {state}")
                
        except Exception as e:
            print(f"✗ Error for state {state}: {str(e)}")
    
    return all_data

if __name__ == "__main__":
    print("=== Fetching Historical Data (Last 7 Days) ===\n")
    historical_data = fetch_historical_data(days=7)
    
    # Save historical data
    with open('historical_data.json', 'w', encoding='utf-8') as f:
        json.dump(historical_data, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Saved historical data to historical_data.json")
    print(f"Total days fetched: {len(historical_data)}")
    
    # Calculate total records
    total_records = sum(len(day['data']['data']['records']) for day in historical_data)
    print(f"Total records: {total_records}")
    
    print("\n=== Fetching Data for Multiple States ===\n")
    # Common state IDs (you can add more)
    states = ['100006', '100007', '100008', '100009', '100010']
    state_data = fetch_multiple_states(states)
    
    # Save state data
    with open('state_data.json', 'w', encoding='utf-8') as f:
        json.dump(state_data, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Saved state data to state_data.json")
    print(f"Total states fetched: {len(state_data)}")
