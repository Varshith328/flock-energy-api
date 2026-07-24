import httpx

from app.config import BASE_URL
from app.config import EMAIL
from app.config import PASSWORD
from app.config import REQUEST_TIMEOUT
from app.models import (
    Meter,
    MeterListResponse,
    MeterDetail,
    GeoLocation,
    EnergyReading,
    EnergyResponse,
)

# geo = client.get_meter_geo("J100000")

# print(geo)
class FlockClient:

    def __init__(self):

        self.base_url = BASE_URL

        self.client = httpx.Client(
            base_url=BASE_URL,
            timeout=REQUEST_TIMEOUT,
            follow_redirects=True
        )
        self.login()

    def login(self):

        response = self.client.post(
            "/login",
            data={
                "email": EMAIL,
                "password": PASSWORD,
            },
            headers={
                "Accept": "application/json",
                "Origin": BASE_URL,
                "Referer": f"{BASE_URL}/login",
                "x-sveltekit-action": "true",
                "Content-Type": "application/x-www-form-urlencoded",
            },
        )

        print("Login Status:", response.status_code)
        print(response.text)

        response.raise_for_status()

        return response

    def get_meters(self, page=1, search=""):

        response = self.client.get(
            "/portal/meters/search",
            params={
                "q": search,
                "page": page
            }
        )

        response.raise_for_status()

        return response.json()
    
    def get_meter_details(self, meter_id: str):

        response = self.client.get(
            f"/meters/{meter_id}/__data.json"
        )

        response.raise_for_status()

        obj = response.json()

        data = obj["nodes"][2]["data"]

        return {
            "meterId": data[1],
            "serialNo": data[8],
            "make": data[11],
            "phaseType": data[14],
            "installationStatus": data[17],
            "installationType": data[20],
            "zone": data[22],
            "circle": data[23],
            "division": data[24],
            "subdivision": data[25],
            "substation": data[26],
            "feeder": data[27],
            "dt": data[28],
        }
    def get_meter_geo(self, meter_id: str):

        response = self.client.get(
            f"/portal/meters/{meter_id}/geo"
        )

        response.raise_for_status()

        return response.json()["data"]

    def get_meter_energy(self, meter_id: str):

        response = self.client.get(
            f"/portal/meters/{meter_id}/energy"
        )

        response.raise_for_status()

        obj = response.json()

        return EnergyResponse(**obj).data