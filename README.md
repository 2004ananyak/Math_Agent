Maths Agent with MCP Tools: This project is a math-focused AI agent that uses Groq's llama3-70b model to perform calculations by calling an external toolset.

Dependencies: Ensure you have the required libraries (pydantic-ai, groq, fastmcp, python-dotenv, logfire).

API Keys: Obtain your Groq API Key and an Logfire key.

Configuration: Create a .env file in the project directory and add your keys:
GROQ_API_KEY="your_groq_api_key"
logfire_key="your_logfire_key"

Run: Execute the agent from your terminal: python agent.py.

