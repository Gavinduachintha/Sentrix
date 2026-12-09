# Sentrix

<div align="center">

### AI-assisted Linux monitoring. Delivered through Telegram.

**Understand your system. Before it fails.**

<br/>

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white)](https://www.docker.com/)
[![AWS Bedrock](https://img.shields.io/badge/AI-Amazon_Bedrock-232F3E?style=flat-square&logo=amazonaws&logoColor=white)](https://aws.amazon.com/bedrock/)
[![Telegram](https://img.shields.io/badge/Interface-Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://telegram.org/)
[![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)](LICENSE)

</div>

---

## Overview

**Sentrix** is an AI-assisted Linux VPS monitoring project that combines system metrics with large language models to provide human-readable system insights through Telegram.

It collects resource information using Python, sends monitoring data to an Amazon Bedrock model for analysis, and delivers the generated response through a Telegram bot.

The goal is to make server monitoring more accessible by adding a conversational interface on top of traditional system metrics.

### Core components

| Component | Technology | Purpose |
|---|---|---|
| Runtime | Python 3.12+ | Application logic |
| AI inference | Amazon Bedrock | Metrics interpretation |
| Messaging | Telegram Bot API | Notifications and interaction |
| Monitoring | psutil | System resource collection |
| AWS integration | Boto3 | Bedrock communication |
| Deployment | Docker | Application packaging |

---

## Architecture

```text
                  ┌──────────────────────┐
                  │     Telegram Bot     │
                  │  User / Notifications│
                  └──────────┬───────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │    Sentrix Agent     │
                  │     Python Core      │
                  └──────────┬───────────┘
                             │
                   ┌─────────┴─────────┐
                   │                   │
                   ▼                   ▼
          ┌────────────────┐  ┌────────────────┐
          │   Monitoring   │  │  Amazon        │
          │   psutil       │  │  Bedrock       │
          │                │  │  LLM           │
          └────────────────┘  └────────────────┘
                   │                   │
                   └─────────┬─────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Telegram Response  │
                  │  Metrics / Analysis │
                  └──────────────────────┘
```

*The diagram represents the intended application architecture. Some interactions are still under development.*

---

## Current capabilities

| Feature | Status |
|---|---|
| CPU utilization collection | Implemented |
| RAM utilization collection | Implemented |
| Disk utilization collection | Implemented |
| Process information helper | Implemented |
| Telegram message delivery | Tested |
| Telegram update retrieval | Tested |
| Amazon Bedrock integration | Implemented; AWS authentication being configured |
| Docker image | Implemented |
| Continuous Telegram polling | In development |
| Conversational context | Planned |
| Native LLM tool calling | Planned |
| Host-level monitoring from Docker | In development |

---

## Project structure

```text
Sentrix/
│
├── agent/
│   ├── __init__.py
│   └── bedrock.py              # Bedrock client and inference
│
├── monitoring/
│   ├── cpu.py                  # CPU utilization
│   ├── disk.py                 # Disk utilization
│   ├── processes.py            # Process information
│   └── ram.py                  # Memory utilization
│
├── notifications/
│   ├── __init__.py
│   └── telegram.py             # Telegram Bot API
│
├── main.py                     # Application entry point
│
├── Dockerfile                  # Container configuration
├── .dockerignore               # Docker build exclusions
├── .gitignore
├── .env                        # Local configuration
└── requirements.txt            # Python dependencies (if used)
```

---

## How it works

### 01 — Collect

Sentrix gathers basic system metrics using `psutil`.

- CPU utilization
- Memory utilization
- Disk utilization
- Process information helper

### 02 — Analyze

Collected metrics are formatted into a prompt and submitted to an Amazon Bedrock model through Boto3.

The model generates a human-readable interpretation of the supplied information.

### 03 — Notify

The generated response is delivered to a configured Telegram chat using the Telegram Bot API.

### 04 — Interact

The Telegram integration can retrieve incoming bot updates. Correct message extraction, continuous polling, and conversational processing are still being developed.

---

## Requirements

- Python 3.12 or newer
- Docker (optional)
- AWS account with Amazon Bedrock access
- An enabled Bedrock model in the selected AWS region
- Telegram account
- Telegram bot token from [@BotFather](https://t.me/BotFather)

---

## Configuration

Sentrix reads configuration from environment variables.

Create a `.env` file in the project root:

```dotenv
# Telegram
TELEGRAM_BOT_TOKEN=your_telegram_bot_token

# Amazon Bedrock
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=your_bedrock_model_id
```

### Environment variables

| Variable | Description |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Telegram bot authentication token |
| `AWS_REGION` | AWS region for Bedrock inference |
| `BEDROCK_MODEL_ID` | Selected Bedrock model identifier |

AWS credentials are obtained through the standard Boto3 credential provider chain.

**Recommended authentication:**
- EC2 deployment: IAM instance role.
- Local development: AWS CLI profile.
- Other deployments: an appropriate AWS identity or secrets-management solution.

Avoid storing long-lived AWS access keys in `.env`.

---

## Getting started

### Local development

Clone the repository:

```bash
git clone https://github.com/Gavinduachintha/Sentrix.git

cd Sentrix
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install boto3 python-dotenv psutil requests
```

Configure your `.env` file and AWS credentials.

Run:

```bash
python main.py
```

---

## Docker deployment

Sentrix includes a Dockerfile for containerized execution.

### Build

```bash
docker build -t sentrix .
```

### Run

```bash
docker run -d \
  --name sentrix \
  --restart unless-stopped \
  --env-file .env \
  sentrix
```

### Inspect logs

```bash
docker logs -f sentrix
```

### Stop

```bash
docker stop sentrix
```

### Recreate after code changes

```bash
docker build -t sentrix .
docker rm -f sentrix
docker run -d \
  --name sentrix \
  --restart unless-stopped \
  --env-file .env \
  sentrix
```

### Container security

The Docker image:

- Uses `python:3.12-slim`.
- Runs the application as a non-root user.
- Excludes local secrets from the image.
- Receives configuration at runtime.

**Host monitoring consideration:** Containers have isolated views of system resources. Access to host-level metrics requires additional configuration. Do not assume container-level `psutil` readings represent the entire VPS.

---

## AWS Bedrock permissions

The AWS identity used by Sentrix must have permission to invoke the selected Bedrock model.

For EC2 deployments, attach an IAM instance role with the required Bedrock permissions.

Example minimal starting policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel"
      ],
      "Resource": "*"
    }
  ]
}
```

For a production deployment, restrict the resource to the required model or inference profile.

If the application runs inside Docker on EC2, ensure the container can access the instance metadata service securely when using the instance role.

---

## Security considerations

- Never commit `.env` files or AWS credentials.
- Treat Telegram bot tokens as passwords.
- Revoke exposed Telegram tokens through BotFather.
- Prefer IAM roles over long-lived AWS access keys.
- Restrict bot access to authorized Telegram users.
- Avoid sending secrets or sensitive environment information to an LLM.
- Keep monitoring operations read-only unless explicitly authorized.
- Avoid unrestricted shell execution from LLM-generated instructions.

---

## Known limitations

Sentrix is currently an early-stage project.

- The application currently follows a single-run execution flow.
- Telegram update retrieval works, but the complete message-processing workflow is not yet reliable.
- Outgoing notifications currently use a configured recipient in the Telegram helper.
- There is no persistent conversation history.
- Monitoring data is not yet available to the LLM through native tool calling.
- The process-information helper is not fully integrated into the metrics workflow.
- Container-level resource readings may differ from host-level metrics.
- Request retry policies, robust error handling, and production-grade observability remain future improvements.

---

## Troubleshooting

### Bedrock: Unable to locate credentials

Check the AWS credential chain.

For EC2, verify that an IAM role is attached to the instance and that the application can access its temporary credentials.

### Bedrock: Access denied

Check:
- IAM permissions.
- Model availability.
- AWS region.
- Model or inference profile identifier.

### Telegram: 401 Unauthorized

The bot token is invalid, revoked, or incorrectly configured. Generate a replacement using BotFather.

### Telegram: 403 Forbidden

Check whether the destination is valid and whether the user has started the bot. Bots cannot send private messages to other bots.

### Docker: Container name already in use

Inspect existing containers:

```bash
docker ps -a
```

Remove the old container if you intend to recreate it:

```bash
docker rm -f sentrix
```

### Docker: Configuration not found

Make sure `.env` exists in the current working directory and is supplied using:

```bash
docker run --env-file .env sentrix
```

---

## Development direction

Potential future improvements:

- Continuous monitoring and Telegram long polling.
- Conversational memory with SQLite.
- Native Amazon Bedrock tool calling.
- AI-assisted CPU, memory, disk, and process diagnostics.
- Docker and service monitoring.
- Threshold-based anomaly detection.
- Structured logging and alert management.
- Secure, controlled system operations.

---

<div align="center">

### SENTRIX

**Small signals. Clearer operations.**

Built with Python · Amazon Bedrock · Telegram

[GitHub](https://github.com/Gavinduachintha/Sentrix)

</div>