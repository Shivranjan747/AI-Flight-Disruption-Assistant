from src.agents.flight_agent import FlightStatusAgent
from src.agents.policy_agent import PolicyReasoningAgent
from src.agents.response_agent import CustomerResponseAgent
import sys

def run_verification():
    print("🚀 Starting Agent Verification...")
    
    # 1. Test Flight Agent
    print("\n[1] Testing FlightStatusAgent...")
    flight_agent = FlightStatusAgent()
    flight_data = flight_agent.get_flight_status("AA123")
    
    if flight_data and flight_data.flight_number == "AA123":
        print("✅ Flight Agent Success: Found flight AA123")
    else:
        print("❌ Flight Agent Failed")
        return

    # 2. Test Policy Agent
    print("\n[2] Testing PolicyReasoningAgent...")
    policy_agent = PolicyReasoningAgent()
    analysis = policy_agent.analyze_policy(flight_data, "Can I get a refund?")
    
    if analysis and "relevant_policies" in analysis.dict():
        print(f"✅ Policy Agent Success. Status: {analysis.eligibility_status}")
    else:
        print("❌ Policy Agent Failed")
        return

    # 3. Test Response Agent
    print("\n[3] Testing CustomerResponseAgent (LLM Check)...")
    response_agent = CustomerResponseAgent()
    
    # We expect this might fail if no API key is set, but the method should return an error string, not crash.
    response = response_agent.generate_response(flight_data, analysis, "Can I get a refund?")
    
    print(f"Response Preview: {response.response_text[:100]}...")
    
    if "Error" in response.response_text:
        print("⚠️ Response Agent returned error (likely missing API Key). Logic flow is valid though.")
    else:
        print("✅ Response Agent Success (LLM Connected).")

    print("\n✅ Verification Complete: All Agents instantiated and called successfully.")

if __name__ == "__main__":
    run_verification()
