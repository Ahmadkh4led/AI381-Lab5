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

- **API:** FastAPI application with `/health`, `/predict`, and `/metrics`.
- **Containerization:** Docker image published to GitHub Container Registry (GHCR).
- **Orchestration:** Kubernetes on Minikube.
- **GitOps:** Argo CD monitors the `lab5-kubernetes` branch and the `deploy/` directory.
- **Autoscaling:** Horizontal Pod Autoscaler (HPA).
- **Monitoring:** Prometheus and Grafana.
- **Alerting:** PrometheusRule definitions for error rate and p95 latency.
- **Data Drift:** Evidently report comparing reference and shifted datasets.

## Repository Structure

| Path | Description |
|---|---|
| `src/app/` | FastAPI application |
| `src/train/` | Model training code |
| `data/` | Reference and current datasets |
| `models/` | Trained model artifacts |
| `deploy/` | Kubernetes manifests and Kustomize configuration |
| `argocd/` | Argo CD application configuration |
| `monitoring/` | SLO rules, drift reports, and monitoring artifacts |
| `scripts/` | Utility and experiment scripts |
| `.github/workflows/` | GitHub Actions CI workflow |
| `COST.md` | Illustrative Azure AKS cost estimate |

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

Run tests:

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

Check the application:

```bash
kubectl get pods -n ai381-lab5
kubectl get services -n ai381-lab5
kubectl get hpa -n ai381-lab5
```

Check deployment status:

```bash
kubectl rollout status deployment/churn-api -n ai381-lab5
```

## GitOps with Argo CD

The Argo CD application configuration is located in `argocd/`.

Argo CD monitors the GitHub repository's `lab5-kubernetes` branch and the `deploy/` directory.

Changes committed to the deployment configuration are reconciled by Argo CD according to the configured synchronization policy.

## Monitoring and Observability

Prometheus collects application metrics from the `/metrics` endpoint.

Grafana provides the monitoring dashboard with the following panels:

- Requests per second.
- p95 request latency.
- HTTP error rate.
- Prediction probability distribution.

The dashboard export is stored in:

`monitoring/grafana-dashboard.json`

Prometheus alert rules and SLO thresholds are stored in:

`monitoring/slo.yaml`

## Load Testing and Autoscaling

A load test was performed against the deployed API to observe application performance and Kubernetes autoscaling.

The HPA is configured with:
- Minimum replicas: 2
- Maximum replicas: 6
- CPU utilization target: 60%

The load test results and observed scaling behavior are demonstrated in the project video.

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

The experiment detected drift in 3 out of 5 analyzed features (60%):

- `support_calls`
- `monthly_charges`
- `internet_service`

The original datasets were not modified.

See:
- `monitoring/drift_report.html`
- `monitoring/DRIFT_EXPERIMENT.md`

## Azure Cost Estimate

No Azure infrastructure was provisioned for this lab.

An illustrative AKS monthly cost estimate and its assumptions are documented in `COST.md`.

## Main Deliverables

- Kubernetes manifests in `deploy/`.
- Argo CD application configuration.
- GitHub Actions CI workflow.
- Prometheus SLO and alert rules.
- Grafana dashboard export.
- Evidently drift report and experiment documentation.
- Azure AKS cost estimate.

## GitHub Repository

https://github.com/Ahmadkh4led/AI381-Lab3

## Notes

This project was tested locally on Minikube. Azure deployment is represented only by the cost estimation document.