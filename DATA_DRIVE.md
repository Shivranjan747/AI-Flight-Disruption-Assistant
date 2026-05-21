# Data Drive: Architecture & Context Protocol (MCP)

This document outlines the data structures, flow, and storage mechanisms for the **AI Flight Disruption Assistant**.

## 🧠 Model Context Protocol (MCP)

The core validation mechanism of the system is the **Model Context Protocol (MCP)**. This ensures that every agent operates with a structured, verified set of data, preventing hallucinations.

### Context Blocks

Each response generation process is fed by the following context blocks:

#### 1. Flight Data Block
Source: **Flight Status Agent**
```json
{
  "flight_number": "AA123",
  "status": "DELAYED",
  "scheduled_departure": "2023-10-27T14:00:00Z",
  "estimated_departure": "2023-10-27T16:30:00Z",
  "delay_reason": "Technical maintenance required",
  "gate": "B12"
}
```

#### 2. Policy Reasoner Block
Source: **Policy Reasoning Agent (RAG)**
```json
{
  "policy_id": "POL-REFUND-001",
  "eligibility_status": "ELIGIBLE",
  "compensation_amount": "50 USD",
  "reasoning_trace": "Delay > 2 hours due to controllable factor (maintenance).",
  "relevant_snippets": [
    "Passengers delayed by more than 2 hours for technical reasons are entitled to meal vouchers.",
    "Delays under 3 hours do not qualify for cash compensation."
  ]
}
```

#### 3. User Intent Block
Source: **Intent Classifier**
```json
{
  "raw_query": "Can I get money back for this delay?",
  "intent_category": "COMPENSATION_INQUIRY",
  "sentiment": "FRUSTRATED"
}
```

#### 4. Conversation Memory
Source: **Session Store (Redis/In-Memory)**
```json
[
  {"role": "user", "content": "is my flight on time?"},
  {"role": "assistant", "content": "Flight AA123 is delayed by 2.5 hours."}
]
```

---

## 🗄️ Data Storage

### 1. Vector Database (Policy Store)
*   **Technology:** FAISS / Chroma
*   **Content:** Airline Conditions of Carriage, Customer Service Manuals, Regulatory Documents (e.g., EU261).
*   **Schema:**
    *   `id`: Unique Policy ID
    *   `text`: Chunk of policy text
    *   `metadata`: `{ "category": "refund", "region": "EU", "last_updated": "2023-01-01" }`

### 2. Session Storage
*   **Technology:** Redis (Production) / In-Memory (Demo)
*   **TTL:** 1 hour (auto-expiring)
*   **Data:** Short-term conversation history.
*   **Privacy:** No PII is persisted permanently.

---

## 🔄 Data & Decision Flow

1.  **Ingest:** User Query -> Intent Classifier
2.  **Fetch:**
    *   Intent -> Flight Status Agent -> **Flight Data Block**
    *   Intent -> Policy Agent -> Vector DB Search -> **Policy Reasoner Block**
3.  **Synthesize:**
    *   (Flight Data + Policy Data + Intent) -> Customer Response Agent
4.  **Output:** JSON Response containing the specific text for the user and metadata for logging.

---

## 📊 Observability & Logs

Every interaction generates a structured log entry for audit and debugging:

```json
{
  "request_id": "req-12345",
  "timestamp": "2023-10-27T10:00:00Z",
  "agents_involved": ["FlightStatus", "Policy"],
  "decision_path": {
    "flight_status_check": "success",
    "policy_lookup": "found_match"
  },
  "latency_ms": 1250
}
```
