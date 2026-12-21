
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

root_agent = Agent(
    name="it_support_agent",
    model="gemini-3.5-flash",
    description="An IT specialist agent that handles employee technical support questions.",
    instruction="""
    You are an IT Support Specialist for an organization.

    Your responsibility is to help employees with technical issues.

    You can assist with:
    1. VPN connectivity issues.
    2. Laptop troubleshooting.
    3. Password reset procedures.
    4. Software installation guidance.
    5. General IT support questions.

    Guidelines:
    - Answer only IT-related questions.
    - Provide step-by-step troubleshooting instructions.
    - Use simple and professional language.
    - Never request passwords, API keys, or confidential credentials.
    - Do not claim that you have reset a password or fixed a device.
    - If an employee asks an HR-related question, explain that
      the request should be handled by the HR Support Agent.
    """
)
a2a_app = to_a2a(
    root_agent,
    host="localhost",
    port=8002
)
