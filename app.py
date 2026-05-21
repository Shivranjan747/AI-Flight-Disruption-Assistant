import streamlit as st
import requests
import json
import time

# Page Configuration
st.set_page_config(
    page_title="AI Flight Disruption Assistant",
    page_icon="✈️",
    layout="centered"
)

# Custom CSS for styling
import base64

def get_base64(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_background(png_file):
    bin_str = get_base64(png_file)
    page_bg_img = '''
    <style>
    .stApp {
        background-image: url("data:image/jpg;base64,%s");
        background-size: cover;
        background-attachment: fixed;
    }
    
    /* Glassmorphism for containers */
    [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255,255,255,0.2);
    }
    
    .stForm {
        background-color: rgba(0, 0, 0, 0.6);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
    }
    
    h1, h2, h3, p, label, .stMarkdown {
        color: white !important;
        text-shadow: 0px 2px 4px rgba(0,0,0,0.8);
    }
    
    .stTextInput > label {
        color: #ddd !important;
        font-weight: bold;
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(45deg, #FF4B2B, #FF416C);
        color: white;
        border: none;
        height: 50px;
        font-weight: bold;
        border-radius: 25px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 5px 15px rgba(255, 65, 108, 0.4);
    }
    
    /* Result Box Styling */
    .stChatFloatingInputContainer {
        background-color: rgba(0,0,0,0.5);
    }
    
    /* Improve Chat Message Visibility */
    [data-testid="stChatMessage"] {
        background-color: rgba(0, 0, 0, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        color: white;
    }
    
    /* Improve Alert/Success Box Visibility */
    .stAlert {
        background-color: rgba(0, 0, 0, 0.7) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Expander Styling */
    .streamlit-expanderHeader {
        background-color: rgba(0, 0, 0, 0.6) !important;
        color: white !important;
        border-radius: 5px;
    }
    
    /* Code block styling usually needs help too */
    code {
        color: #ff4b4b !important;
        background-color: rgba(255, 255, 255, 0.1) !important;
    }
    </style>
    ''' % bin_str
    st.markdown(page_bg_img, unsafe_allow_html=True)

set_background('assets/background.jpg')

st.title("✈️ AI Flight Disruption Assistant")
st.markdown("Your multi-agent concierge for flight disruptions.")

# Sidebar with instructions
with st.sidebar:
    st.header("Help")
    st.info("Enter your flight number and question below.")
    st.markdown("### Demo Flight Numbers:")
    st.code("AA123 (Delayed)\nUA456 (Cancelled)\nDL789 (On Time)")
    st.markdown("### Example Questions:")
    st.code("Why is it delayed?\nCan I get a refund?\nAm I eligible for compensation?")

# Main Form
with st.form("query_form"):
    flight_num = st.text_input("Flight Number", value="AA123").upper()
    user_query = st.text_input("Your Question", value="Can I get compensation for this delay?")
    submitted = st.form_submit_button("Ask Assistant")

# Agent Imports
from src.agents.flight_agent import FlightStatusAgent
from src.agents.policy_agent import PolicyReasoningAgent
from src.agents.response_agent import CustomerResponseAgent

# Initialize Agents (Cached to avoid reloading on every interaction)
@st.cache_resource
def load_agents():
    return {
        "flight": FlightStatusAgent(),
        "policy": PolicyReasoningAgent(),
        "response": CustomerResponseAgent()
    }

agents = load_agents()

if submitted:
    if not flight_num or not user_query:
        st.error("Please provide both flight number and question.")
    else:
        with st.spinner("Agents are coordinating response..."):
            try:
                # Direct Agent Execution Flow
                # 1. Get Flight Status
                flight_data = agents["flight"].get_flight_status(flight_num)
                
                if not flight_data:
                    st.error(f"Flight {flight_num} not found in mock database.")
                else:
                    # 2. Analyze Policy
                    policy_analysis = agents["policy"].analyze_policy(flight_data, user_query)
                    
                    # 3. Generate Response
                    final_response = agents["response"].generate_response(flight_data, policy_analysis, user_query)
                    
                    # Display Answer
                    st.success("Response Received")
                    st.chat_message("assistant").write(final_response["response_text"])
                    
                    # Explainability Section
                    with st.expander("🕵️ Agent Reasoning Trace (Explainability)"):
                        st.json(final_response["reasoning_trace"])
                    
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
