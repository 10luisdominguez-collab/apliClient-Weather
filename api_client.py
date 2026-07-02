import requests

def obtener_clima(latitud, longitud):
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitud}&longitude={longitud}"
        "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )

    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        datos_json = response.json()
        return datos_json
    else:
        return {}