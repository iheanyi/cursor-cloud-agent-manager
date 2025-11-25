# Cursor Cloud Agent Manager

Infrastructure and workflow system for deploying and managing Cursor Cloud agents with different AI model configurations.

## Overview

This repository provides a complete command-based system for deploying and managing Cursor Cloud agents with various AI model configurations. It includes GitHub Actions workflows, configuration templates, and deployment scripts to streamline agent lifecycle management.

## Features

- 🚀 **One-Click Deployment**: Deploy agents via GitHub Actions with customizable configurations
- 🤖 **Multiple AI Models**: Pre-configured templates for GPT-4, Claude, Gemini, and more
- 🌍 **Multi-Environment**: Support for development, staging, and production environments
- 📊 **Agent Tracking**: Automatic deployment records and status reporting
- 🔧 **Flexible Configuration**: Easy-to-customize JSON configuration files
- 🧹 **Lifecycle Management**: Built-in workflows for cleanup and maintenance

## Quick Start

### Deploy a New Agent

1. Navigate to **Actions** > **Deploy Cursor Cloud Agent**
2. Click **Run workflow**
3. Fill in the parameters:
   - **Agent Name**: Unique identifier for your agent
   - **Model Configuration**: Choose from available AI models
   - **Environment**: development, staging, or production
   - **Resources**: Memory and CPU limits (optional)
4. Click **Run workflow**

### List Active Agents

1. Navigate to **Actions** > **List Active Agents**
2. Click **Run workflow**
3. View the summary in the workflow output

### Cleanup an Agent

1. Navigate to **Actions** > **Cleanup Cursor Cloud Agent**
2. Click **Run workflow**
3. Enter the agent name and environment
4. Click **Run workflow**

## Supported AI Models

### OpenAI
- **GPT-4 Turbo**: Latest GPT-4 with 128K context window
- **GPT-4**: Standard GPT-4 with 8K context window

### Anthropic
- **Claude 3 Opus**: Most capable model with 200K context
- **Claude 3 Sonnet**: Balanced performance and speed
- **Claude 3 Haiku**: Fast and cost-effective

### Google
- **Gemini Pro**: Multimodal capabilities with 32K context

### Custom Models
Select "custom" and provide your own model name for additional AI providers.

## Configuration

### Model Configurations

Model configurations are stored in `configs/models/` and define:
- Provider-specific parameters
- Default temperature and token limits
- Capabilities and features
- Recommended resource allocations

Example (`configs/models/gpt-4-turbo.json`):
```json
{
  "model": "gpt-4-turbo",
  "provider": "openai",
  "configuration": {
    "temperature": 0.7,
    "max_tokens": 4096
  },
  "context_window": 128000,
  "recommended_memory": 2048,
  "recommended_cpu": 2
}
```

### Environment Configurations

Environment configurations are stored in `configs/environments/` and define:
- Namespace and replica settings
- Auto-scaling parameters
- Monitoring and logging levels
- Network and security settings

Example (`configs/environments/production.json`):
```json
{
  "environment": "production",
  "replicas": 3,
  "auto_scaling": true,
  "min_replicas": 2,
  "max_replicas": 10,
  "monitoring": {
    "enabled": true,
    "alerts_enabled": true
  }
}
```

## Project Structure

```
cursor-cloud-agent-manager/
├── .github/
│   └── workflows/          # GitHub Actions workflows
│       ├── deploy-agent.yml
│       ├── list-agents.yml
│       └── cleanup-agent.yml
├── configs/
│   ├── models/             # AI model configurations
│   │   ├── gpt-4-turbo.json
│   │   ├── claude-3-opus.json
│   │   └── ...
│   └── environments/       # Environment configurations
│       ├── development.json
│       ├── staging.json
│       └── production.json
├── scripts/
│   ├── generate_manifest.py  # Manifest generator
│   ├── status_report.py      # Status reporting
│   └── deploy.sh             # Deployment script
├── deployments/            # Deployment records (auto-generated)
└── README.md
```

## Workflows

### Deploy Agent Workflow

**Trigger**: Manual (workflow_dispatch)  
**Purpose**: Deploy a new Cursor Cloud agent

**Steps**:
1. Load model and environment configurations
2. Generate deployment manifest
3. Execute deployment
4. Create deployment record

### List Agents Workflow

**Trigger**: Manual or Scheduled (every 6 hours)  
**Purpose**: List and report on active agents

**Steps**:
1. Scan deployment records
2. Generate status report
3. Group by environment and model

### Cleanup Agent Workflow

**Trigger**: Manual (workflow_dispatch)  
**Purpose**: Remove and archive an agent

**Steps**:
1. Execute cleanup commands
2. Archive deployment records
3. Remove active deployment

## Customization

### Adding a New AI Model

1. Create a new JSON file in `configs/models/`
2. Define the model configuration
3. The model will automatically appear in the deployment workflow

### Adding Custom Deployment Logic

Edit `scripts/deploy.sh` to add your specific deployment commands:
- Kubernetes deployments
- Cloud function deployments
- API configuration
- Monitoring setup

### Extending Workflows

Modify `.github/workflows/*.yml` files to:
- Add new workflow steps
- Integrate with external services
- Add notifications
- Implement approval gates

## Security Considerations

- **API Keys**: Store sensitive credentials in GitHub Secrets
- **Access Control**: Use repository branch protection rules
- **Environment Isolation**: Separate configurations per environment
- **Audit Trail**: All deployments are tracked in the deployments/ directory

## Next Steps

1. **Configure Secrets**: Add required API keys to GitHub repository secrets
2. **Customize Deployment**: Update `scripts/deploy.sh` with your infrastructure
3. **Test in Development**: Deploy a test agent to the development environment
4. **Set Up Monitoring**: Configure monitoring endpoints and alerts
5. **Document Processes**: Add team-specific deployment procedures

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - feel free to use and modify as needed.

## Support

For issues or questions:
- Open a GitHub issue
- Check existing documentation
- Review workflow logs for debugging
