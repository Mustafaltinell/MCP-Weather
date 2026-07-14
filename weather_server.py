from mcp.server.fastmcp import FastMCP
import httpx


mcp = FastMCP("Weather Server")


def weather_code_to_text(code: int) -> str:
    weather_codes = {
        0: "Açık",
        1: "Çoğunlukla açık",
        2: "Parçalı bulutlu",
        3: "Kapalı",
        45: "Sisli",
        48: "Kırağılı sis",
        51: "Hafif çisenti",
        53: "Orta şiddetli çisenti",
        55: "Yoğun çisenti",
        61: "Hafif yağmur",
        63: "Orta şiddetli yağmur",
        65: "Şiddetli yağmur",
        71: "Hafif kar",
        73: "Orta şiddetli kar",
        75: "Yoğun kar",
        80: "Hafif sağanak",
        81: "Orta şiddetli sağanak",
        82: "Şiddetli sağanak",
        95: "Gök gürültülü fırtına",
    }

    return weather_codes.get(code, "Bilinmeyen hava durumu")


@mcp.tool()
async def get_weather(city: str) -> str:
    """
    Verilen şehrin güncel hava durumunu getirir.
    """

    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

    geocoding_params = {
        "name": city,
        "count": 1,
        "language": "tr",
        "format": "json",
    }

    async with httpx.AsyncClient() as client:
        location_response = await client.get(
            geocoding_url,
            params=geocoding_params,
        )

        location_response.raise_for_status()
        location_data = location_response.json()

        locations = location_data.get("results")

        if not locations:
            return f"{city} isimli şehir bulunamadı."

        location = locations[0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "weather_code,"
                "wind_speed_10m"
            ),
            "timezone": "auto",
        }

        weather_response = await client.get(
            weather_url,
            params=weather_params,
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

    current = weather_data["current"]

    city_name = location["name"]
    country = location.get("country", "")
    weather_text = weather_code_to_text(current["weather_code"])

    return (
        f"{city_name}, {country} için güncel hava durumu:\n"
        f"Durum: {weather_text}\n"
        f"Sıcaklık: {current['temperature_2m']} °C\n"
        f"Hissedilen: {current['apparent_temperature']} °C\n"
        f"Nem: %{current['relative_humidity_2m']}\n"
        f"Rüzgâr: {current['wind_speed_10m']} km/sa"
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")