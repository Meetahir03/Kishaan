# AgMarkNet API Server 🌾

A Flask-based API server to fetch agricultural market data from India's AgMarkNet system. Get real-time commodity prices, arrival data, and MSP information across multiple states and markets.

## Features

- ✅ Real-time agricultural commodity data
- ✅ Historical data fetching (multiple days)
- ✅ Multi-state and multi-market queries
- ✅ Price trends and arrival quantities
- ✅ MSP (Minimum Support Price) information
- ✅ Support for 24+ commodities including cereals, pulses, oil seeds, and vegetables

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd agriDATA

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

1. Start the API server:
```bash
python api_server.py
```

2. Server runs on `http://localhost:5000`

3. Test the health endpoint:
```bash
curl http://localhost:5000/health
```

## API Endpoints

### 1. GET /fetch-market-data
Fetch data for a single query with optional parameters.

**Example:**
```bash
curl "http://localhost:5000/fetch-market-data?date=2026-02-06&commodity=100001&state=100006"
```

**Query Parameters:**
- `date` - Date in YYYY-MM-DD format (default: today)
- `group` - Group ID (default: [100000])
- `commodity` - Commodity ID (default: [100001])
- `variety` - Variety ID (default: 100021)
- `state` - State ID (default: 100006)
- `district` - District ID (default: [100007])
- `market` - Market ID (default: [100009])
- `grades` - Grade ID (default: [4])
- `limit` - Number of records (default: 10, max: 100)

### 2. POST /fetch-all-data
Fetch data for multiple combinations of commodities, states, districts, and markets.

**Example:**
```bash
curl -X POST http://localhost:5000/fetch-all-data \
  -H "Content-Type: application/json" \
  -d '{
    "commodities": ["100001", "100002"],
    "states": ["100006", "100007"],
    "districts": ["100007", "100008"],
    "markets": ["100009", "100010"],
    "date": "2026-02-06"
  }'
```

### 3. GET /health
Health check endpoint.

```bash
curl http://localhost:5000/health
```

## Bulk Data Fetching

Use the included script to fetch historical and multi-state data:

```bash
python fetch_bulk_data.py
```

This will:
- Fetch last 7 days of market data
- Fetch data from multiple states
- Save results to `historical_data.json` and `state_data.json`

## Data Structure

Each commodity record includes:
- Commodity name and group
- Current and historical prices (3 days)
- Arrival quantities in metric tonnes
- MSP (Minimum Support Price)
- Price trends (up/down)
- Reported date

## Supported Commodities

**Cereals:** Bajra, Barley, Jowar, Maize, Paddy, Ragi, Wheat

**Oil Seeds:** Copra, Groundnut, Mustard, Niger Seed, Safflower, Sesame, Soybean, Sunflower

**Pulses:** Arhar, Bengal Gram, Black Gram, Green Gram, Lentil

**Fibre Crops:** Cotton

**Vegetables:** Onion, Potato, Tomato

## Project Structure

```
agriDATA/
├── api_server.py          # Main Flask API server
├── fetch_bulk_data.py     # Bulk data fetching script
├── requirements.txt       # Python dependencies
├── README.md             # Documentation
└── request/
    └── req1              # Sample API request reference
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Acknowledgments

Data source: [AgMarkNet](https://agmarknet.gov.in/) - Government of India's agricultural marketing information network.
