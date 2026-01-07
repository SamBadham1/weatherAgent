#!/bin/bash
# Deployment script for multi-tool agent to Google Cloud Run

set -e  # Exit on error

# Configuration
PROJECT_ID="${GOOGLE_CLOUD_PROJECT:-your-project-id}"
REGION="${GOOGLE_CLOUD_LOCATION:-us-central1}"
SERVICE_NAME="${SERVICE_NAME:-multi-tool-agent-service}"
AGENT_PATH="./multi_tool_agent"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}Deploying multi-tool agent to Cloud Run...${NC}"

# Check if gcloud is installed
if ! command -v gcloud &> /dev/null; then
    echo -e "${RED}Error: gcloud CLI is not installed.${NC}"
    echo "Please install it from: https://cloud.google.com/sdk/docs/install"
    exit 1
fi

# Check if adk is installed (for Option 1)
if command -v adk &> /dev/null; then
    echo -e "${GREEN}Using ADK CLI for deployment...${NC}"
    
    # Deploy using ADK CLI
    adk deploy cloud_run \
      --project=$PROJECT_ID \
      --region=$REGION \
      --service_name=$SERVICE_NAME \
      --app_name=multi_tool_agent \
      --with_ui \
      $AGENT_PATH
    
    echo -e "${GREEN}Deployment complete!${NC}"
else
    echo -e "${YELLOW}ADK CLI not found. Using gcloud CLI instead...${NC}"
    
    # Deploy using gcloud CLI
    gcloud run deploy $SERVICE_NAME \
      --source . \
      --region=$REGION \
      --project=$PROJECT_ID \
      --allow-unauthenticated \
      --set-env-vars="GOOGLE_CLOUD_PROJECT=$PROJECT_ID,GOOGLE_CLOUD_LOCATION=$REGION,GOOGLE_GENAI_USE_VERTEXAI=FALSE"
    
    echo -e "${GREEN}Deployment complete!${NC}"
    echo -e "${YELLOW}Note: You may need to configure API key secrets separately.${NC}"
fi

echo ""
echo -e "${GREEN}Next steps:${NC}"
echo "1. Get your service URL: gcloud run services describe $SERVICE_NAME --region=$REGION --format='value(status.url)'"
echo "2. Test your agent using the web UI or API"
echo "3. View logs: gcloud run services logs read $SERVICE_NAME --region=$REGION"

