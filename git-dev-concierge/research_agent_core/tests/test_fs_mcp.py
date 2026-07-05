from app.agent import root_agent
# In the ADK, I can probably call the agent directly, 
# but this is tricky without knowing the exact invocation API.
# Given I've added the tools to the agent definition, 
# the agent's LLM *should* now see these tools.
print("Tools added to agent:")
for tool in root_agent.tools:
    print(tool)
