import requests

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

def fetch_earthquakes():
    params = {
        "format": "geojson",
        "limit": 50
    }

    response = requests.get(URL, params=params)
    response.raise_for_status()
    return response.json()