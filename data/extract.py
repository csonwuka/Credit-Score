import base64
import requests


def get_access_token(consumer_key, consumer_secret):
    token_url = "https://api.mtn.com/v1/oauth/access_token?grant_type=client_credentials"

    # Create Basic Auth header
    raw = f"{consumer_key}:{consumer_secret}".encode("utf-8")
    encoded = base64.b64encode(raw).decode("utf-8")

    headers = {
        "Authorization": f"Basic {encoded}",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    response = requests.post(token_url, headers=headers)

    if response.status_code != 200:
        raise Exception("Failed to get access token", response.text)

    return response.json().get("access_token")


def get_user_balance(phone_number):
    consumer_key = "W9zAcBQMSsw3O7Ce8zHnd6Kc4w5qhq83"
    consumer_secret = "OwuWa5FWIw7g5KhP"

    token = get_access_token(consumer_key, consumer_secret)

    # url = f"https://api.mtn.com/v1/customers/{'onwukasamm@gmail.com'}/score"
    # url2 = f"https://api.mtn.com/v1/customers/test/score"
    url3 = "https://api.mtn.com/v1/accountholders/id"
    querystring = {"type": "Loyalty"}

    headers = {
        "Authorization": f"Bearer {token}",
        "X-API-Key": token,
        "Content-Type": "application/json"
    }

    response = requests.get(url3, headers=headers, params=querystring)
    return response.text


print(get_user_balance(9030326723))
