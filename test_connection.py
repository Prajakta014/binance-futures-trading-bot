from bot.client import get_client

try:
    client = get_client()

    account = client.futures_account()

    print("\nCONNECTED SUCCESSFULLY")
    print("Total Assets:", account.get("totalWalletBalance"))

except Exception as e:
    print("ERROR:", e)