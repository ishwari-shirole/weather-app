import os
from langchain.agents import AgentExecutor, create_react_agent
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from weather_tool import WeatherTool
import logging

logger = logging.getLogger(__name__)

class WeatherAgent:
    def __init__(self):
        self.openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
        if not self.openrouter_api_key:
            raise ValueError("OPENROUTER_API_KEY environment variable not set")
        
        # Initialize OpenRouter LLM
        self.llm = ChatOpenAI(
            model="openai/gpt-4o-mini",
            openai_api_key=self.openrouter_api_key,
            openai_api_base="https://openrouter.ai/api/v1",
            temperature=0.1
        )
        
        # Initialize tools
        self.tools = [WeatherTool()]
        
        # Create ReAct prompt
        self.prompt = PromptTemplate.from_template("""
You are a helpful weather assistant. You have access to a weather tool that can get current weather information for any city.

When users ask about weather, use the weather tool to get accurate, real-time weather data. Always use the tool when weather information is requested - don't make up weather information.

You have access to the following tool:
{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought: {agent_scratchpad}
""")
        
        # Create agent
        self.agent = create_react_agent(self.llm, self.tools, self.prompt)
        
        # Create agent executor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=3
        )
    
    def query(self, user_message: str) -> str:
        """Process user query and return response."""
        try:
            logger.info(f"Processing query: {user_message}")
            
            # Run the agent
            result = self.agent_executor.invoke({"input": user_message})
            
            # Extract the response
            response = result.get("output", "I apologize, but I couldn't process your request.")
            
            logger.info(f"Agent response: {response}")
            return response
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return f"I apologize, but an error occurred while processing your request: {str(e)}"

# Global agent instance
weather_agent = None

def get_weather_agent() -> WeatherAgent:
    """Get or create the weather agent instance."""
    global weather_agent
    if weather_agent is None:
        weather_agent = WeatherAgent()
    return weather_agent
