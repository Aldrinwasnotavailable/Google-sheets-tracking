import requests
import datetime
from var import APP_ID, API_KEY, SHEETY_API,url

now = datetime.datetime.now()
date = now.strftime("%d%m%Y")
time = now.strftime("%X")

headers = {
    'Content-Type': 'application/json',
    'x-app-id': APP_ID,
    'x-app-key': API_KEY
}

Excercise = str(input("Tell us which exercise you did:"))

body = {
    "query": Excercise
}

response = requests.post(url, headers=headers, json=body)
result = response.json()

for exercise in result["exercises"]:
    data = {
        "workout":{
            "date": date,
            "time": time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories" : exercise["nf_calories"]
        }
    }

bearer_headers = {
#"Authorization": f"Bearer {TOKEN NAME}"
}

sheet_response = requests.post(
    SHEETY_API, 
    json=data, 
    headers=bearer_headers
)