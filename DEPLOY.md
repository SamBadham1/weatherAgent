# Deploying to Google Cloud Platform (GCP)

This guide shows you how to deploy your multi-tool agent to Google Cloud Run, a fully managed serverless platform.

## Prerequisites

1. **Google Cloud Project**: You need a GCP project with billing enabled
2. **gcloud CLI**: Install the [Google Cloud SDK](https://cloud.google.com/sdk/docs/install)
3. **Authentication**: Authenticate with Google Cloud:
   ```bash
   gcloud auth login
   gcloud config set project YOUR_PROJECT_ID
   ```

## Option 1: Using ADK CLI (Recommended)

The easiest way to deploy is using the `adk deploy cloud_run` command:

### 1. Set Environment Variables

```bash
export GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
export GOOGLE_CLOUD_LOCATION="us-central1"  # or your preferred region
export AGENT_PATH="./multi_tool_agent"
export SERVICE_NAME="multi-tool-agent-service"
```

### 2. Authenticate with Google Cloud

```bash
gcloud auth application-default login
```

### 3. Deploy the Agent

```bash
adk deploy cloud_run \
  --project=$GOOGLE_CLOUD_PROJECT \
  --region=$GOOGLE_CLOUD_LOCATION \
  --service_name=$SERVICE_NAME \
  --app_name=multi_tool_agent \
  --with_ui \
  $AGENT_PATH
```

The `--with_ui` flag includes the ADK web interface so you can interact with your agent through a browser.

### 4. Configure Environment Variables

If you're using an API key (instead of Vertex AI), you'll need to set it as a secret:

```bash
# Create the secret
echo "YOUR_API_KEY" | gcloud secrets create GOOGLE_API_KEY \
  --project=$GOOGLE_CLOUD_PROJECT \
  --data-file=-

# Grant access to the Cloud Run service account
gcloud secrets add-iam-policy-binding GOOGLE_API_KEY \
  --member="serviceAccount:YOUR_PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
  --role="roles/secretmanager.secretAccessor" \
  --project=$GOOGLE_CLOUD_PROJECT
```

Then update your Cloud Run service to use the secret:

```bash
gcloud run services update $SERVICE_NAME \
  --region=$GOOGLE_CLOUD_LOCATION \
  --update-env-vars="GOOGLE_GENAI_USE_VERTEXAI=FALSE" \
  --update-secrets="GOOGLE_API_KEY=GOOGLE_API_KEY:latest" \
  --project=$GOOGLE_CLOUD_PROJECT
```

## Option 2: Using gcloud CLI with Dockerfile

This method gives you more control over the deployment.

### 1. Set Environment Variables

```bash
export GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
export GOOGLE_CLOUD_LOCATION="us-central1"
export SERVICE_NAME="multi-tool-agent-service"
```

### 2. Deploy to Cloud Run

```bash
gcloud run deploy $SERVICE_NAME \
  --source . \
  --region=$GOOGLE_CLOUD_LOCATION \
  --project=$GOOGLE_CLOUD_PROJECT \
  --allow-unauthenticated \
  --set-env-vars="GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT,GOOGLE_CLOUD_LOCATION=$GOOGLE_CLOUD_LOCATION,GOOGLE_GENAI_USE_VERTEXAI=FALSE" \
  --set-secrets="GOOGLE_API_KEY=GOOGLE_API_KEY:latest"
```

**Note**: Replace `GOOGLE_API_KEY` with your actual secret name if different, or remove `--set-secrets` if using Vertex AI authentication.

### 3. Using Vertex AI (Alternative)

If you prefer to use Vertex AI instead of API keys:

```bash
# Authenticate with Application Default Credentials
gcloud auth application-default login

# Deploy with Vertex AI configuration
gcloud run deploy $SERVICE_NAME \
  --source . \
  --region=$GOOGLE_CLOUD_LOCATION \
  --project=$GOOGLE_CLOUD_PROJECT \
  --allow-unauthenticated \
  --set-env-vars="GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT,GOOGLE_CLOUD_LOCATION=$GOOGLE_CLOUD_LOCATION,GOOGLE_GENAI_USE_VERTEXAI=TRUE"
```

## Testing Your Deployed Agent

After deployment, Cloud Run will provide you with a URL like:

```
https://multi-tool-agent-service-abc123xyz.a.run.app
```

### Using the Web UI

If you deployed with `--with_ui` or `SERVE_WEB_INTERFACE=True`:

1. Open the Cloud Run service URL in your browser
2. Select "multi_tool_agent" from the dropdown
3. Start chatting with your agent!

### Using the API

You can test the API using curl:

```bash
export APP_URL="https://your-service-url.a.run.app"
export TOKEN=$(gcloud auth print-identity-token)

# List available apps
curl -X GET -H "Authorization: Bearer $TOKEN" $APP_URL/list-apps

# Create a session
curl -X POST -H "Authorization: Bearer $TOKEN" \
  $APP_URL/apps/multi_tool_agent/users/user_123/sessions/session_abc \
  -H "Content-Type: application/json" \
  -d '{}'

# Run the agent
curl -X POST -H "Authorization: Bearer $TOKEN" \
  $APP_URL/run_sse \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "multi_tool_agent",
    "user_id": "user_123",
    "session_id": "session_abc",
    "new_message": {
      "role": "user",
      "parts": [{"text": "What is the weather in New York?"}]
    },
    "streaming": false
  }'
```

## Monitoring and Logs

View logs in the Cloud Console:

```bash
gcloud run services logs read $SERVICE_NAME \
  --region=$GOOGLE_CLOUD_LOCATION \
  --project=$GOOGLE_CLOUD_PROJECT
```

Or view them in the [Cloud Console](https://console.cloud.google.com/run).

## Cost Considerations

- Cloud Run charges based on:
  - Number of requests
  - CPU and memory allocation
  - Execution time
- Vertex AI Agent Engine has its own pricing (see [pricing page](https://cloud.google.com/vertex-ai/pricing#vertex-ai-agent-engine))
- Consider setting up [budget alerts](https://cloud.google.com/billing/docs/how-to/budget-alerts) to monitor costs

## Security Best Practices

1. **Remove `--allow-unauthenticated`** for production deployments
2. **Use Secret Manager** for API keys instead of environment variables
3. **Restrict CORS** origins in `main.py` to your specific domains
4. **Use IAM** to control who can invoke your service
5. **Enable Cloud Armor** for DDoS protection if needed

## Troubleshooting

### Common Issues

1. **Authentication Errors**: Make sure you've run `gcloud auth application-default login`
2. **API Key Not Found**: Verify the secret exists and the service account has access
3. **Port Issues**: Cloud Run sets the PORT environment variable automatically
4. **Import Errors**: Ensure all dependencies are in `requirements.txt`

### View Logs

```bash
gcloud run services logs read $SERVICE_NAME \
  --region=$GOOGLE_CLOUD_LOCATION \
  --limit=50
```

## Next Steps

- Set up [Cloud Monitoring](https://cloud.google.com/monitoring) for alerts
- Configure [Cloud Logging](https://cloud.google.com/logging) for better observability
- Consider deploying to [Vertex AI Agent Engine](https://google.github.io/adk-docs/deploy/agent-engine/index.md) for fully managed agent infrastructure
- Set up CI/CD with [Cloud Build](https://cloud.google.com/build) for automated deployments
