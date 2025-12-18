from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import logging
from agent import get_weather_agent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

app = FastAPI(title="Weather Chat API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"message": "Weather Chat API is running"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    try:
        logger.info(f"Received message: {request.message}")
        
        # Get the weather agent
        agent = get_weather_agent()
        
        # Process the message
        response = agent.query(request.message)
        
        logger.info(f"Generated response: {response}")
        
        return ChatResponse(response=response)
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        error_message = "I apologize, but I'm having trouble connecting to my weather services right now. Please try again later."
        
        if "OPENROUTER_API_KEY" in str(e):
            error_message = "Server configuration error: OpenRouter API key not properly configured."
        elif "OPENWEATHER_API_KEY" in str(e):
            error_message = "Server configuration error: OpenWeather API key not properly configured."
        
        return ChatResponse(response=error_message)

@app.get("/health")
def health_check():
    """Health check endpoint for monitoring"""
    return {"status": "healthy", "service": "weather-chat-api"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
