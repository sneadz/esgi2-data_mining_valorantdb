import os
import requests
import time
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

BASE_URL = "https://api.pandascore.co"

class PandaScoreClient:
    def __init__(self):
        self.api_key = os.getenv("PANDASCORE_API_KEY")
        if not self.api_key:
            raise RuntimeError("PANDASCORE_API_KEY manquant")

        self.headers = {
            "Authorization": f"Bearer {self.api_key}"
        }

    def get(self, endpoint, page_size=100):
        results = []
        page = 1

        while True:
            response = requests.get(
                f"{BASE_URL}{endpoint}",
                headers=self.headers,
                params={
                    "page[size]": page_size,
                    "page[number]": page
                }
            )

            response.raise_for_status()
            data = response.json()

            if not data:
                break

            results.extend(data)
            page += 1
            time.sleep(0.3)

        return results
