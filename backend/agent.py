from tools import log_interaction_tool

# Simple agent (LangGraph-style flow)
def run_agent(user_input: str):
    result = log_interaction_tool(user_input)
    return result