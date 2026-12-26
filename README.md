# Enterprise Multi-Agent Customer Support System
<img width="1141" height="775" alt="image" src="https://github.com/user-attachments/assets/10233bdc-6b04-4c78-b5e7-936fbb0167e8" />

An enterprise-oriented AI customer support platform built with **FastAPI, LangGraph, Amazon Bedrock, NeMo Guardrails, Amazon RDS PostgreSQL, Amazon S3 and Pinecone**.

The system uses a supervisor-based multi-agent architecture to understand customer requests, retrieve relevant company knowledge, access order information, evaluate refund requests and maintain conversational context. Human approval is incorporated for sensitive operations.

The target deployment architecture uses **Amazon ECS Fargate**, with managed AWS services for persistence, knowledge storage, security and observability.

---

## Table of Contents

1. [Project Overview](#-project-overview)
2. [Key Features](#-key-features)
3. [System Architecture](#-system-architecture)
4. [End-to-End Workflow](#-end-to-end-workflow)
5. [Multi-Agent Architecture](#-multi-agent-architecture)
6. [Technology Stack](#-technology-stack)
7. [Knowledge Base and RAG Pipeline](#-knowledge-base-and-rag-pipeline)
8. [Database and Memory Architecture](#-database-and-memory-architecture)
9. [Safety and Human-in-the-Loop](#-safety-and-human-in-the-loop)
10. [Observability](#-observability)
11. [Project Structure](#-project-structure)
12. [Local Development Setup](#-local-development-setup)
13. [Environment Configuration](#-environment-configuration)
14. [Running the Application](#-running-the-application)
15. [API Reference](#-api-reference)
16. [AWS Deployment Architecture](#-aws-deployment-architecture)
17. [CI/CD Pipeline](#-cicd-pipeline)
18. [Security Best Practices](#-security-best-practices)
19. [Testing](#-testing)
20. [Future Improvements](#-future-improvements)

---

## 🚀 Project Overview

Traditional customer support systems often depend on human agents to process repetitive requests, retrieve company policies, check order information and evaluate refund eligibility.

This project demonstrates how multiple specialized AI agents can collaborate to automate these workflows while retaining human oversight for sensitive decisions.

Rather than relying on one general-purpose LLM, the application uses **LangGraph as the orchestration layer**. A Supervisor Agent determines which specialized agent should handle a customer request.

### Example customer requests

- Where is my order?
- Can I get a refund?
- What is your return policy?
- I want to cancel my order.
- What is the refund policy for delayed deliveries?

### Solution

The system combines:

- Multi-agent orchestration using LangGraph.
- LLM-powered reasoning using Amazon Bedrock.
- Policy retrieval using Retrieval-Augmented Generation (RAG).
- Persistent application state using PostgreSQL.
- Vector-based semantic retrieval using Pinecone.
- Knowledge document storage using Amazon S3.
- Input safety validation using NeMo Guardrails.
- Human approval for sensitive operations.
- Application monitoring using GlassFlow Rius and Amazon CloudWatch.

---

## ✨ Key Features

### Multi-Agent AI Architecture
- Supervisor-based agent coordination.
- Specialized agents for orders, policies, refunds and memory.
- Shared workflow state managed by LangGraph.

### Enterprise Knowledge Retrieval
- Company policies and FAQs stored in Amazon S3.
- Document embeddings generated using Amazon Titan.
- Semantic search using Pinecone.
- Context-grounded responses using Amazon Bedrock.

### Persistent Conversation Management
- Amazon RDS PostgreSQL for structured application data.
- Durable LangGraph checkpoint persistence.
- Customer conversation context and memory management.

### Responsible AI and Safety
- NeMo Guardrails for input validation.
- Human-in-the-loop approval for sensitive operations.
- Separation of customer-provided input and trusted application data.

### Production-Oriented Deployment
- Docker containerization.
- Amazon ECS with Fargate.
- Application Load Balancer.
- GitHub Actions CI/CD.
- GitHub Actions OIDC federation for AWS authentication.
- AWS Secrets Manager and CloudWatch.

---

## 🏗️ System Architecture

The target architecture combines a multi-agent application with managed AWS infrastructure.

### Architecture Diagram

The following diagram represents the intended production architecture.

```mermaid
flowchart TB
    C[Customer] --> UI[Frontend Chat UI]
    UI --> API[FastAPI Backend]
    API --> NG[NeMo Guardrails]
    NG --> LG[LangGraph Supervisor]

    subgraph Agents[Multi-Agent Workflow]
        LG --> OA[Order Agent]
        LG --> PA[Policy Agent]
        LG --> RA[Refund Agent]
        LG --> MA[Memory Agent]
    end

    OA --> RDS[(Amazon RDS PostgreSQL)]
    RA --> RDS
    MA --> RDS

    PA --> PC[Pinecone Vector Database]
    MA --> PC

    S3[(Amazon S3 Knowledge Documents)] --> ING[Document Ingestion Pipeline]
    ING --> EMB[Amazon Titan Embeddings]
    EMB --> PC

    PC --> PA
    PC --> MA

    LG --> BR[Amazon Bedrock - Nova Lite]
    BR --> LG

    RA --> HITL[Human Approval]
    HITL --> LG

    API --> OBS[GlassFlow Rius]
    API --> CW[Amazon CloudWatch]

    SM[AWS Secrets Manager] --> API
    ECS[Amazon ECS Fargate] --> API
```

### AWS Infrastructure Components

| Component | Responsibility |
|---|---|
| Amazon ECS Fargate | Runs the containerized FastAPI application |
| Application Load Balancer | Routes incoming application traffic |
| Amazon RDS PostgreSQL | Stores structured data and workflow checkpoints |
| Amazon S3 | Stores company knowledge documents |
| Pinecone | Stores embeddings and supports semantic search |
| Amazon Bedrock | Provides LLM and embedding models |
| AWS Secrets Manager | Stores application credentials |
| Amazon CloudWatch | Collects logs, metrics and alarms |
| GitHub Actions | Automates build and deployment |

---

## 🔄 End-to-End Workflow

Example: A customer requests a refund for order `ORD-1002`.

1. Customer submits a question through the chat interface.
2. FastAPI receives the request.
3. NeMo Guardrails validates the input.
4. LangGraph Supervisor analyzes the request.
5. Order Agent retrieves order information from PostgreSQL.
6. Policy Agent retrieves applicable refund rules using S3-backed knowledge and Pinecone.
7. Refund Agent evaluates refund eligibility.
8. Human approval is requested if the operation requires authorization.
9. Amazon Bedrock generates the final customer-facing response.
10. Conversation state is persisted for future interactions.

---

## 🤖 Multi-Agent Architecture

### 1. Supervisor Agent

The Supervisor acts as the central coordinator.

Responsibilities:
- Understand the customer request.
- Determine the appropriate agent or agents.
- Coordinate agent execution.
- Manage shared workflow state.
- Consolidate agent results.

### 2. Order Agent

Responsibilities:
- Retrieve customer order details.
- Check order status.
- Retrieve delivery information.
- Access structured order data from Amazon RDS PostgreSQL.

### 3. Policy Agent

Responsibilities:
- Retrieve company policies.
- Search FAQs and product documentation.
- Perform semantic retrieval using Pinecone.
- Generate context-grounded answers.

### 4. Refund Agent

Responsibilities:
- Evaluate refund eligibility.
- Check order and refund conditions.
- Apply business rules.
- Request human approval for sensitive operations.

### 5. Memory Agent

Responsibilities:
- Retrieve relevant customer context.
- Store and retrieve conversational preferences.
- Maintain continuity across conversations.
- Use persistent application state and vector-based customer memory where appropriate.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| LLM Provider | Amazon Bedrock |
| Chat Model | Amazon Nova Lite |
| Embedding Model | Amazon Titan Text Embeddings |
| Safety | NVIDIA NeMo Guardrails |
| Relational Database | Amazon RDS PostgreSQL |
| Object Storage | Amazon S3 |
| Vector Database | Pinecone |
| Observability | GlassFlow Rius |
| Cloud Monitoring | Amazon CloudWatch |
| Containerization | Docker |
| Container Hosting | Amazon ECS Fargate |
| Load Balancing | Application Load Balancer |
| CI/CD | GitHub Actions |
| AWS Authentication | IAM Roles and OIDC |
| Secrets Management | AWS Secrets Manager |

---

## 📚 Knowledge Base and RAG Pipeline

The application uses a custom Retrieval-Augmented Generation pipeline.

Amazon S3 is the source of truth for knowledge documents, while Pinecone stores their vector representations.

### Knowledge Sources

- Company policies.
- Refund and return policies.
- Product documentation.
- Frequently asked questions.
- Customer support documents.

### Document Ingestion Workflow

```mermaid
flowchart TD
    A[Knowledge Documents] --> B[Amazon S3]
    B --> C[Document Ingestion]
    C --> D[Text Extraction]
    D --> E[Text Chunking]
    E --> F[Amazon Titan Embeddings]
    F --> G[Pinecone Vector Database]
    G --> H[Semantic Retrieval]
    H --> I[Policy Agent]
    I --> J[Amazon Bedrock]
    J --> K[Grounded Response]
```

### Retrieval Process

1. Documents are uploaded to S3.
2. An ingestion process extracts document text.
3. Text is divided into manageable chunks.
4. Titan generates vector embeddings.
5. Embeddings and metadata are stored in Pinecone.
6. A customer question is converted into an embedding.
7. Pinecone retrieves semantically relevant chunks.
8. The Policy Agent uses retrieved context to formulate an answer.

**Important:** S3 stores original documents; Pinecone stores vector representations and associated metadata. Pinecone does not replace S3 as the document repository.

---

## 🗄️ Database and Memory Architecture

The target architecture separates relational persistence from vector retrieval.

### Amazon RDS PostgreSQL

Used for:
- Customer and order records.
- Structured application data.
- Conversation-related relational records where required.
- LangGraph checkpoints and workflow persistence.

### Pinecone

Used for:
- Company knowledge embeddings.
- Semantic knowledge retrieval.
- Customer-memory embeddings where enabled.

Suggested namespace organization:

| Namespace | Purpose |
|---|---|
| `company-policy` | Company policies and FAQs |
| `customer-memory` | Customer-specific semantic memory |

### Data Separation

| Data | Storage |
|---|---|
| Orders and transactional records | RDS PostgreSQL |
| LangGraph checkpoints | RDS PostgreSQL |
| Original knowledge documents | Amazon S3 |
| Document embeddings | Pinecone |
| Customer semantic memory | Pinecone |
| Application credentials | AWS Secrets Manager |

---

## 🛡️ Safety and Human-in-the-Loop

The application incorporates multiple safety layers.

### NeMo Guardrails

- Validate incoming customer messages.
- Detect unsafe or prohibited requests.
- Apply application-specific safety rules.

### Human-in-the-Loop

Human review can be required for:
- Refund approval.
- Sensitive customer operations.
- Actions that require additional authorization.

The system should not treat an LLM-generated recommendation as authorization to perform a financial or sensitive action.

---

## 📊 Observability

### GlassFlow Rius

Used for application-level observability, including:
- Agent execution monitoring.
- Workflow tracing.
- Performance and error investigation.
- Debugging multi-agent execution.

### Amazon CloudWatch

Used for AWS infrastructure and application monitoring:
- ECS container logs.
- Application logs.
- CPU and memory utilization.
- Cloud infrastructure metrics.
- Alarms and operational monitoring.

---

## 📁 Project Structure

The following represents the intended logical organization. Adjust individual files to match the actual repository as the implementation evolves.

```text
Enterprise-Multi-Agent-Customer-Support-System/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── db.py
│   │
│   ├── agents/
│   │   └── workflow.py
│   │
│   └── services/
│       ├── aws_client.py
│       ├── guardrails.py
│       ├── llm.py
│       ├── memory.py
│       └── knowledge_base.py
│
├── rails/
│   └── config.yml
│
├── data/
│   ├── orders.json
│   └── policies.json
│
├── scripts/
│   └── ingest_knowledge.py
│
├── tests/
│
├── .github/
│   └── workflows/
│       └── cicd.yaml
│
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── .env.example
└── README.md
```

---

## 💻 Local Development Setup

### Prerequisites

Install the following:

- Python 3.12 or the version supported by the project's pinned dependencies.
- Git.
- Docker Desktop.
- AWS CLI.
- An AWS account with access to the required Bedrock models.
- A Pinecone account and index.

### 1. Clone the Repository

```bash
git clone https://github.com/Supratim0406/Enterprise-Multi-Agent-Customer-Support-System.git

cd Enterprise-Multi-Agent-Customer-Support-System
```

### 2. Create a Virtual Environment

```bash
python3 -m venv enterprise-support
```

Activate it:

```bash
source enterprise-support/bin/activate
```

### 3. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create your local environment file:

```bash
cp .env.example .env
```

Update the required values before starting the application.

---

## ⚙️ Environment Configuration

Example configuration template:

```dotenv
# Application
APP_ENV=development
APP_HOST=0.0.0.0
APP_PORT=8000

# AWS
AWS_REGION=ap-south-1
AWS_BEDROCK_REGION=us-east-1

# Amazon Bedrock
BEDROCK_MODEL_ID=amazon.nova-lite-v1:0
BEDROCK_EMBEDDING_MODEL_ID=amazon.titan-embed-text-v2:0

# Amazon RDS PostgreSQL
DATABASE_URL=postgresql://USER:PASSWORD@RDS_ENDPOINT:5432/DATABASE_NAME

# Amazon S3
S3_BUCKET_NAME=YOUR_KNOWLEDGE_BUCKET

# Pinecone
PINECONE_API_KEY=YOUR_PINECONE_API_KEY
PINECONE_INDEX_NAME=enterprise-multi-agent

# Observability
RIUS_ENABLED=true
```

The variable names above are an illustrative configuration template. Align them with the actual settings defined in `app/config.py` before running the application.

**Security:** Never commit `.env`, AWS credentials, database passwords or Pinecone API keys to GitHub.

For production, use the ECS task role for AWS access and AWS Secrets Manager for application secrets.

---

## ▶️ Running the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Open the API documentation:

```text
http://localhost:8000/docs
```

The API documentation displays the endpoints exposed by the running FastAPI application.

---

## 🔌 API Reference

The application exposes a FastAPI interface for customer support interactions.

### Chat API

**Endpoint:** `POST /chat`

Example request:

```json
{
  "question": "Can I get a refund for order ORD-1002?",
  "thread_id": "customer-session-001"
}
```

The exact request fields must match the Pydantic request model implemented in the application.

Example response structure:

```json
{
  "answer": "Your refund request has been evaluated.",
  "thread_id": "customer-session-001"
}
```

The response fields above are illustrative. Refer to the live `/docs` endpoint for the actual API contract.

---

## ☁️ AWS Deployment Architecture

The production deployment target uses Amazon ECS Fargate.

### Deployment Components

| Service | Purpose |
|---|---|
| Amazon ECR | Stores Docker images |
| Amazon ECS | Manages the application service |
| AWS Fargate | Runs containers without managing EC2 instances |
| Application Load Balancer | Routes external HTTP/HTTPS traffic |
| Amazon RDS | Managed PostgreSQL persistence |
| Amazon S3 | Knowledge document storage |
| Pinecone | Vector search |
| AWS Secrets Manager | Secure application secrets |
| Amazon CloudWatch | Logs and metrics |

### Deployment Flow
<img width="1421" height="803" alt="image" src="https://github.com/user-attachments/assets/b63dd6bc-7859-462b-ab64-2af806c0d70f" />


```mermaid
flowchart TD
    A[Developer Pushes Code] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[CI Validation]
    D --> E[AWS OIDC Authentication]
    E --> F[Build Docker Image]
    F --> G[Push Image to Amazon ECR]
    G --> H[Update ECS Task Definition]
    H --> I[Deploy to ECS Fargate]
    I --> J[Application Load Balancer]
    J --> K[Customer Application]
```

### AWS Region

The deployment target for this project is:

```text
ap-south-1
```

Amazon Bedrock model invocation can use a separately configured region, depending on model availability and access.

---

## 🔁 CI/CD Pipeline

GitHub Actions automates the application build and deployment workflow.

### Continuous Integration

- Checkout source code.
- Set up the Python environment.
- Validate Python syntax.
- Run automated tests.

### Continuous Delivery

- Authenticate with AWS using GitHub OIDC.
- Build the Docker image.
- Authenticate with Amazon ECR.
- Push the image to ECR.
- Register an updated ECS task definition.
- Deploy the updated service to ECS Fargate.

### Authentication

The deployment uses **AWS IAM OIDC federation** rather than long-lived AWS access keys stored in GitHub Secrets.

This reduces the need to manage permanent AWS credentials in the CI/CD environment.

---

## 🔐 Security Best Practices

1. Use IAM roles with least-privilege permissions.
2. Use ECS task roles instead of hardcoded AWS credentials.
3. Store application secrets in AWS Secrets Manager.
4. Restrict RDS access to the application security group.
5. Keep the RDS database private.
6. Use HTTPS through the Application Load Balancer.
7. Validate incoming customer requests through NeMo Guardrails.
8. Require human authorization for sensitive operations.
9. Avoid exposing internal database or customer information in LLM prompts.
10. Do not commit environment files or API keys.

---

## 🧪 Testing

Recommended test coverage:

### Unit Tests
- Agent behavior.
- Workflow routing.
- Guardrail validation.
- Document chunking and retrieval.
- Database service functions.

### Integration Tests
- PostgreSQL connectivity.
- S3 document access.
- Pinecone retrieval.
- Bedrock model invocation.
- LangGraph checkpoint persistence.

### API Tests
- Chat endpoint.
- Invalid request handling.
- Conversation continuity.
- Error handling.

### Deployment Tests
- Docker image startup.
- ECS task health.
- ALB health checks.
- CloudWatch log availability.
- Database connectivity from ECS.

Run the test suite when configured:

```bash
pytest -v
```

---

## 🛣️ Future Improvements

- Automated S3 document ingestion when knowledge documents change.
- Improved document versioning and metadata filtering.
- Retrieval evaluation and RAG quality metrics.
- Agent-level evaluation and regression testing.
- Response confidence scoring.
- More granular approval workflows.
- Customer support analytics dashboard.
- Rate limiting and API authentication.
- Automated infrastructure provisioning using Terraform.
- Production-grade alerting and operational dashboards.
- Automated database migration management.

---

## 🎯 Project Goals

This project demonstrates practical enterprise AI engineering concepts:

- Multi-agent orchestration.
- Stateful workflows with LangGraph.
- Retrieval-Augmented Generation.
- Vector database integration.
- Managed relational persistence.
- Responsible AI and guardrails.
- Human-in-the-loop decision-making.
- Containerization and cloud deployment.
- Secure CI/CD with AWS OIDC.
- Production observability.

The overall objective is to build a scalable, maintainable and secure AI-powered customer support platform using modern agentic AI and cloud-native technologies.

---

## 👨‍💻 Author

**Supratim Saha**

GitHub: [Supratim0406](https://github.com/Supratim0406)

Project Repository: [Enterprise Multi-Agent Customer Support System](https://github.com/Supratim0406/Enterprise-Multi-Agent-Customer-Support-System)

---

⭐ If you find this project useful, consider giving the repository a star.
