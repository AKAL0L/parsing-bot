from telebot.async_telebot import AsyncTeleBot
import asyncio
import requests

bot = AsyncTeleBot('8143914785:AAEayY6z6JENM-LEf_17Oj0C3NxglZRoOgs')

@bot.message_handler(commands=['start'])
async def start_message(message):
    await bot.send_message(message.chat.id, 'Hello! Send me a cryptocurrency symbol (like BTC or ETH) to get its current price in USD.')

@bot.message_handler(commands=['get_rates'])
async def get_rates(message):
    binance_rates = get_binance_rates()
    coinbase_rates = get_coinbase_rates()
    okx_rates = get_okx_rates()
    await bot.send_message(message.chat.id, f"""current rates:
- Binance {binance_rates}
- coinbase {coinbase_rates}
- Okx {okx_rates}""")

def get_binance_rates():
    url = 'https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search'

    headers= {
        'accept': "*/*",
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36 OPR/120.0.0.0 '
    }
    params ={
        "fiat": "USD", "page": 1, "rows": 10, "tradeType": "BUY", "asset": "USDT", "countries": [],
         "proMerchantAds": False,
         "shieldMerchantAds": False,
         "filterType": "tradable", "periods": [],
         "additionalKycVerifyFilter": 0, "publisherType": "merchant", "payTypes": [],
         "classifies": ["mass", "profession", "fiat_trade"], "tradedWith": False, "followed": False,
         "transAmount": 10000
    }
    response = requests.post(url=url, headers=headers, json=params).json()
    return response['data'][0]['adv']['price']

def get_coinbase_rates():
    url = 'https://api.exchange.coinbase.com/products/USDT-USD/ticker'

    response = requests.get(url=url).json()
    return response['price'][0]

def get_okx_rates():
    url = 'https://www.okx.com/api/v5/market/ticker?instId=USDT-USD'

    response = requests.get(url=url).json()
    return response['data'][0]['last']



if __name__ == '__main__':
    asyncio.run(bot.polling())
