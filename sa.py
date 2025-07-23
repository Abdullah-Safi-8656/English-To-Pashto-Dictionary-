import requests

safi=requests.get("https://catfact.ninja/fact")

if safi.status_code==200:
    data= safi.json()
    print(data['fact'])