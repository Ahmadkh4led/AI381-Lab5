# AI381 Lab 5 – Kubernetes, GitOps & Observability

**Course:** AI381 – Machine Learning Operations  
**Instructor:** Dr. Tariq Al-Omari  
**University:** Jordan University of Science and Technology (JUST)  
**Semester:** Fall 2026/27

## Project Overview

This project deploys a Customer Churn Prediction API using Kubernetes and demonstrates production-oriented MLOps practices.

The application is built with FastAPI and exposes prediction, health-check, and Prometheus metrics endpoints.

The deployment is tested locally using Minikube. Argo CD provides GitOps-based deployment management, while Prometheus and Grafana provide monitoring and visualization.

## Architecture

- **API:** FastAPI application with `/health`, `/predict`, and `/metrics` endpoints.
- **Containerization:** Docker image published to GitHub Container Registry (GHCR).
- **Orchestration:** Kubernetes running on Minikube.
- **GitOps:** Argo CD monitors the `lab5-kubernetes` branch and the `deploy/` directory.
- **Autoscaling:** Horizontal Pod Autoscaler (HPA), configured from CPU utilization.
- **Monitoring:** Prometheus and Grafana.
- **Alerting:** PrometheusRule definitions for HTTP error rate and p95 latency.
- **Data Drift:** Evidently report comparing reference data with a deliberately shifted synthetic dataset.
- **Load Testing:** k6 load testing to evaluate API performance and autoscaling behavior.

## Repository Structure

| Path | Description |
|---|---|
| `src/app/` | FastAPI application |
| `src/train/` | Model training and MLflow training code |
| `src/schema.py` | API request and data schemas |
| `artifacts/` | Trained model artifacts and metadata |
| `data/` | Reference, current, and shifted datasets |
| `deploy/` | Kubernetes manifests and Kustomize configuration |
| `argocd/` | Argo CD application configuration |
| `monitoring/` | SLO rules, Grafana dashboard, and drift reports |
| `loadtest/` | k6 load-testing script and Kubernetes Job |
| `scripts/` | Utility, promotion, and drift experiment scripts |
| `tests/` | Automated application and model tests |
| `.github/workflows/` | GitHub Actions workflows |
| `Dockerfile` | API container image definition |
| `COST.md` | Illustrative Azure AKS cost estimate |

## Application API

The FastAPI application exposes the following endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Application health check |
| `/predict` | POST | Customer churn prediction |
| `/metrics` | GET | Prometheus application metrics |

## Run Locally

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run automated tests:

```bash
pytest -q
```

Train the model:

```bash
python -m src.train.train
```

Start the API:

```bash
uvicorn src.app.main:app --port 8000
```

Test the health endpoint:

```bash
curl http://localhost:8000/health
```

## Docker

Build the API Docker image:

```bash
docker build -t churn-api:local .
```

Run the container:

```bash
docker run -d --name churn-api -p 8000:8000 churn-api:local
```

Check the health endpoint:

```bash
curl http://localhost:8000/health
```

The CI workflow builds the Docker image, performs a smoke test, scans it with Trivy, and publishes successful images to GitHub Container Registry (GHCR).

## Kubernetes Deployment

The project uses Minikube for local Kubernetes deployment.

Start the cluster:

```bash
minikube start --driver=docker
```

Apply the deployment manifests:

```bash
kubectl apply -k deploy/
```

Check the application resources:

```bash
kubectl get pods -n ai381-lab5
kubectl get services -n ai381-lab5
kubectl get hpa -n ai381-lab5
```

Check deployment status:

```bash
kubectl rollout status deployment/churn-api -n ai381-lab5
```

The Kubernetes configuration includes:

- Deployment with resource requests and limits.
- Readiness and liveness probes.
- Non-root container security context.
- Service for internal API access.
- Horizontal Pod Autoscaler.
- Gateway API resources and HTTPRoute.
- ServiceMonitor for Prometheus scraping.

## GitOps with Argo CD

The Argo CD application configuration is located in:

`argocd/application.yaml`

Argo CD monitors the GitHub repository's `lab5-kubernetes` branch and the `deploy/` directory.

Automated synchronization is configured with pruning and self-healing enabled.

Changes committed to the deployment configuration are reconciled by Argo CD, keeping the Kubernetes deployment aligned with the Git repository.

## Continuous Integration

GitHub Actions automates the main CI workflow.

The pipeline includes:

1. Installing project dependencies.
2. Running code linting.
3. Training the model.
4. Running automated tests.
5. Building the Docker image.
6. Running a container smoke test.
7. Scanning the image using Trivy.
8. Publishing the image to GHCR.
9. Updating the Kubernetes image tag in the deployment configuration.

The workflow is defined in:

`.github/workflows/ci.yml`

## Monitoring and Observability

Prometheus collects application metrics from the `/metrics` endpoint.

Grafana provides a monitoring dashboard with four panels:

- Requests per second.
- p95 request latency.
- HTTP error rate.
- Prediction probability distribution.

The dashboard export is stored in:

`monitoring/grafana-dashboard.json`

Prometheus SLO definitions and alert rules are stored in:

`monitoring/slo.yaml`

The configured alert rules cover:

- High HTTP 5xx error rate.
- High p95 prediction request latency.

## Load Testing and Autoscaling

A k6 load test was performed against the deployed API to evaluate application performance and Kubernetes autoscaling behavior.

The HPA is configured with:

- Minimum replicas: 2.
- Maximum replicas: 6.
- Target CPU utilization: 60%.

The completed load test recorded:

- Total requests: 39,937.
- HTTP checks passed: 100%.
- HTTP failures: 0%.
- Average throughput: approximately 221.9 requests per second.
- p95 latency: approximately 421.7 ms.

During the test, the HPA scaled the application up to six replicas and subsequently returned to two replicas.

The load-testing script and Kubernetes Job are located in:

- `loadtest/k6.js`
- `loadtest/k6-job.yaml`

## Data Drift Detection

Evidently is used to compare the reference dataset with a deliberately shifted synthetic dataset.

Generate the shifted dataset:

```bash
python scripts/create_shifted_dataset.py
```

Generate the drift report:

```bash
python scripts/generate_shifted_drift_report.py
```

The experiment detected drift in three out of five analyzed features (60%):

- `support_calls`
- `monthly_charges`
- `internet_service`

The original datasets were not modified. The shifted dataset was generated separately for the experiment.

The report and experiment documentation are stored in:

- `monitoring/drift_report.html`
- `monitoring/DRIFT_EXPERIMENT.md`

## Azure Cost Estimate

No Azure infrastructure was provisioned for this lab.

An illustrative monthly Azure Kubernetes Service (AKS) cost estimate, including its assumptions and limitations, is documented in:

`COST.md`

The estimate is provided for educational planning purposes and does not represent actual deployed infrastructure or billing.

## Main Deliverables

- FastAPI customer churn prediction service.
- Dockerfile and GHCR image publishing workflow.
- Kubernetes manifests and Kustomize configuration.
- Argo CD GitOps application configuration.
- GitHub Actions CI pipeline.
- Horizontal Pod Autoscaler configuration.
- Prometheus monitoring and SLO alert rules.
- Grafana dashboard export.
- k6 load-testing script and results.
- Evidently data drift report and experiment documentation.
- Azure AKS cost estimate.
- Project documentation and automated tests.

## GitHub Repository

https://github.com/Ahmadkh4led/AI381-Lab3

**Working branch:** `lab5-kubernetes`

## Notes

This project was tested locally using Minikube.

Azure deployment is represented only by the illustrative cost estimation document. No Azure infrastructure was provisioned as part of this lab.