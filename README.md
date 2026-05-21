# AI Flight Disruption Assistant
<p align="center">
  <img src="1a.png" width="900">
</p>

<p align="center">
  <img src="1b.png" width="900">
</p>


> **Product Type:** Applied GenAI | Multi-Agent System | Airline Operations Support

## 📋 Overview

The **AI Flight Disruption Assistant** is a multi-agent GenAI system designed to autonomously handle high-volume, repetitive support queries related to flight delays and cancellations. By leveraging a system of specialized agents, it provides accurate, policy-aware, and empathetically drafted responses to passengers in real-time.

### 🎯 Problem Statement
Passengers affected by disruptions often face:
- Long wait times for support.
- Inconsistent answers regarding delays and compensation.
- Lack of clarity on rebooking options.

Support teams are overwhelmed by identical questions, leading to high operational costs.

### ✅ Solution
An Agent-to-Agent (A2A) architecture where specialized agents reason first and respond later. The system ensures:
- **Accuracy:** Policies are cross-referenced via RAG.
- **Speed:** Responses in < 3 seconds.
- **Empathy:** Natural language generation tailored to frustration levels.

---

## 🏗️ System Architecture

The system utilizes a **Multi-Agent** approach with a **Model Context Protocol (MCP)** to ensure deterministic outputs.

```mermaid
graph TD
    User[Passenger] -->|Query| Intent[Intent Classification]
    Intent --> StatusAgent[✈️ Flight Status Agent]
    Intent --> PolicyAgent[📜 Policy Reasoning Agent]
    
    StatusAgent -->|Real-time Data| Context[Context Aggregator]
    PolicyAgent -->|Rules & Eligibility| Context
    
    Context --> ResponseAgent[💬 Customer Response Agent]
    ResponseAgent -->|Final Answer| User
```

### Core Agents
1.  **Flight Status Agent:** Fetches real-time status, delay duration, and reasons.
2.  **Policy Reasoning Agent:** Interprets airline policies (refunds, compensation) using Vector Search (RAG).
3.  **Customer Response Agent:** Synthesizes data into a clear, empathetic natural language response.

---

## 🧬 Model Context Protocol (MCP)

To prevent hallucinations and granularly control context, the system uses structured context blocks:

| Context Type | Description |
| :--- | :--- |
| **Flight Data** | Status, delay reason, ETA |
| **Policy Data** | Rebooking availability, compensation rules |
| **User Intent** | The specific question (e.g., "Can I get a refund?") |
| **Memory** | Short-term session history |

---

## 🛠️ Tech Stack

- **Language:** Python
- **LLMs:** OpenAI / Gemini / Claude
- **Agent Framework:** LangChain
- **Vector DB:** FAISS / Chroma (for Policy RAG)
- **Backend:** FastAPI
- **Interface:** Streamlit / CLI

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- API Keys for OpenAI/Anthropic/Google

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/bishalthakur0/AI-Flight-Disruption-Assistant.git
    cd ai-flight-assistant
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Environment Setup**
    Create a `.env` file:
    ```env
    OPENAI_API_KEY=your_key_here
    VECTOR_DB_PATH=./data/vector_store
    ```

4.  **Run the Assistant**
    ```bash
    streamlit run app.py
    ```

---

## 🛡️ Privacy & Security
- **No PII Storage:** The system does not store personally identifiable information.
- **Stateless:** API design handles each query independently (with session context passed in request).

## 📊 Evaluation
Primary metrics for success:
- **Response Latency:** < 3 seconds
- **Policy Compliance:** 100% adherence to stored rules.
- **Hallucination Rate:** < 1%

---
*Created for the Applied GenAI / Multi-Agent System initiative.*
