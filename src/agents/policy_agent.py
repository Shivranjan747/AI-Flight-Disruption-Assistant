import json
import os
from typing import List
from src.models.schemas import PolicyAnalysis, FlightData

class PolicyReasoningAgent:
    def __init__(self, policy_data_path: str = "data/policies.json"):
        self.policy_data_path = policy_data_path
        self.policies = self._load_policies()

    def _load_policies(self):
        if os.path.exists(self.policy_data_path):
            with open(self.policy_data_path, "r") as f:
                return json.load(f)
        return []

    def analyze_policy(self, flight_data: FlightData, user_query: str) -> PolicyAnalysis:
        # Simple RAG: Keyword matching for demo purposes
        # In production, this would use a Vector DB (FAISS/Chroma)
        
        relevant_texts = []
        is_eligible_for_refund = False
        is_eligible_for_compensation = False
        
        query_lower = user_query.lower()
        
        # Rule-based reasoning on flight data
        is_cancelled = flight_data.status == "CANCELLED"
        is_delayed = flight_data.status == "DELAYED"
        delay_reason = flight_data.delay_reason.lower() if flight_data.delay_reason else ""
        
        # Search policies
        for policy in self.policies:
            text = policy["text"].lower()
            metadata = policy["metadata"]
            
            # Contextual matching
            if is_cancelled and metadata["type"] == "cancellation":
                relevant_texts.append(policy["text"])
                if "refund" in query_lower:
                     is_eligible_for_refund = True
            
            if is_delayed and metadata["type"] == "delay":
                relevant_texts.append(policy["text"])
                # Check control logic (simulated)
                if "maintenance" in delay_reason or "crew" in delay_reason:
                     is_eligible_for_compensation = True
            
            if "extraordinary" in text and ("weather" in delay_reason or "strike" in delay_reason):
                relevant_texts.append(policy["text"])
                is_eligible_for_compensation = False

        status_msg = "Review Required"
        comp_details = "None"

        if is_eligible_for_refund:
            status_msg = "Eligible for Refund"
            comp_details = "Full refund available."
        elif is_eligible_for_compensation:
            status_msg = "Eligible for Compensation"
            comp_details = "Cash compensation may apply."
        elif is_delayed and not is_eligible_for_compensation:
             status_msg = "Not Eligible for Compensation"
             comp_details = "Delay caused by extraordinary circumstances (e.g., weather)."

        return PolicyAnalysis(
            relevant_policies=relevant_texts,
            eligibility_status=status_msg,
            compensation_details=comp_details
        )
