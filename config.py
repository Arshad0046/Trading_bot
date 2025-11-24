import os
from dotenv import load_dotenv

load_dotenv()

# Binance Spot Testnet Configuration
API_KEY = os.getenv('BINANCE_API_KEY')
API_SECRET = os.getenv('BINANCE_API_SECRET')

# Trading Configuration
DEFAULT_SYMBOL = 'BTCUSDT'
DEFAULT_QUANTITY = 0.001

# Debug info
print(f"🔑 API Key loaded: {API_KEY[:20]}..." if API_KEY else "❌ No API Key found")
print(f"🔒 Secret Key loaded: {API_SECRET[:20]}..." if API_SECRET else "❌ No Secret Key found")