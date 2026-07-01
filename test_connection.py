from bot.client import BinanceClient

client = BinanceClient().get_client()

try:
    account = client.balance()

    print("✅ Connected Successfully!")
    print(account)

except Exception as e:
    print(e)