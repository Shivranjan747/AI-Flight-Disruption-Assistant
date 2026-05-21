from pydantic import BaseModel, Field
from typing import List, Optional

class FlightData(BaseModel):
    flight_number: str
    status: str
    scheduled_departure: str
    estimated_departure: Optional[str]
    delay_reason: Optional[str]
    gate: str

class PolicyAnalysis(BaseModel):
    relevant_policies: List[str]
    eligibility_status: str
    compensation_details: str

class AgentResponse(BaseModel):
    response_text: str
    reasoning_trace: dict
