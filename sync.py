import db
import json
import urllib.error
import urllib.request

GELEPHU_LAT = 26.87
GELEPHU_LON = 90.49
OPEN_METRO_URL = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={GELEPHU_LAT}&longitude={GELEPHU_LON}"
    "&current=temperature_2m,precipitation"
)

def fetch_open_meteo_weather(
        latitude: float = GELEPHU_LAT,
        longitude: float = GELEPHU_LON
):

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        "&current=temperature_2m,precipitation"
    )

    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    resp = None
    try:
        resp = urllib.request.urlopen(req,timeout = 10.0)
        raw = resp.read().decode("utf-8")
        payload = json.loads(raw)
        current = payload["current"]
        return {
            "latitude": float(latitude),
            "longitude": float(longitude),
            "temp_c": float(current["temperature_2m"]),
            "precipitation": float(current["precipitation"])
        }
    except (urllib.error.URLError,
        TimeoutError,
        KeyError,
        TypeError,
        ValueError,
        json.JSONDecodeError):
        print("failed")
        raise
    finally:
        if resp is not None:
            resp.close()


def sync_weather(
        latitude: float = GELEPHU_LAT,
        longitude: float = GELEPHU_LON,
):

    db.init_db()
    snapshot = fetch_open_meteo_weather(latitude= latitude, longitude= longitude)
    db.insert_weather(
        latitude=snapshot["latitude"],
        longitude=snapshot["longitude"],
        temp_c=snapshot["temp_c"],
        precipitation=snapshot["precipitation"],
    )

    return snapshot
    


