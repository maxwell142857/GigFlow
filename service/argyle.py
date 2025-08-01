import requests
from flask import current_app
from datetime import datetime
from calendar import monthrange

def getToken(id_value):
    url = f"{current_app.config['ARGYLE_SANDBOX_URL']}/v2/user-tokens"
    auth = (
        current_app.config['ARGYLE_USER'],
        current_app.config['ARGYLE_PASSWORD']
    )

    params = {
        "user": id_value
    }

    try:
        response = requests.post(url, json=params, auth=auth, timeout=current_app.config['TIMEOUT'])
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {'error': str(e)}

def getPaystubs(user_id,year,mon):
    start_date = datetime(year, mon, 1).strftime("%Y-%m-%dT00:00:00Z")
    end_day = monthrange(year, mon)[1]
    end_date = datetime(year, mon, end_day, 23, 59, 59).strftime("%Y-%m-%dT%H:%M:%SZ")

    url = f"{current_app.config['ARGYLE_SANDBOX_URL']}/v2/paystubs"
    auth = (
        current_app.config['ARGYLE_USER'],
        current_app.config['ARGYLE_PASSWORD']
    )

    params = {
        "user": user_id,
        "from_start_date": start_date,
        "to_start_date": end_date,
        "limit": 50
    }

    try:
        response = requests.get(url, params=params, auth=auth, timeout=current_app.config['TIMEOUT'])
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {'error': str(e)}
