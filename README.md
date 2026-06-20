# SecurePass — CI/CD for a Containerized App on Azure Kubernetes Service (AKS)

An end-to-end pipeline that builds, deploys, and monitors a containerized web application on **Azure Kubernetes Service (AKS)**, fully automated with **Azure DevOps**.

A push to the `main` branch builds a Docker image, pushes it to **Azure Container Registry (ACR)**, and — after a manual approval gate — deploys it to AKS using Kubernetes manifests. The cluster is observed end-to-end with **Azure Monitor**, **Managed Prometheus**, and **Managed Grafana**.

---

## Overview

**SecurePass** is a web-based strong password generator built with Python and Flask, packaged as a container and run on AKS. It is served as two replicas behind a public LoadBalancer, built and deployed entirely through automation, and monitored with Azure-native tooling.

```
Developer → Azure Repos → Build (CI) → ACR → Release (CD) → AKS → End Users
                                                   │
                                       Azure Monitor + Prometheus + Grafana
```

---

## Architecture

![Architecture Diagram](docs/architecture.png)

---

## Tech Stack

- **Application:** Python, Flask, HTML/CSS/JavaScript
- **Containerization:** Docker
- **Registry:** Azure Container Registry (ACR)
- **Orchestration:** Azure Kubernetes Service (AKS), Kubernetes manifests
- **CI/CD:** Azure DevOps Pipelines (YAML)
- **Monitoring:** Azure Monitor (Container Insights), Managed Prometheus, Managed Grafana
- **Tooling:** Azure CLI, kubectl, Git

---

## Key Capabilities

- **Two-stage CI/CD pipeline** — Build (image → ACR) and Deploy (→ AKS); Deploy runs only after a successful Build.
- **Manual approval gate** — the Deploy stage is tied to a protected `production` environment requiring human approval before release.
- **Kubernetes-native deployment** — declarative `deployment.yaml` and `service.yaml`; 2 replicas behind a public LoadBalancer.
- **Full observability** — Azure Monitor for logs/health, Prometheus for metrics, Grafana for dashboards.
- **Health checks** — a `/health` endpoint for liveness verification.

---

## How It Works

1. Code is pushed to the `main` branch.
2. The **Build** stage builds the Docker image and pushes it to ACR (tagged with the build ID and `latest`).
3. The **Deploy** stage pauses for **manual approval**.
4. After approval, the Kubernetes manifests are applied to AKS.
5. AKS pulls the image from ACR and runs **2 replicas** behind a LoadBalancer service.
6. End users reach the app via the service's public IP; Azure Monitor, Prometheus, and Grafana observe the cluster.

![Pipeline success](docs/pipeline-success.png)

---

## Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# Open in a browser
http://localhost:5000
```

### Run with Docker

```bash
# Build the image
docker build -t securepass:v1 .

# Run the container (host 8080 -> container 5000)
docker run -d -p 8080:5000 --name securepass-app securepass:v1

# Open in a browser
http://localhost:8080
```

---

## Monitoring

- **Azure Monitor (Container Insights)** — cluster and pod health, logs, and node metrics.
- **Managed Prometheus** — detailed time-series metrics scraped from the cluster.
- **Managed Grafana** — dashboards visualizing the Prometheus metrics (cluster and per-pod views).

---

## Author

**Muhammad Farhan Sohail** — [LinkedIn](https://www.linkedin.com/in/muhammad-farhan-sohail-019a37220/)
