# Multi-Tool Agent with Gemini 2.5 Pro

This project contains a multi-tool agent built with Google's Agent Development Kit (ADK) that uses Gemini 2.5 Pro and includes:

1. **Mock Weather Lookup Tool** - Retrieves weather information for various cities (New York, London, Tokyo, Sydney)
2. **Custom Calculator Tool** - Performs mathematical calculations on expressions

## Project Structure

```
ADKTest/
├── multi_tool_agent/
│   ├── __init__.py
│   ├── agent.py          # Main agent definition with tools
│   └── .env              # Environment variables for API keys
├── main.py               # FastAPI entry point for Cloud Run deployment
├── Dockerfile            # Container image definition
├── requirements.txt      # Python dependencies
├── deploy.sh             # Deployment script (optional)
├── DEPLOY.md             # Detailed deployment guide
└── README.md
```

## Prerequisites

- Python 3.10 or later
- pip (Python package manager)
- Google AI Studio API key (get one from https://aistudio.google.com/apikey)

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install google-adk
```

### 2. Configure API Key

Edit the `multi_tool_agent/.env` file and replace `YOUR_API_KEY_HERE` with your actual Google AI Studio API key:

```
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_actual_api_key_here
```

### 3. Run the Agent

From the parent directory (ADKTest), run:

```bash
adk run multi_tool_agent
```

This will start an interactive command-line interface where you can chat with the agent.

## Example Usage

Once the agent is running, try these example prompts:

**Weather queries:**
- "What's the weather in New York?"
- "Tell me about the weather in London"
- "How's the weather in Tokyo?"

**Calculator queries:**
- "Calculate 25 * 4"
- "What is 100 divided by 5?"
- "Compute 2 to the power of 8"
- "What's 15 + 27 - 10?"

**Combined queries:**
- "What's the weather in Sydney and also calculate 50 * 2"

## Tools Description

### get_weather(city: str)
Retrieves mock weather data for supported cities. Currently supports:
- New York
- London
- Tokyo
- Sydney

### calculate(expression: str)
Evaluates mathematical expressions including:
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Exponentiation (**)

## Alternative: Using ADK Web UI

You can also run the agent with a web interface:

```bash
adk web
```

Then open your browser to `http://localhost:8000` and select "multi_tool_agent" from the dropdown menu.

## Deploying to Google Cloud Platform

Yes! You can deploy this agent to your own GCP instance. We've included everything you need:

### Quick Deploy to Cloud Run

**Option 1: Using ADK CLI (Recommended)**
```bash
export GOOGLE_CLOUD_PROJECT="your-project-id"
export GOOGLE_CLOUD_LOCATION="us-central1"
adk deploy cloud_run \
  --project=$GOOGLE_CLOUD_PROJECT \
  --region=$GOOGLE_CLOUD_LOCATION \
  --service_name=multi-tool-agent-service \
  --app_name=multi_tool_agent \
  --with_ui \
  ./multi_tool_agent
```

**Option 2: Using gcloud CLI**
```bash
gcloud run deploy multi-tool-agent-service \
  --source . \
  --region=us-central1 \
  --project=your-project-id \
  --allow-unauthenticated
```

### Deployment Options

1. **Cloud Run** (Recommended) - Serverless, auto-scaling, pay-per-use
2. **Vertex AI Agent Engine** - Fully managed agent infrastructure
3. **GKE** - More control for complex deployments

See [DEPLOY.md](DEPLOY.md) for detailed deployment instructions, including:
- Step-by-step setup
- Authentication configuration
- API key management with Secret Manager
- Testing your deployed agent
- Monitoring and troubleshooting

## Notes

- The weather tool uses mock data for demonstration purposes
- The calculator tool safely evaluates expressions but only allows basic arithmetic operations
- Make sure you're running commands from the parent directory (ADKTest), not from inside the multi_tool_agent folder
- For production deployments, use Google Cloud Secret Manager for API keys instead of `.env` files

