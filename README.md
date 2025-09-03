Crypto Price Telegram Bot
This is a Telegram bot that fetches and displays the current price of USDT in USD from multiple cryptocurrency exchanges (Binance, Coinbase, and OKX) using their public APIs.
Features

/start: Displays a welcome message and instructions to send a cryptocurrency symbol (e.g., BTC or ETH) to get its price in USD.
/get_rates: Retrieves and displays the current USDT/USD prices from Binance, Coinbase, and OKX.

Requirements

Python 3.8+
telebot library (pip install pyTelegramBotAPI)
requests library (pip install requests)
asyncio (included in Python standard library)

Setup

Install Dependencies:
pip install pyTelegramBotAPI requests


Configure Telegram Bot Token:

Replace '8143914785:AAEayY6z6JENM-LEf_17Oj0C3NxglZRoOgs' in the code with your own Telegram bot token obtained from BotFather.


Run the Bot:
python bot.py



Usage

Start the bot by sending the /start command in Telegram. It will respond with a welcome message.
Use the /get_rates command to fetch the latest USDT/USD prices from:
Binance (P2P API)
Coinbase (Public API)
OKX (Public API)


The bot will return the prices in a formatted message.

Code Structure

bot.py: Main script containing the bot logic and API requests.
AsyncTeleBot: Handles Telegram bot interactions.
get_binance_rates(): Fetches USDT/USD price from Binance P2P API.
get_coinbase_rates(): Fetches USDT/USD price from Coinbase API.
get_okx_rates(): Fetches USDT/USD price from OKX API.



Notes

The bot uses public APIs, so no authentication is required.
Ensure a stable internet connection to avoid API request failures.
The Binance P2P API is used with specific parameters (e.g., tradeType: BUY, asset: USDT, fiat: USD) to fetch relevant prices.
Error handling for API requests is minimal; consider adding try-except blocks for production use.
The bot currently supports USDT/USD; additional cryptocurrencies can be added by modifying the API parameters and message handlers.

Limitations

The /start command mentions support for other cryptocurrencies (e.g., BTC, ETH), but the current implementation only handles USDT/USD for /get_rates.
API rate limits may apply; check the respective exchange documentation for details.
The Coinbase API response parsing assumes a specific structure (response['price'][0]), which may need adjustment based on actual API response.

Future Improvements

Add support for more cryptocurrencies.
Implement error handling for failed API requests.
Add caching to reduce API calls.
Expand the bot to support additional commands (e.g., historical price data).
