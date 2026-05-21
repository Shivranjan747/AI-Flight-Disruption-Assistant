import json
import os
from typing import Optional
from src.models.schemas import FlightData

class FlightStatusAgent:
    def __init__(self, mock_data_path: str = "data/flight_mock.json"):
        self.mock_data_path = mock_data_path
        self.data = self._load_data()

    def _load_data(self):
        if os.path.exists(self.mock_data_path):
            with open(self.mock_data_path, "r") as f:
                return json.load(f)
        return {}

    def get_flight_status(self, flight_number: str) -> Optional[FlightData]:
        flight_info = self.data.get(flight_number.upper())
        if not flight_info:
            return None
        
        return FlightData(**flight_info)
