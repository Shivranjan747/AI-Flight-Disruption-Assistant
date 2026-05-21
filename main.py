from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.agents.flight_agent import FlightStatusAgent
from src.agents.policy_agent import PolicyReasoningAgent
from src.agents.response_agent import CustomerResponseAgent
from src.models.schemas import AgentResponse

app = FastAPI(title="AI Flight Disruption Assistant API")

# Initialize Agents
flight_agent = FlightStatusAgent()
policy_agent = PolicyReasoningAgent()
response_agent = CustomerResponseAgent()

class QueryRequest(BaseModel):
    flight_number: str
    question: str

@app.post("/query", response_model=AgentResponse)
async def handle_query(request: QueryRequest):
    # 1. Get Flight Status
    flight_data = flight_agent.get_flight_status(request.flight_number)
    if not flight_data:
        raise HTTPException(status_code=404, detail=f"Flight {request.flight_number} not found.")

    # 2. Analyze Policy
    policy_analysis = policy_agent.analyze_policy(flight_data, request.question)

    # 3. Generate Response
    final_response = response_agent.generate_response(flight_data, policy_analysis, request.question)

    return final_response

@app.get("/health")
def health_check():
    return {"status": "active"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
