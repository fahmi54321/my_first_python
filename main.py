import requests
from twilio.rest import Client

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = "xxx"
auth_token = "xxx"
api_secret = "xxx"
account_sid = "xxx"

weather_params = {
    "lat": -7.28321136677068,
    "lon": 112.75278495072769,
    "appid": api_key,
    "cnt": 4,
}

response = requests.get(OWM_Endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    client = Client(auth_token, api_secret, account_sid)

    message = client.messages.create(
        body="sms_appointment_reminders",
        from_="+17372212163",
        to="xxx",
    )

    print(message.status)