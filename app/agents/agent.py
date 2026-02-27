from langchain.agents import create_agent
from app.llm.huggingface_llm import call_hf_model

agent = create_agent(
    tools=call_hf_model
)

responese = agent.run()
print(responese)