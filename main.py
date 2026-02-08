from dotenv import load_dotenv
import os
import requests
from datetime import datetime

current_datetime = datetime.now()

load_dotenv()
APP_ID = os.getenv("app_id")
API_KEY = os.getenv("api_key")
auth_key = os.getenv("sheety_auth")
sheety_url = os.getenv("sheety_url")

base_url = "https://app.100daysofpython.dev"
url = f"{base_url}/v1/nutrition/natural/exercise"

headers = {
    "Content-Type": "application/json",
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

answer = input('what exercise do you want to track: ')

data = {
    "query": f"{answer}"
}

response = requests.post(url, headers=headers, json=data)
result = response.json()
print(result)
for exercise in result["exercises"]:
    body_sheety = {
        "workout":{
        "date":current_datetime.strftime("%d/%m/%Y"),
        "time":current_datetime.strftime("%H:%M:%S"),
        "exercise":exercise["name"],
        "duration":exercise["duration_min"],
        "calories":exercise["nf_calories"],
        }
    }

hedder_sheety={
    "authorization": f"Bearer {auth_key}",
}
post_to_sheet = requests.post(url=sheety_url,json=body_sheety,headers=hedder_sheety)

