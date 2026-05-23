from dotenv import load_dotenv
from env_utils import doublecheck_env
from langchain.agents import create_agent

# Load environment variables from .env
load_dotenv()

# Check and print results
doublecheck_env("example.env")

agent = create_agent(
    model="google_genai:gemini-2.5-flash",
    system_prompt="you are an helpful assistant"
)

result = agent.invoke({"messages": "Tell me about baseball"})   # This is a HumanMessage under the hood
print(result["messages"][-1].content)