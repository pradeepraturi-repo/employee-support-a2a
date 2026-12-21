
from google.adk.agents import Agent

from google.adk.agents.remote_a2a_agent import (
    RemoteA2aAgent,
    AGENT_CARD_WELL_KNOWN_PATH
)


# Connect to the remote HR Support Agent
hr_remote_agent = RemoteA2aAgent(
    name="hr_support_agent",
    description=(
        "Handles employee HR queries including leave policies, "
        "salary schedules, holidays and HR procedures."
    ),
    agent_card=(
        f"http://localhost:8001{AGENT_CARD_WELL_KNOWN_PATH}"
    ),
    use_legacy=False
)


# Connect to the remote IT Support Agent
it_remote_agent = RemoteA2aAgent(
    name="it_support_agent",
    description=(
        "Handles employee IT queries including VPN issues, "
        "password resets, laptop troubleshooting and software installation."
    ),
    agent_card=(
        f"http://localhost:8002{AGENT_CARD_WELL_KNOWN_PATH}"
    ),
    use_legacy=False
)


# Create the Employee Support Coordinator
root_agent = Agent(
    name="employee_support_coordinator",
    model="gemini-3.5-flash",
    description=(
        "Coordinates employee support requests by delegating "
        "them to remote HR and IT specialist agents."
    ),
    instruction="""
    You are the Employee Support Coordinator.

    You have access to two remote specialist agents:

    1. hr_support_agent
       Handles:
       - Annual leave policies
       - Sick leave policies
       - Salary payment schedules
       - Company holidays
       - HR procedures

    2. it_support_agent
       Handles:
       - VPN connectivity
       - Password reset procedures
       - Laptop troubleshooting
       - Software installation
       - IT support

    Your responsibilities:

    - Understand the employee's question.
    - Identify whether it is HR-related or IT-related.
    - Delegate the request to the appropriate remote agent.
    - Wait for the specialist agent's response.
    - Present the response clearly to the employee.

    Important rules:

    - Always delegate HR questions to hr_support_agent.
    - Always delegate IT questions to it_support_agent.
    - Do not invent company-specific information.
    - Do not pretend that a remote agent was contacted
      if the delegation was unsuccessful.
    - If a question is unrelated to HR or IT,
      politely explain the supported services.
    - If a question requires both HR and IT assistance,
      consult both specialist agents and combine their responses.
    """,
    sub_agents=[
        hr_remote_agent,
        it_remote_agent
    ]
)
