import json
import asyncio
import aiohttp
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class WeatherService:
    BASE_URL = "https://wttr.in/{}?format=j1"

    async def fetch_weather(self, session, city):
        # Primary API (wttr.in)
        url = f"https://wttr.in/{city}?format=j1"

        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as response:
                data = await response.json()

                if "current_condition" in data:
                    weather_desc = data["current_condition"][0]["weatherDesc"][0]["value"]
                    logging.info(f"{city} (wttr): {weather_desc}")
                    return weather_desc

        except Exception as e:
            logging.warning(f"wttr failed for {city}, switching API...")

        # 🔁 Fallback API (WeatherAPI)
        try:
            fallback_url = f"http://api.weatherapi.com/v1/current.json?key=demo&q={city}"

            async with session.get(fallback_url) as response:
                data = await response.json()

                if "current" in data:
                    weather_desc = data["current"]["condition"]["text"]
                    logging.info(f"{city} (fallback): {weather_desc}")
                    return weather_desc

        except Exception as e:
            logging.error(f"Fallback also failed for {city}: {e}")

        return None

class OrderProcessor:
    def __init__(self):
        self.weather_service = WeatherService()

    def generate_apology(self, customer, city, weather):
        return (
            f"Hi {customer}, your order to {city} is delayed due to "
            f"{weather.lower()}. We appreciate your patience!"
        )

    def check_delay(self, weather_desc):
        if not weather_desc:
            return False

        weather = weather_desc.lower()

        delay_conditions = [
            "rain",
            "snow",
            "storm",
            "extreme",
            "thunder",
            "drizzle",
            "mist",
            "fog",
            "smoke"
        ]

        return any(word in weather for word in delay_conditions)

    async def process_single_order(self, session, order):
        city = order.get("city")

        weather_desc = await self.weather_service.fetch_weather(session, city)

        if weather_desc is None:
            order["status"] = "Error"
            order["message"] = "Invalid city or weather data unavailable"
            return order

        if self.check_delay(weather_desc):
            order["status"] = "Delayed"
            order["message"] = self.generate_apology(
                order["customer"], city, weather_desc
            )
        else:
            order["status"] = "On Time"

        return order

    async def process_orders(self, input_file, output_file):
        try:
            with open(input_file, "r") as f:
                orders = json.load(f)

        except Exception as e:
            logging.error(f"Error reading JSON: {e}")
            return

        async with aiohttp.ClientSession() as session:
            tasks = [
                self.process_single_order(session, order)
                for order in orders
            ]

            # Parallel execution
            updated_orders = await asyncio.gather(*tasks)

        try:
            with open(output_file, "w") as f:
                json.dump(updated_orders, f, indent=2)

            logging.info("Processing completed. Check updated_orders.json")

        except Exception as e:
            logging.error(f"Error writing JSON: {e}")
            return

        # Summary Report
        delayed = sum(1 for o in updated_orders if o.get("status") == "Delayed")
        on_time = sum(1 for o in updated_orders if o.get("status") == "On Time")
        errors = sum(1 for o in updated_orders if o.get("status") == "Error")

        print("\n📊 Summary Report:")
        print(f"✅ On Time: {on_time}")
        print(f"⚠️ Delayed: {delayed}")
        print(f"❌ Errors: {errors}")


# Entry point
if __name__ == "__main__":
    processor = OrderProcessor()
    asyncio.run(
        processor.process_orders("orders.json", "updated_orders.json")
    )