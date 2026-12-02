import requests
import json
from config import NOAA_KEY

BASE = "https://www.ncei.noaa.gov/cdo-web/api/v2/stations/"
response = requests.get(BASE)
stations = response.json()
print(NOAA_KEY)
print(json.dumps(stations, indent=2))
