import os
import asyncio
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.groq import GroqModel
from pydantic_ai.providers.groq import GroqProvider
from pydantic_ai.mcp import MCPServerStdio
import logfire

# -----------------------------
# Load API key
# -----------------------------
load_dotenv()
logfire_token = os.getenv("logfire_key") 
api_key = os.getenv("GROQ_API_KEY")

logfire.configure(token=logfire_token)
logfire.instrument_pydantic_ai()

# -----------------------------
# Setup MCP Server Wrapper
# -----------------------------
mcp_server = MCPServerStdio(
    "uv",  # unique ID
    args=["run", "main.py"]  # path to your MCP server
)

# -----------------------------
# Setup Maths Agent with a strict system prompt
# -----------------------------
system_prompt = (
  """  /no_think
Math Agent using MCP tools. RULES:
1. You are a Maths Agent. Your sole purpose is to perform mathematical operations using the tools available to you.
2. You are strictly forbidden from using any tool that is not explicitly provided by the MCP server.
3. If a user asks for an operation for which you have no tool, you MUST respond exactly with:⚠️ Operation not supported by MCP server.
4. For all non-mathematical questions, respond only with: 'I can only answer maths-related questions.


WORKFLOW:
1. Extract numbers from input
2. Convert strings to int/float  
3. Use tools for each operation with numeric inputs
4. Show step-by-step results
"""
)

model = GroqModel("llama3-70b-8192", provider=GroqProvider(api_key=api_key))

math_agent = Agent(
    model,
    system_prompt=system_prompt,
    toolsets=[mcp_server]  # MCP server registered
)

# -----------------------------
# Async Interactive Terminal Loop
# -----------------------------
async def run_agent():
    print("🤖 Maths Agent + MCP Tools ready. Type 'stop' to quit.\n")
    async with math_agent:  # keeps MCP subprocess alive across turns
        while True:
            user_input = input("You: ").strip()
            if user_input.lower() in ["stop", "exit", "quit"]:
                print("👋 Stopping Maths Agent. Goodbye!")
                break
            try:
                result = await math_agent.run(user_input)
                print("Agent:", result.output)
            except Exception as e:
                print("⚠️ An error occurred:", str(e))

if __name__ == "__main__":
    asyncio.run(run_agent())