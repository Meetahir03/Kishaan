from flask import Flask, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

# Base URL for AgMarkNet API
BASE_URL = "https://api.agmarknet.gov.in/v1/dashboard-data/"

@app.route('/fetch-market-data', methods=['GET'])
def fetch_market_data():
    """
    Fetch agricultural market data from AgMarkNet API
    Query parameters: date, group, commodity, variety, state, district, market, grades, limit
    """
    try:
        # Helper function to format IDs
        def format_id(value, default):
            if value:
                # If already has brackets, return as is
                if value.startswith('[') and value.endswith(']'):
                    return value
                # Otherwise wrap in brackets
                return f'[{value}]'
            return default
        
        # Get parameters from request or use defaults
        params = {
            'dashboard': 'marketwise_price_arrival',
            'date': request.args.get('date', datetime.now().strftime('%Y-%m-%d')),
            'group': format_id(request.args.get('group'), '[100000]'),
            'commodity': format_id(request.args.get('commodity'), '[100001]'),
            'variety': request.args.get('variety', '100021'),
            'state': request.args.get('state', '100006'),
            'district': format_id(request.args.get('district'), '[100007]'),
            'market': format_id(request.args.get('market'), '[100009]'),
            'grades': format_id(request.args.get('grades'), '[4]'),
            'limit': request.args.get('limit', '10'),
            'format': 'json'
        }
        
        # Make request to AgMarkNet API
        headers = {
            'Accept': 'application/json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Origin': 'https://agmarknet.gov.in',
            'Referer': 'https://agmarknet.gov.in/'
        }
        
        response = requests.get(BASE_URL, params=params, headers=headers, timeout=30)
        response.raise_for_status()
        
        return jsonify({
            'success': True,
            'data': response.json(),
            'status_code': response.status_code
        })
        
    except requests.exceptions.RequestException as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/fetch-all-data', methods=['POST'])
def fetch_all_data():
    """
    Fetch data for multiple combinations
    Expects JSON body with arrays of: commodities, states, districts, markets, etc.
    """
    try:
        data = request.get_json()
        
        commodities = data.get('commodities', ['100001'])
        states = data.get('states', ['100006'])
        districts = data.get('districts', ['100007'])
        markets = data.get('markets', ['100009'])
        date = data.get('date', datetime.now().strftime('%Y-%m-%d'))
        
        results = []
        
        for commodity in commodities:
            for state in states:
                for district in districts:
                    for market in markets:
                        params = {
                            'dashboard': 'marketwise_price_arrival',
                            'date': date,
                            'group': '[100000]',
                            'commodity': f'[{commodity}]',
                            'variety': '100021',
                            'state': state,
                            'district': f'[{district}]',
                            'market': f'[{market}]',
                            'grades': '[4]',
                            'limit': '100',
                            'format': 'json'
                        }
                        
                        headers = {
                            'Accept': 'application/json',
                            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                            'Origin': 'https://agmarknet.gov.in',
                            'Referer': 'https://agmarknet.gov.in/'
                        }
                        
                        try:
                            response = requests.get(BASE_URL, params=params, headers=headers, timeout=30)
                            if response.status_code == 200:
                                results.append({
                                    'commodity': commodity,
                                    'state': state,
                                    'district': district,
                                    'market': market,
                                    'data': response.json()
                                })
                        except Exception as e:
                            results.append({
                                'commodity': commodity,
                                'state': state,
                                'district': district,
                                'market': market,
                                'error': str(e)
                            })
        
        return jsonify({
            'success': True,
            'total_requests': len(results),
            'results': results
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
