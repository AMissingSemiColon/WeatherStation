import requests
import json
from config import NOAA_KEY

BASE = "https://www.ncei.noaa.gov/cdo-web/api/v2/stations/"
response = requests.get(BASE)
stations = response.json()
print(json.dumps(stations[0], indent=2))
