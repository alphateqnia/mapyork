import requests
from scout.models import WiFiSpot

wifi_url = "https://data.cityofnewyork.us/resource/msus-pupv.json"

def load_wifi(url=wifi_url):
    try:
        # Get data from URL
    except Exception, e:
        print e
