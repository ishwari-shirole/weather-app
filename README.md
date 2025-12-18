# Weather Chat Application

A minimal weather chat application with React frontend and FastAPI backend using LangChain agents.

## Features

- 🌤️ Ask about weather in any city
- 🤖 Powered by LangChain with ReAct agents
- 🔄 Uses OpenRouter LLM (GPT-4o-mini)
- 🌡️ Real-time weather data from OpenWeather API
- 💬 Modern React frontend with TypeScript

## Project Structure

```
weather-app/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── agent.py             # LangChain agent setup
│   ├── weather_tool.py      # Weather tool implementation
│   ├── requirements.txt     # Python dependencies
│   └── .env.example        # Environment variables template
└── frontend/
    ├── src/
    │   ├── App.tsx         # Main React component
    │   └── App.css         # Styling
    └── package.json        # Node.js dependencies
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd weather-app/backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your API keys:
   ```
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENWEATHER_API_KEY=your_openweather_api_key_here
   ```

5. Start the backend server:
   ```bash
   python main.py
   ```

   The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd weather-app/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

   The frontend will be available at `http://localhost:3000`

## Required API Keys

### OpenRouter API Key
1. Sign up at [OpenRouter](https://openrouter.ai/)
2. Get your API key from the dashboard
3. Add it to your `.env` file

### OpenWeather API Key
1. Sign up at [OpenWeather](https://openweathermap.org/api)
2. Get your free API key
3. Add it to your `.env` file

## Usage

1. Start both the backend and frontend servers
2. Open `http://localhost:3000` in your browser
3. Ask weather questions like:
   - "What's the weather in Pune?"
   - "How's the weather in London today?"
   - "Tell me about the weather in New York"

## API Endpoints

- `GET /` - Health check
- `GET /health` - Service health status
- `POST /chat` - Chat endpoint for weather queries

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **LangChain** - Framework for building LLM applications
- **OpenRouter** - Access to various LLM models
- **OpenWeather API** - Real-time weather data

### Frontend
- **React** - Modern UI framework
- **TypeScript** - Type-safe JavaScript
- **CSS3** - Modern styling with gradients and animations

## Development Notes

- The backend uses ReAct (Reasoning and Acting) agents
- Weather tool automatically detects when weather information is needed
- No manual parsing of city names or weather keywords
- The LLM decides when to use the weather tool
- Frontend includes loading states and error handling

## Troubleshooting

1. **Backend not starting**: Check if all dependencies are installed and API keys are set
2. **Frontend can't connect**: Ensure backend is running on `localhost:8000`
3. **Weather not working**: Verify OpenWeather API key is valid and has credits
4. **LLM not responding**: Check OpenRouter API key and account status
